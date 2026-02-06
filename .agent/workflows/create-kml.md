---
description: Patterns and procedures for generating 2D and 3D KML files for the Liquid Galaxy rig.
---

# KML Generation Workflow (2D/3D)

This workflow defines how to generate and deploy KML files to visualize data on the Liquid Galaxy screens.

## 1. KML Structure (2D Points)
- Use standard `<Placemark>` tags for 2D points.
- Include `<Point>` with `<coordinates>`.
- Structure:
  ```xml
  <Placemark>
    <name>LG Master Point</name>
    <Point>
      <coordinates>-0.12,51.50,0</coordinates>
    </Point>
  </Placemark>
  ```

## 2. KML Structure (3D Features)
- Use `<LookAt>` or `<Camera>` tags to define the 3D perspective.
- Control `heading`, `tilt`, and `range` for dramatic effects.
- For 3D models or paths, use `<LineString>` with `<altitudeMode>absolute</altitudeMode>`.

## 3. Tour Generation (3D Motion)
- Use `<gx:Tour>` to create dynamic movements.
- Coordinate multiple `<gx:FlyTo>` elements to navigate through the 3D space.

## 4. Deployment to Master
- KMLs are typically sent to the Master node's web directory: `/var/www/html/kml/`.
- Use SSH to `echo` the KML content into a file:
  ```bash
  echo '[KML_CONTENT]' > /var/www/html/kml/master.kml
  ```

## 5. Updating the Query File
- To trigger Google Earth to move to a location, write to `/tmp/query.txt` on the Master node:
  ```bash
  echo "flytoview=<LookAt>...</LookAt>" > /tmp/query.txt
  ```