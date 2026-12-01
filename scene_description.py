def describe_scene(detections, extracted_text=""):

    # Check whether objects are detected
    if not detections:

        summary = "I could not identify familiar objects in this image."

    else:

        labels = [
            item["label"] for item in detections
        ]

        unique_labels = list(dict.fromkeys(labels))

        parts = []

        for label in unique_labels:

            matching = [
                item for item in detections
                if item["label"] == label
            ]

            positions = list(dict.fromkeys(
                item["position"] for item in matching
            ))

            count = len(matching)

            if count == 1:
                object_name = label
            else:
                object_name = label + "s"

            description = (
                f"{count} {object_name} on the "
                f"{' and '.join(positions)}"
            )

            parts.append(description)

        summary = (
            "I can identify " + "; ".join(parts) + "."
        )

    # Add OCR information
    if extracted_text:

        summary += (
            " The visible text in the image is: "
            + extracted_text
        )

    else:

        summary += " No readable text was found."

    return summary