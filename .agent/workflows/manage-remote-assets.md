---
description: How to manage and display remote assets (logos, legends, KMLs) on Liquid Galaxy rigs.
---

# Workflow: Managing Remote Assets

This workflow explains how to load assets from your Flutter app, upload them to the rig via SFTP, and display them on specific screens (logos on left, balloons on right).

## 1. Prepare Asset in Flutter
Ensure your asset (image or KML) is listed in `pubspec.yaml`:
```yaml
flutter:
  assets:
    - assets/images/logo.png
```

## 2. Targeting Specific Screens
Liquid Galaxy uses a rig-count-based system to target screens.
- **Leftmost Screen** (Logos/Legends): `(numberOfRigs / 2).floor() + 2`
- **Rightmost Screen** (Balloons/Info): `(numberOfRigs / 2).floor() + 1`

## 3. Upload via SFTP
Use `dartssh2` to upload the file to `var/www/html/kml/`.
```dart
Future<void> uploadLogo(Uint8List imageBytes) async {
  final sftp = await ssh.sftp();
  final file = await sftp.open('/var/www/html/kml/logo.png', 
    mode: SftpFileOpenMode.create | SftpFileOpenMode.write | SftpFileOpenMode.truncate);
  await file.write(Stream.value(imageBytes));
  await file.close();
}
```

## 4. Display the Asset
Wrap the remote URL (`http://lg1:81/kml/logo.png`) in a `ScreenOverlay` KML and write it to the slave's target file.

// turbo
## 5. Automated Refresh
After uploading and writing the KML, always trigger `lg-relaunch` to clear the cache and show the new asset immediately.

```dart
await ssh.execute('lg-relaunch');
```

> [!TIP]
> Use `chmod 777` on the `/var/www/html/kml/` directory via SSH if you encounter permission errors during SFTP upload.
