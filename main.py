"""One-window webcam object detection. Esc exits; no recording."""
import argparse
import os
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.environ.setdefault('YOLO_CONFIG_DIR', str(ROOT / '.yolo'))
os.environ.setdefault('YOLO_OFFLINE', 'true')

import cv2
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--camera', type=int, default=0)
    args = parser.parse_args()
    camera = None
    title = 'Object Recognition'
    try:
        model_path = ROOT / 'yolo11n.pt'
        if not model_path.is_file():
            raise RuntimeError('Missing yolo11n.pt beside main.py. See README.md.')
        print('Loading model. First startup may take a moment...')
        model = YOLO(str(model_path), task='detect')
        camera = cv2.VideoCapture(args.camera, cv2.CAP_DSHOW)
        if not camera.isOpened():
            raise RuntimeError('Camera unavailable. Close other camera apps and check Windows camera permissions.')
        camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cv2.namedWindow(title, cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)
        cv2.setWindowProperty(title, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        fps_start = time.perf_counter()
        frames, fps = 0, 0.0
        while True:
            ok, frame = camera.read()
            if not ok:
                raise RuntimeError('Camera frame lost. Please restart the app.')
            frame = cv2.flip(frame, 1)
            result = model.predict(frame, imgsz=480, conf=0.45, device='cpu',
                                   verbose=False, save=False)[0]
            preview = result.plot()
            frames += 1
            now = time.perf_counter()
            if now-fps_start >= 0.5:
                fps = frames/(now-fps_start)
                frames, fps_start = 0, now
            cv2.rectangle(preview, (0,0), (preview.shape[1],32), (25,25,25), -1)
            cv2.putText(preview, f'{fps:.1f} FPS | Esc: exit', (10,23),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 1)
            cv2.imshow(title, preview)
            if cv2.waitKey(1) & 0xFF == 27:
                break
            if cv2.getWindowProperty(title, cv2.WND_PROP_VISIBLE) < 1:
                break
    except KeyboardInterrupt:
        pass
    except Exception as exc:
        print(f'Object Recognition: {exc}')
        return 1
    finally:
        if camera is not None:
            camera.release()
        cv2.destroyAllWindows()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
