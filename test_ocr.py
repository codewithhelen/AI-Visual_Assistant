import cv2
from text_recognition import extract_text

image = cv2.imread("images/test.jpg")

if image is None:
    print("Image not found!")
else:
    text = extract_text(image)

    print("Extracted Text:")
    print(text)