from object_detection import detect_objects
import cv2

image = cv2.imread("images/test.jpg")

if image is None:
    print("Image not found!")
else:
    objects = detect_objects(image)

    for obj in objects:
        print(obj)