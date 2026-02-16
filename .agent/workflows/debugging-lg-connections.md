---
description: Troubleshooting steps for SSH, Network, and Permission issues on Liquid Galaxy.
---

# Workflow: Debugging LG Connections

This workflow provides a systematic approach to identifying and fixing connection issues between your Flutter app and the Liquid Galaxy rig.

## 1. Network Diagnostics
Before debugging the app code, verify the physical and network layer.
- **Ping Test**: Can your tablet/emulator ping the master? `ping <master_ip>`
- **LAN Check**: Ensure both devices are on the same subnet (e.g., `192.168.1.x`).
- **Static IPs**: Many LG rigs use static IPs. Verify there are no IP conflicts.

## 2. SSH Credential Verification
Common errors during `SSHClient.connect()` are often due to:
- **Username/Password**: Defaults are often `lg/lg` but verify if they've been changed.
- **Host Key Verification**: If you see "Host key verification failed", the target machine's signature has changed. Connect once via a terminal on the same device to accept the new key.
- **Port**: Default is 22. Some installations use high-range ports for security.

## 3. Permission Errors
If SSH connects but commands like `echo` or SFTP fail, check permissions:
- **The Hammer**: Run `chmod 777 /var/www/html/kml/` on the master rig to allow your app to write files.
- **Ownership**: The `lg` user must own the `kml/` directory.

## 4. Capturing Verbose Errors in Flutter
When using `dartssh2`, use `utf8.decodeStream(session.stderr)` to capture what the rig is actually complaining about.

```dart
final session = await client.execute(command);
final error = await utf8.decodeStream(session.stderr);
if (error.isNotEmpty) {
  print('Rig Error: $error'); // This will catch "Permission Denied" or "File not found"
}
```

## 5. Cleaning/Resetting the Rig
If the rig is "stuck" showing old data:
- **lg-relaunch**: Triggers a clean start of the Earth application.
- **Blank KML Pattern**: To clear the master display, upload an empty `<Document></Document>` KML to `/var/www/html/kml/master.kml` and ensure `/var/www/html/kmls.txt` points to it. This is more reliable than emptying `kmls.txt`.

> [!WARNING]
> Do not use `lg-reboot` frequently in your app logic. It restarts the entire hardware, which can take several minutes and frustrate the user. Always prefer `lg-relaunch`.
