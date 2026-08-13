import cv2


def detect_brightness():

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

    # Convert image to grayscale
    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    # Calculate average brightness
    brightness_score = float(gray.mean())

    # Classify brightness
    if brightness_score < 60:
        status = "TOO DARK"

    elif brightness_score > 200:
        status = "TOO BRIGHT"

    else:
        status = "NORMAL"

    print("\n===== BRIGHTNESS DETECTION =====")
    print(f"Image Path       : {image_path}")
    print(f"Brightness Score : {brightness_score:.2f}")
    print(f"Status            : {status}")