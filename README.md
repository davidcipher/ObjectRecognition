# Object Recognition

## Get the project

Run in PowerShell with Git and Python 3.14 installed:

```powershell
git clone https://github.com/davidcipher/ObjectRecognition.git
cd ObjectRecognition
Invoke-WebRequest -Uri 'https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11n.pt' -OutFile 'yolo11n.pt'
```

Then follow the environment setup below before launching. Virtual environments and third-party model files are not committed. Launch from your cloned project folder using .\.venv\Scripts\python.exe main.py.


One fullscreen mirrored webcam window with boxes, object names and confidence scores. Uses Python, OpenCV and the small pretrained YOLO11n model. No training, separate GUI, mouse control or recording.

## Launch (PowerShell)

```powershell
# From your cloned project folder:
.\.venv\Scripts\python.exe main.py
```

Point the webcam at everyday objects. Press **Esc** while the preview is focused, close the window, or press Ctrl+C in the terminal to exit. Use `main.py --camera 1` for another camera.

The model recognizes its 80 COCO object categories, including person, cell phone, bottle and chair; it cannot recognize every object or identify people. Labels may be wrong or objects may be missed. Confidence scores are model estimates, not guarantees.

CPU inference uses 480-pixel input with the lightweight YOLO11n model, balancing image detail and processing cost. This processes more detail than the previous 320-pixel setting but may reduce FPS. Actual performance depends on the machine and is unverified. The FPS counter measures processing throughput. Small or distant objects may be missed; use good lighting and bring objects closer. Close other camera apps and allow desktop camera access in Windows Settings.

## Setup

Use Python 3.14 on Windows. Create a local environment after cloning:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Keep `yolo11n.pt` beside main.py. Model download: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11n.pt
Official model documentation: https://docs.ultralytics.com/models/yolo11/
Ultralytics software and models are subject to its AGPL-3.0 or enterprise licensing terms.

The app, model inference and webcam were not run during setup, as requested. Only dependency installation is checked. Webcam frames are processed locally and are not saved by this app.
