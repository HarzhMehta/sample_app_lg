# PseudoMentor: The Liquid Galaxy Developer Toolkit

*Developed for the Liquid Galaxy open source ecosystem by Harsh Mehta.*

---

PseudoMentor is a toolkit designed to guide new Liquid Galaxy contributors. It combines a production-ready Flutter sample application with a system of AI agents, workflows, and a RAG-powered knowledge base. The goal is that anyone can clone this repository and immediately start building advanced visualizations on a Liquid Galaxy rig.

Licensed under **MIT / Apache 2.0** (same as the Liquid Galaxy project). See `LICENSE` for details.

---

## Table of Contents

- [Prerequisites](#prerequisites)
- [Project Setup](#project-setup)
  - [Flutter App Setup](#1-flutter-app-setup)
  - [Knowledge Base Setup](#2-knowledge-base-setup)
- [How the Flutter App Works](#how-the-flutter-app-works)
  - [SSH Connection](#ssh-connection)
  - [Sending KML Visualizations](#sending-kml-visualizations)
  - [Fly-To Navigation](#fly-to-navigation)
  - [Logos, Balloons, and Overlays](#logos-balloons-and-overlays)
  - [Refresh Mechanism](#refresh-mechanism)
  - [Clear Operations](#clear-operations)
- [How Buddy (the RAG Chatbot) Works](#how-buddy-the-rag-chatbot-works)
- [Project Structure](#project-structure)
- [Usage Guide](#usage-guide)
- [Contributing](#contributing)

---

## Prerequisites

Before setting up, you need the following installed on your machine:

**For the Flutter App:**
- Flutter SDK (3.10.4 or later)
- Android Studio or VS Code with Flutter plugins
- An Android emulator or physical device
- A running Liquid Galaxy rig (or a single-machine setup with Google Earth)

**For the Knowledge Base / Chatbot:**
- Python 3.9 or later
- Ollama (install from [ollama.com](https://ollama.com))

---

## Project Setup

### 1. Flutter App Setup

```bash
# Clone the repository
git clone <repository-url>
cd PseudoMentor/app-skeleton

# Get Flutter dependencies
flutter pub get

# Run on a connected device or emulator
flutter run
```

Once launched, go to the Settings screen (gear icon) and enter:
- **Host**: IP address of your Liquid Galaxy master machine (lg1)
- **Port**: SSH port (default is 22)
- **Username**: SSH username for the rig (usually `lg`)
- **Password**: SSH password for the rig
- **Number of Rigs**: Total number of screens in your rig (default is 3)

Press "Connect" to establish the SSH connection. Once connected, return to the Home screen to use the control buttons.

### 2. Knowledge Base Setup

```bash
# From the project root
cd Knowledge

# Create and activate a virtual environment
python -m venv venv

# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

Pull the required Ollama models:

```bash
ollama pull embeddinggemma
ollama pull gemma2:2b
```

If you need to regenerate the embeddings (for example, after adding new wiki docs):

```bash
python create_embeddings.py
```

---

## How the Flutter App Works

The app is a remote controller for a Liquid Galaxy rig. It connects to the master machine (lg1) over SSH and sends commands to control Google Earth.

### SSH Connection

`SSHController` (`lib/controllers/ssh_controller.dart`) manages the SSH session using the `dartssh2` package. It provides three key operations:
- **execute(command)**: Runs a shell command on the master machine via SSH.
- **uploadString(content, remotePath)**: Writes a string to a file on the rig using SFTP. This is used for uploading KML content and writing to control files.
- **uploadAsset(assetPath, remotePath)**: Uploads a binary file (like a logo image) from the app's assets to the rig via SFTP.

Connection settings are persisted locally using `shared_preferences`, so they survive app restarts.

### Sending KML Visualizations

`LGController.sendKML()` (`lib/controllers/lg_controller.dart`) does the following:

1. Uploads the KML content to `/var/www/html/kml1.kml` on the master machine using SFTP.
2. Writes the URL `http://<host>:81/kml1.kml` into `/var/www/html/kmls.txt`. Google Earth monitors this file and loads any network links listed in it.
3. Calls `refresh()` to trigger Google Earth to pick up the changes.

The KML file itself (`assets/kmls/kml1.kml`) contains the actual geometry -- in the sample, this is a 3D polygon over Madrid with a center pin placemark.

### Fly-To Navigation

`LGController.flyTo()` writes a `flytoview` command to `/tmp/query.txt` on the rig. Google Earth reads this file and moves the camera to the specified coordinates. The LookAt parameters include latitude, longitude, range (zoom), tilt, and heading. The `gx:flyToMode` is set to `smooth` for animated transitions.

### Logos, Balloons, and Overlays

Logos and balloons are displayed on specific slave screens. The screen assignment is calculated from the total number of rigs:
- **Logo screen**: `(numberOfRigs / 2) + 2` (usually the rightmost screen)
- **Balloon screen**: `(numberOfRigs / 2) + 1` (the screen next to the right)

Each slave screen has a dedicated KML file at `/var/www/html/kml/slave_N.kml`. To show a logo or balloon, the app:
1. Uploads the asset (image file for logos) to the rig via SFTP.
2. Generates a KML string with a `ScreenOverlay` element that references the uploaded asset.
3. Writes that KML to the appropriate slave file.
4. Calls `refresh()` to force Google Earth to reload.

### Refresh Mechanism

The `refresh()` method does two things:
- Runs `touch` on the last updated file path, which updates its modification timestamp and causes the Google Earth file monitor to detect a change.
- Appends an empty line to `kmls.txt` to nudge the network link refresh.

For slave screens, `setRefresh()` injects `refreshMode` and `refreshInterval` tags into each slave's `myplaces.kml`, so Google Earth periodically reloads the slave KML files (every 2 seconds). `resetRefresh()` removes these tags.

### Clear Operations

- **clearKML()**: Stops any running tour, empties `kmls.txt`, and overwrites `kml1.kml` with a blank KML document. Also clears all slave KML files.
- **clearLogo() / clearBalloon()**: Overwrites the specific slave KML file with an empty KML document and refreshes.

---

## How Buddy (the RAG Chatbot) Works

Buddy (`Knowledge/LG_Chatbot_buddy/buddy.py`) is an interactive terminal chatbot that uses Retrieval-Augmented Generation (RAG) to answer questions about Liquid Galaxy.

### How RAG Works Here

1. **Retrieval**: When you ask a question, Buddy searches the `wiki_embeddings_gemma` database for the most relevant documentation snippets. Embeddings convert text into mathematical vectors that represent meaning, so a search for "syncing screens" can match documentation about "making displays show the same thing."
2. **Augmentation**: The top matching snippets are injected into the LLM prompt as context.
3. **Generation**: Using `gemma2:2b` (running locally via Ollama), Buddy generates a response that combines its internal knowledge with the retrieved wiki facts.
4. **Streaming**: Responses are streamed word-by-word for responsiveness.

### Data Pipeline

The knowledge base is built from scraped Liquid Galaxy wiki pages:
- `Scrape_wiki.py` uses Playwright (headless Chromium) to render and extract content from the wiki.
- `split_full_page.py` splits large pages into topic-level Markdown files stored in `LG_wiki_parsed/`.
- `create_embeddings.py` generates vector embeddings for all parsed documents and saves them to `wiki_embeddings_gemma`.
- `Query_embeddings.py` is a standalone search tool for quick fact-finding without the full chatbot.

---

## Project Structure

```
PseudoMentor/
|
|-- app-skeleton/                  # Flutter sample application
|   |-- lib/
|   |   |-- controllers/
|   |   |   |-- ssh_controller.dart    # SSH/SFTP connection management
|   |   |   |-- lg_controller.dart     # Liquid Galaxy command logic
|   |   |-- helpers/
|   |   |   |-- kml_helper.dart        # KML generation utilities
|   |   |-- screens/
|   |   |   |-- home_screen.dart       # Main control panel UI
|   |   |   |-- settings_screen.dart   # Connection settings UI
|   |   |-- theme/
|   |   |   |-- app_theme.dart         # Visual theme and styling
|   |   |-- widgets/
|   |   |   |-- control_button.dart    # Reusable button component
|   |   |-- main.dart                  # App entry point
|   |-- assets/
|   |   |-- kmls/                      # Sample KML files
|   |   |-- images/                    # Logo and image assets
|   |-- pubspec.yaml
|
|-- Knowledge/                     # RAG knowledge base system
|   |-- LG_Chatbot_buddy/
|   |   |-- buddy.py                  # Interactive RAG chatbot
|   |-- LG_wiki_parsed/              # Processed wiki documentation (117 files)
|   |-- Scrape_wiki.py               # Wiki scraping engine
|   |-- split_full_page.py           # Page-to-topic splitter
|   |-- create_embeddings.py         # Embedding generator
|   |-- Query_embeddings.py          # Standalone semantic search
|   |-- requirements.txt             # Python dependencies
|   |-- wiki_embeddings_gemma         # Pre-built embedding database
|
|-- .agent/                        # AI agent system
|   |-- skills/                       # Specialized agent definitions
|   |   |-- lg-main-agent/            # Master orchestrator
|   |   |-- lg-scholar/               # Wiki knowledge agent
|   |   |-- lg-planner/               # Implementation plan writer
|   |   |-- lg-code-reviewer/         # Code review agent
|   |   |-- lg-auditor/               # Plan validation agent
|   |   |-- lg-security/              # Security audit agent
|   |   |-- lg-quiz/                  # Learning assessment agent
|   |-- workflows/                    # Step-by-step development guides
|       |-- create-flutter-controller.md
|       |-- create-kml.md
|       |-- add-balloon-legend.md
|       |-- work-with-maps-api.md
|       |-- manage-remote-assets.md
|       |-- rig-automation-patterns.md
|       |-- debugging-lg-connections.md
|       |-- bootstrap-session.md
|
|-- CONTRIBUTING.md
|-- LICENSE                        # MIT / Apache 2.0 dual license
|-- README.md                      # This file
```

---

## Usage Guide

### Running the Flutter App

```bash
cd app-skeleton
flutter pub get
flutter run
```

Connect to your rig from the Settings screen, then use the Home screen buttons:
- **Send KML**: Uploads the Madrid KML and flies the camera to Madrid.
- **Clear KML**: Removes all active KML visualizations from every screen.
- **Send Logo**: Uploads and displays a logo overlay on the designated screen.
- **Clear Logo**: Removes the logo.
- **Send Balloon**: Displays an info balloon overlay on the designated screen.
- **Clear Balloon**: Removes the balloon.

### Using Buddy (Chatbot)

```bash
cd Knowledge
python LG_Chatbot_buddy/buddy.py
```

Ask any question about Liquid Galaxy -- architecture, SSH commands, KML formatting, rig setup, etc. Type `exit` or `quit` to close.

### Quick Semantic Search

```bash
cd Knowledge
python Query_embeddings.py
```

Returns the top matching wiki snippets for a given query without the full chatbot conversation.

### Regenerating Embeddings

If you add new documentation to `LG_wiki_parsed/`:

```bash
cd Knowledge
python create_embeddings.py
```

---

## Contributing

See `CONTRIBUTING.md` for guidelines on adding workflows, updating the knowledge base, and code standards.

---

## License

This project is dual-licensed under the **MIT License** and the **Apache License 2.0**, the same license as the Liquid Galaxy project. You may choose either license at your option. See `LICENSE` for the full text.
