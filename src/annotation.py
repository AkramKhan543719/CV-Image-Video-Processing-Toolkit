import cv2
from pathlib import Path


drawing = False
start_x = 0
start_y = 0
current_image = None


def mouse_callback(event, x, y, flags, param):
    global drawing
    global start_x
    global start_y
    global current_image

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        start_x = x
        start_y = y

    elif event == cv2.EVENT_MOUSEMOVE and drawing:
        display = current_image.copy()

        cv2.rectangle(
            display,
            (start_x, start_y),
            (x, y),
            (0, 255, 0),
            2
        )

        cv2.imshow("Annotation Tool", display)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False

        cv2.rectangle(
            current_image,
            (start_x, start_y),
            (x, y),
            (0, 255, 0),
            2
        )

        cv2.imshow("Annotation Tool", current_image)


def annotate_image():

    global current_image

    image_path = input(
        "\nEnter image path: "
    ).strip().strip('"')

    if not image_path:
        print("❌ No image path provided.")
        return

    image = cv2.imread(image_path)

    if image is None:
        print("❌ Could not read the image.")
        return

    current_image = image.copy()

    cv2.namedWindow("Annotation Tool")
    cv2.setMouseCallback(
        "Annotation Tool",
        mouse_callback
    )

    print("\n===== IMAGE ANNOTATION TOOL =====")
    print("Use the mouse to draw bounding boxes.")
    print("S - Save annotated image")
    print("Q - Quit")

    while True:

        cv2.imshow(
            "Annotation Tool",
            current_image
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("s"):

            output_dir = Path("output")
            output_dir.mkdir(exist_ok=True)

            output_path = (
                output_dir / "annotated_image.jpg"
            )

            cv2.imwrite(
                str(output_path),
                current_image
            )

            print(
                f"\n✅ Annotated image saved to: "
                f"{output_path}"
            )

        elif key == ord("q"):
            break

    cv2.destroyAllWindows()