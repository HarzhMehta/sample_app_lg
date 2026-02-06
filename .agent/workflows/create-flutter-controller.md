---
description: Steps to create and configure a Flutter-based controller for the Liquid Galaxy system.
---

# Create Flutter Controller Workflow

This workflow guides you through setting up a Flutter application to act as a remote controller for the Liquid Galaxy rig, handling SSH connections and command transmission.

## 1. Project Initialization
- Initialize a new Flutter project.
- Add necessary dependencies to `pubspec.yaml`:
  - `ssh2` or `dart_ssh2` for rig communication.
  - `shared_preferences` for storing connection details (IP, port, user, password).

## 2. SSH Client Configuration
- Create a `SSHService` class to manage the connection.
- Implement methods to connect to the Master node (usually `lg1`).
- Example configuration:
  ```dart
  final client = SSHClient(
    host: '192.168.0.1',
    port: 22,
    username: 'lg',
    passwordOrKey: 'lqgalaxy',
  );
  ```

## 3. Command Execution Utility
- Create a generic `executeCommand(String command)` method.
- Liquid Galaxy commands often require `echo` or script triggers.
- Ensure proper error handling for connection timeouts.

## 4. Rig State Management
- Track the number of rigs (`_numberOfRigs`) to calculate screen-specific targets.
- Implement the screen calculation logic:
  - **Leftmost Screen**: `int leftRig = (_numberOfRigs / 2).floor() + 2;`
  - **Rightmost Screen**: `int rightRig = (_numberOfRigs / 2).floor() + 1;`

## 5. UI Implementation
- Build a simple UI with buttons for common actions:
  - **Reboot All**: `lg-reboot`
  - **Shutdown**: `lg-poweroff`
  - **Relaunch Google Earth**: `lg-relaunch`
- Implement a connection settings page for user-defined IP and credentials.
