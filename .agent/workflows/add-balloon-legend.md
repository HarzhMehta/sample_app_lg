---
description: Logic for displaying logos, legends, and info balloons on specific slave screens.
---

# Balloon and Legend Overlay Workflow

This workflow explains how to target the leftmost or rightmost screens for specific UI elements like logos, legends, or information balloons.

## 1. Targeting Logic
When working with a multi-screen rig, the Master node orchestrates slaves by updating specific `.kml` files in its web server.

- **Master screen**: `slave_1.kml`
- **Rightmost screen**: `slave_2.kml` (in most common configurations)
- **Leftmost screen**: `slave_3.kml` (in most common configurations)

### Dynamic Calculation
```dart
int leftRig = (numberOfRigs / 2).floor() + 2;
int rightRig = (numberOfRigs / 2).floor() + 1;
```

## 2. Adding a Logo/Legend (Leftmost Screen)
Logos and legends are typically placed on the leftmost screen to avoid obstructing the central view.
- Send the KML content to `slave_[leftRig].kml`.
- Content example:
  ```xml
  <ScreenOverlay>
    <name>Logo</name>
    <Icon><href>https://example.com/logo.png</href></Icon>
    <overlayXY x="0" y="1" xunits="fraction" yunits="fraction"/>
    <screenXY x="0.02" y="0.95" xunits="fraction" yunits="fraction"/>
  </ScreenOverlay>
  ```
- Command: `echo '$logoKML' > /var/www/html/kml/slave_$leftRig.kml`

## 3. Adding an Info Balloon (Rightmost Screen)
Information balloons or detailed data summaries are often placed on the rightmost screen.
- Send the KML content to `slave_[rightRig].kml`.
- Ensure the balloon is pinned to a logical coordinate or a screen overlay.
- Command: `echo '$balloonKML' > /var/www/html/kml/slave_$rightRig.kml`

## 4. Cleaning Up Overlays
- To remove an overlay, send an empty KML or a KML with a blank ScreenOverlay to the target screen file.
