# MagicWispr

MagicWispr is a lightweight system tray application for Windows that reads selected text aloud using Google Cloud's advanced Text-to-Speech (TTS) API. It is designed to be a "Wispr Clone," improving productivity by allowing users to listen to emails, documents, or code comments without breaking focus.

## Features

- **Background Operation**: Runs quietly in the system tray.
- **Global Hotkey**: Trigger text-to-speech with `Ctrl+Shift+F12` from any application.
- **Smart Clipboard Handling**: Automatically captures selected text (mimics `Ctrl+C`).
- **High-Quality Voice**: Uses Google Cloud's `en-US-Wavenet-D` neural voice for natural-sounding audio.
- **Native Playback**: Plays audio directly using Windows API (winsound), requiring no external media players.

## Prerequisites

- Windows OS (Required for `winsound` and `pystray` Windows implementation).
- Python 3.8 or higher.
- A Google Cloud Platform (GCP) project with the **Text-to-Speech API** enabled.

## Installation

1. **Clone the repository** (or download the source code):
   ```bash
   git clone <repository-url>
   cd MagicWispr
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Google Cloud Credentials
To use the Text-to-Speech API, you must provide a Google Cloud Service Account key.

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create or select a project.
3. Enable the **Cloud Text-to-Speech API**.
4. Create a Service Account and download the JSON key.
5. Rename the file to `credentials.json` and place it in the root directory of the application:
   ```
   MagicWispr/
   ├── MagicWispr.pyw
   ├── credentials.json  <-- Place here
   ├── ...
   ```

## Usage

1. **Start the Application**:
   Run the main script using Python. Using `.pyw` ensures it runs without a console window.
   ```bash
   python MagicWispr.pyw
   ```
   *Alternatively, double-click `MagicWispr.pyw` in File Explorer.*

2. **System Tray**:
   You should see a new icon in your system tray (bottom right). Hovering over it will show "Wispr Clone".

3. **Read Text**:
   - Highlight any text in any application (Browser, Word, IDE, etc.).
   - Press **`Ctrl+Shift+F12`**.
   - The application will capture the text and read it aloud effortlessly.

4. **Exit**:
   Right-click the system tray icon and select **Exit**.

## Troubleshooting

- **No Audio**:
  - Ensure `credentials.json` is valid and the API is enabled in Google Cloud.
  - Check your system volume.
  - Text selection might have failed; try selecting text again and pressing the hotkey.

- **Hotkey Conflicts**:
  - The default hotkey is `Ctrl+Shift+F12`. If this conflicts with another application, you can modify the `HOTKEY` variable in `MagicWispr.pyw`.

- **Logs**:
  - Check `MagicWispr_debug.log` in your system temporary directory (usually `%TEMP%`) for detailed error messages and status updates.

## Project Structure

- `MagicWispr.pyw`: Main application entry point, handles UI (tray), hotkeys, and clipboard logic.
- `tts_engine.py`: Handles interaction with Google Cloud TTS API and audio playback.
- `requirements.txt`: Python package dependencies.
- `debug.log`: Application runtime logs.
