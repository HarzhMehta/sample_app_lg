---
description: Comprehensive guide for obtaining a Google Maps API key (no billing) and implementing SSH connections in a Flutter app for Liquid Galaxy.
---

# Google Maps API & Flutter-LG Connection

This workflow covers the end-to-end process of setting up a Google Maps API key and establishing a secure connection between your Flutter controller and the Liquid Galaxy rig.

## 1. Obtaining a Google Maps API Key (No Billing Required)

1.  **Google Cloud Console**: Log in to [Google Cloud Console](https://console.cloud.google.com/).
2.  **New Project**: Create a new project (e.g., "LG-Controller-Project").
3.  **Enable SDK**: Navigate to **APIs & Services > Library**. Search for **"Maps SDK for Android"** and click **Enable**.
4.  **Bypass Billing**: 
    - When prompted for account/card information, click "Agree & Continue" and then "Continue" without entering details. 
    - Go directly to **APIs & Services > Credentials**.
5.  **Create API Key**: Click **+ CREATE CREDENTIALS > API Key**. Copy your new key.

## 2. Integrating Maps into Flutter (Android)

1.  **Dependency**: Add `google_maps_flutter` to your `pubspec.yaml` or run `flutter pub add google_maps_flutter`.
2.  **AndroidManifest**: Update `android/app/src/main/AndroidManifest.xml`:
    ```xml
    <application>
        <meta-data 
            android:name="com.google.android.geo.API_KEY" 
            android:value="YOUR_API_KEY_HERE"/>
    </application>
    ```

### Basic Map Implementation Logic

```dart
import 'package:flutter/material.dart';
import 'package:google_maps_flutter/google_maps_flutter.dart';

class MapPage extends StatefulWidget {
  const MapPage({super.key});

  @override 
  State<MapPage> createState() => _MapPageState();
}

class _MapPageState extends State<MapPage> {
  late GoogleMapController _controller;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: GoogleMap(
          initialCameraPosition: const CameraPosition(
            target: LatLng(0, 0),
            zoom: 2,
          ),
          onMapCreated: (controller) => _controller = controller,
          onMapTap: (latlng) {
            _controller.animateCamera(CameraUpdate.newLatLng(latlng));
            // Trigger LG movement here
          },
          myLocationButton: false,
        ),
      ),
    );
  }

  @override
  void dispose() {
    _controller.dispose(); 
    super.dispose();
  }
}
```

**Key Points:**
- **`initState()` / `onMapCreated`**: Initialize the controller to interact with the map.
- **`onMapTap`**: Capture user interaction to move the camera and subsequently trigger the SSH command to the Liquid Galaxy rig.
- **`dispose()`**: Crucial for cleaning up resources when the map page is closed.

## 3. Connecting to the Liquid Galaxy Rig

### Credentials Required
- **Master IP**: Run `ifconfig` on the Master VM terminal. Look for the `inet` address.
- **Username**: Usually `lg`.
- **Password**: Usually `lqgalaxy` (or as set during installation).
- **SSH Port**: 22.

### Implementation in Flutter
1.  **Settings Page**: Create a UI with input fields for IP, Port, Username, Password, and Number of VMs.
2.  **SSH Dependency**: Add `dart_ssh2` to your `pubspec.yaml`.
3.  **SSH Service Logic**:
    ```dart
    class SSH {
      SSHClient? _client;
      
      Future<bool?> connectToLG(String host, int port, String user, String pass) async {
        try {
          final socket = await SSHSocket.connect(host, port);
          _client = SSHClient(
            socket,
            username: user,
            onPasswordRequest: () => pass,
          );
          return true;
        } catch (e) {
          print('Connection error: $e');
          return false;
        }
      }

      Future<void> searchPlace(String place) async {
        if (_client == null) return;
        // Command to trigger location search on LG
        await _client!.execute('echo "search=$place" > /tmp/query.txt');
      }
    }
    ```

## 4. Executing Commands
- Use the `execute` method to send shell commands to `lg1`.
- Common Pattern: `echo "command=value" > /tmp/query.txt` triggers movements and state changes on the rig.

---
