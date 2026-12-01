from scene_description import describe_scene

detections = [
    {
        "label": "person",
        "position": "left side",
        "confidence": 0.95
    },
    {
        "label": "laptop",
        "position": "center",
        "confidence": 0.89
    },
    {
        "label": "chair",
        "position": "right side",
        "confidence": 0.92
    }
]

extracted_text = "Welcome to our college"

description = describe_scene(
    detections,
    extracted_text
)

print("Scene Description:")
print(description)