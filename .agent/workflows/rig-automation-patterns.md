---
description: Advanced patterns for Liquid Galaxy automation, camera control, and state management.
---

# Workflow: Rig Automation Patterns

This workflow documents the standard patterns for moving the camera and synchronizing the rig state with your Flutter application.

## 1. The "Fly To" Logic (Camera Control)
Liquid Galaxy's Google Earth instance listens to the `/tmp/query.txt` file for camera commands.

### The LookAt Structure
Always use the `<LookAt>` XML structure with `gx:duration` and `gx:flyToMode` for smooth transitions.

```dart
String getLookAtKML(double lat, double lng, double zoom, double tilt, double bearing) {
  return '<gx:duration>1.2</gx:duration><gx:flyToMode>smooth</gx:flyToMode><LookAt><longitude>$lng</longitude><latitude>$lat</latitude><range>$zoom</range><tilt>$tilt</tilt><heading>$bearing</heading><gx:altitudeMode>relativeToGround</gx:altitudeMode></LookAt>';
}
```

### Execution
Write the command using `uploadString` for reliability with XML content:
```dart
await ssh.uploadString(kmlContent, '/var/www/html/kml/master.kml');
```

## 2. Syncing Local Map to Rig
When using `google_maps_flutter`, sync the tablet's camera state to the rig using the `onCameraMove` and `onCameraIdle` callbacks.

| Mapping Field | Google Maps Value | LG LookAt Range Formula |
| :--- | :--- | :--- |
| Latitude | `position.target.latitude` | N/A |
| Longitude | `position.target.longitude` | N/A |
| Range (Zoom) | `position.zoom` | `591657550.5 / pow(2, zoom)` |
| Tilt | `position.tilt` | N/A (1:1) |
| Heading | `position.bearing` | N/A (1:1) |

## 3. The "Triple-Trigger" Soft Refresh
To ensure the rig always reflects the latest state without a heavy `lg-relaunch`, follow this sequence:
1. **Sync Delay**: Wait 500ms for filesystem sync.
2. **File Trigger**: `touch` the target KML file to trigger polling.
3. **Registry Trigger**: `echo "" >> /var/www/html/kmls.txt` (append triggers update).
4. **State Trigger**: `echo "exittour=false" > /tmp/query.txt`.

> [!IMPORTANT]
> The `lg-relaunch` command should be used only as a fallback. The soft triggers above are faster and don't cause screen flickering.
5. **Camera**: Trigger `flytoview` if the visualization has a specific focal point.

> [!IMPORTANT]
> Always add a `Future.delayed(Duration(milliseconds: 500))` before triggering `lg-relaunch` after a file upload. This ensures the remote filesystem has fully finalized the write operation before the rig attempts to read it.
