ICON SETUP INSTRUCTIONS
========================

The extension requires icon files in PNG format. You need to create three icon files:
- icon16.png (16x16 pixels)
- icon48.png (48x48 pixels)
- icon128.png (128x128 pixels)

OPTION 1: Convert the provided SVG
-----------------------------------
Use the provided icon.svg file and convert it to PNG at different sizes using:
- Online tool: https://cloudconvert.com/svg-to-png
- Or install Inkscape/ImageMagick and run:
  convert icon.svg -resize 16x16 icon16.png
  convert icon.svg -resize 48x48 icon48.png
  convert icon.svg -resize 128x128 icon128.png

OPTION 2: Create your own icons
--------------------------------
Create custom icons using:
- https://www.canva.com
- https://www.figma.com
- Any image editor

OPTION 3: Use placeholder icons
--------------------------------
For testing purposes, you can create simple colored squares:
- Create 16x16, 48x48, and 128x128 PNG files
- Name them icon16.png, icon48.png, icon128.png
- The extension will work with any PNG files

Place all icon files in the todo-list-extension directory.
