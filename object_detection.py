
from ultralytics import YOLO

model = YOLO("yolov8n.pt")


def detect_objects(image):

    results = model.predict(
        source=image,
        conf=0.35,
        verbose=False
    )

    objects = []
    height, width = image.shape[:2]

    for result in results:
        for box in result.boxes:

            x1, y1, x2, y2 = [
                int(v) for v in box.xyxy[0].tolist()
            ]

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            name = model.names[class_id]

            center = (x1 + x2) / 2

            if center < width / 3:
                position = "left side"
            elif center > 2 * width / 3:
                position = "right side"
            else:
                position = "center"

            objects.append({
                "label": name,
                "position": position,
                "confidence": confidence,
                "box": [x1, y1, x2, y2]
            })

    return objects
