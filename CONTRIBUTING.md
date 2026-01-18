# Contributing to MagicWispr

We welcome contributions to MagicWispr! Whether you're fixing a bug, improving the documentation, or adding a new feature, your help is appreciated.

## Getting Started

1. **Fork the Repository**: click the "Fork" button on the top right of this page.
2. **Clone your Fork**:
   ```bash
   git clone https://github.com/your-username/MagicWispr.git
   cd MagicWispr
   ```
3. **Set up a Virtual Environment** (Recommended):
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   ```
4. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Development Workflow

1. **Create a Branch**:
   Always work on a new branch for your changes.
   ```bash
   git checkout -b feature/my-new-feature
   ```

2. **Make Changes**:
   - `MagicWispr.pyw`: Contains the main logic for hotkeys, clipboard, and the system tray.
   - `tts_engine.py`: Contains the Google Cloud TTS logic and audio playback.
   
3. **Test Locally**:
   Run the application and verify that text selection and audio playback work as expected. Check `MagicWispr_debug.log` (in `%TEMP%`) for any unexpected errors.

4. **Code Style**:
   - Follow standard Python PEP 8 guidelines.
   - Ensure variable names remain descriptive (e.g., `text_to_speech` instead of `tts`).
   - Add comments for complex logic.

## Pull Request Process

1. Commit your changes with a clear commit message.
   ```bash
   git commit -m "Add feature: Adjustable playback speed"
   ```
2. Push to your fork.
   ```bash
   git push origin feature/my-new-feature
   ```
3. Submit a Pull Request (PR) to the main repository.
   - Describe what changed and why.
   - Mention any related issues.

## Reporting Issues

If you find a bug or have a feature request, please open an Issue. Include:
- Steps to reproduce the bug.
- Contents of `MagicWispr_debug.log` (from `%TEMP%`) (remove personal info).
- Implementation details if suggesting a feature.

Thank you for contributing!
