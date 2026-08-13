import cv2


def view_image():

    image_path = input("\nEnter image path: ").strip().strip('"')

    if not image_path:
        print("❌ No image path provided.")
        return

    image = cv2.imread(image_path)

    if image is None:
        print("❌ Could not read the image.")
        return

    print("\nImage loaded successfully.")
    print(f"Image: {image_path}")
    print(f"Width : {image.shape[1]} pixels")
    print(f"Height: {image.shape[0]} pixels")

    cv2.imshow("Image Viewer - Press Q to close", image)

    while True:
        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break

    cv2.destroyAllWindows()