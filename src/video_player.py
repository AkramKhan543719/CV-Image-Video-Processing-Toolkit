import cv2


def play_video():

    video_path = input("\nEnter video path: ").strip().strip('"')

    if not video_path:
        print("❌ No video path provided.")
        return

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("❌ Could not open the video.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    duration = frame_count / fps if fps > 0 else 0

    print("\n===== VIDEO INFORMATION =====")
    print(f"Video      : {video_path}")
    print(f"Resolution : {width} x {height}")
    print(f"FPS        : {fps:.2f}")
    print(f"Frames     : {frame_count}")
    print(f"Duration   : {duration:.2f} seconds")

    print("\nControls:")
    print("P - Pause")
    print("R - Resume")
    print("Q - Quit")

    paused = False

    while True:

        if not paused:

            ret, frame = cap.read()

            if not ret:
                break

            cv2.imshow(
                "Video Player - P: Pause | R: Resume | Q: Quit",
                frame
            )

        delay = int(1000 / fps) if fps > 0 and not paused else 30

        key = cv2.waitKey(delay) & 0xFF

        if key == ord("q"):
            break

        elif key == ord("p"):
            paused = True

        elif key == ord("r"):
            paused = False

    cap.release()
    cv2.destroyAllWindows()