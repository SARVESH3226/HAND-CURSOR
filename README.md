# Hand Mouse (Hand & Finger Gesture Mouse Controller)

Control your mouse with your webcam using hand tracking.

## Features
- Cursor movement with your index finger
- Left click via thumb–index pinch (hold to drag if enabled)
- Right click via thumb–middle pinch
- Two-finger vertical scrolling
- Simple Tk UI to tweak sensitivity, smoothing, thresholds
- Pause/Resume (Space) and Quit (q) shortcuts

## Requirements
- Python 3.9+
- Webcam
- Windows/macOS/Linux

### Install dependencies
```bash
pip install -r requirements.txt
```

If `pyautogui` asks for additional backends on Linux (like `python3-xlib`), install them via your package manager.

## Run
```bash
python hand_mouse.py
```

### Notes
- If the preview window is black or frozen, try a different **camera index** in the UI (0/1/2...).
- Move the hand within the camera frame and keep good lighting.
- If the cursor moves too fast or shaky, increase **smoothing** and reduce **sensitivity**.
- If clicks trigger too easily, **lower** the pinch thresholds; if they don't trigger, **raise** them.
- Drag mode: when enabled, holding a thumb–index pinch keeps the left button down (drag). Release your pinch to drop.
- PyAutoGUI’s fail-safe is disabled; if needed, re-enable by removing `pyautogui.FAILSAFE = False` in the code.

## Packaging to EXE (optional)
You can bundle it with PyInstaller:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed hand_mouse.py
```
On first launch, give the app access to your **camera** and **screen control** (macOS).

## Troubleshooting
- **Cursor won't move**: Ensure only your **index** is up (middle down) for move mode.
- **Clicks happen randomly**: Increase pinch thresholds a bit and improve lighting.
- **Laggy**: Lower the camera resolution in code or close heavy apps.
- **Right click not working**: Try a slightly larger "Pinch (Right) Threshold".
- **Linux scroll direction**: If inverted, change the sign of `dy` in the code where `pyautogui.scroll` is called.
