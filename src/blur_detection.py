import cv2


def detect_blur():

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

    # Calculate Laplacian variance
    blur_score = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    # Threshold for classification
    threshold = 100.0

    if blur_score < threshold:
        status = "BLURRY"
    else:
        status = "SHARP"

    print("\n===== BLUR DETECTION =====")
    print(f"Image Path : {image_path}")
    print(f"Blur Score : {blur_score:.2f}")
    print(f"Status     : {status}")