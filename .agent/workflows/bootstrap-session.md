---
description: Mandatory workflow for initializing an AI development session to ensure full context synchronization.
---

# Workflow: Bootstrap Session

This workflow MUST be executed by the AI assistant at the start of any new request or session to ensure adherence to the PseudoMentor standards.

## 1. Context Sync
Read the following core files to synchronize your "brain" with the project state:
- `.agent/ANCHOR.md` (Rules of Engagement)
- `README.md` (Project Overview)

## 2. Capability Audit
List and briefly summarize the available tools:
- `ls .agent/skills/`
- `ls .agent/workflows/`

## 3. Standards Verification
Confirm you are aware of the current KML standards:
- Path: `/var/www/html/kmls/kml1.kml`
- Refresh: Triple-Trigger Soft Refresh.

## 4. Ready State
Notify the user that you have synchronized with the project's standards and are ready to act as a PseudoMentor.
