# Mesh Color Applier

**Mesh Color Applier** is a Blender add-on that allows you to quickly apply a set of 5 curated preset colors (ranging from Dark to Light) to selected mesh objects. It keeps your material list clean and consistent.

## Features
- **5 Preset Colors**: Quickly apply Dark 1, Dark 2, Mid, Light 1, or Light 2 colors.
- **Auto-Material Creation**: Automatically creates or reuses materials based on the color name.
- **Principled BSDF**: Uses the standard Principled BSDF shader for compatibility.
- **Batch Processing**: Works on multiple selected objects at once.

## Installation

1. **Download**: Save the `mesh_color_applier.py` file to your computer.
2. **Open Blender**: Launch Blender (Version 3.0.0 or higher recommended).
3. **Preferences**: Go to `Edit` > `Preferences`.
4. **Add-ons**: Select the `Add-ons` tab on the left.
5. **Install**: Click the `Install...` button at the top right.
6. **Select File**: Navigate to where you saved `mesh_color_applier.py`, select it, and click `Install Add-on`.
7. **Enable**: In the list of add-ons, search for "Mesh Color Applier" and check the box to enable it.

## Usage

1. **Select Objects**: In the 3D Viewport, select the mesh objects you want to color.
2. **Open Sidebar**: Press `N` on your keyboard to open the Sidebar if it's not already visible.
3. **Color Tools**: Click on the `Color Tools` tab.
4. **Apply Color**: Click on any of the color buttons (e.g., `DARK 1`, `MID`, `LIGHT 2`) to instantly apply the material to all selected objects.

## Technical Details

- **Location**: View3D > Sidebar > Color Tools
- **Category**: Object
- **Author**: Samudith
- **Version**: 1.2
