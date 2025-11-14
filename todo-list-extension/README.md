# To-Do List Web Extension

A simple, elegant, and feature-rich to-do list browser extension to help you manage your daily tasks efficiently.

## Features

- ✅ **Add Tasks**: Quickly add new tasks with a clean interface
- ☑️ **Check/Uncheck**: Mark tasks as completed with checkboxes
- 🗑️ **Delete Tasks**: Remove individual tasks
- 🧹 **Clear Completed**: Remove all completed tasks at once
- 📊 **Statistics**: View total and completed task counts
- 💾 **Persistent Storage**: Your tasks are saved automatically
- 🎨 **Beautiful UI**: Modern gradient design with smooth animations

## Installation

### Chrome/Edge

1. **Prepare Icons** (see ICONS_README.txt for details):
   - You need to create icon16.png, icon48.png, and icon128.png
   - Or convert the provided icon.svg file
   - Place them in the `todo-list-extension` directory

2. **Load the Extension**:
   - Open Chrome/Edge and navigate to `chrome://extensions/`
   - Enable "Developer mode" (toggle in top-right corner)
   - Click "Load unpacked"
   - Select the `todo-list-extension` folder
   - The extension will appear in your browser toolbar

### Firefox

1. **Prepare Icons** (same as above)

2. **Load the Extension**:
   - Open Firefox and navigate to `about:debugging#/runtime/this-firefox`
   - Click "Load Temporary Add-on"
   - Navigate to the `todo-list-extension` folder
   - Select the `manifest.json` file
   - The extension will appear in your browser toolbar

**Note**: In Firefox, temporary extensions are removed when the browser is closed. For permanent installation, you would need to package and sign the extension.

## Usage

1. **Add a Task**:
   - Click the extension icon in your browser toolbar
   - Type your task in the input field
   - Click "Add" or press Enter

2. **Complete a Task**:
   - Click the checkbox next to the task

3. **Delete a Task**:
   - Click the "Delete" button next to the task

4. **Clear Completed Tasks**:
   - Click the "Clear Completed" button at the bottom

## File Structure

```
todo-list-extension/
├── manifest.json       # Extension configuration
├── popup.html         # Main UI structure
├── styles.css         # Styling and animations
├── popup.js           # Functionality and logic
├── icon.svg          # SVG icon template
├── icon16.png        # 16x16 icon (you need to create)
├── icon48.png        # 48x48 icon (you need to create)
├── icon128.png       # 128x128 icon (you need to create)
├── ICONS_README.txt  # Icon setup instructions
└── README.md         # This file
```

## Technical Details

- **Manifest Version**: 3 (latest standard)
- **Storage**: Uses chrome.storage.sync API for persistent data
- **Permissions**: Only requires storage permission
- **Compatibility**: Works with Chrome, Edge, and Firefox (with minor adjustments)

## Customization

You can customize the extension by editing:

- **Colors**: Modify the gradient colors in `styles.css` (look for `#667eea` and `#764ba2`)
- **Size**: Adjust the `width` in `styles.css` body selector
- **Fonts**: Change the `font-family` in `styles.css`

## Troubleshooting

**Extension icon doesn't appear**:
- Make sure you've created the icon files (see ICONS_README.txt)
- Check that the icon files are in the correct directory
- Try reloading the extension

**Tasks not saving**:
- Check that the extension has storage permissions
- Make sure you're not in incognito/private mode (unless you've enabled the extension there)

**Extension not loading**:
- Verify all files are in the same directory
- Check the browser console for error messages
- Ensure manifest.json is properly formatted

## Future Enhancements

Possible features to add:
- Task priorities or categories
- Due dates and reminders
- Search/filter functionality
- Export tasks to file
- Task editing capability
- Dark mode toggle
- Keyboard shortcuts

## License

Free to use and modify for personal or commercial projects.

## Support

For issues or questions, please refer to the browser's extension documentation:
- [Chrome Extension Development](https://developer.chrome.com/docs/extensions/)
- [Firefox Extension Development](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions)
