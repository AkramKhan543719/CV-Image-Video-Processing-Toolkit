import cv2


def count_fps():

    video_path = input(
        "\nEnter video path: "
    ).strip().strip('"')

    if not video_path:
        print("❌ No video path provided.")
        return

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("❌ Could not open the video.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)

    frame_count = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    width = int(
        cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    )

    height = int(
        cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    )

    if fps > 0:
        duration = frame_count / fps
    else:
        duration = 0

    print("\n===== FPS COUNTER =====")
    print(f"Video      : {video_path}")
    print(f"FPS        : {fps:.2f}")
    print(f"Frames     : {frame_count}")
    print(f"Resolution : {width} x {height}")
    print(f"Duration   : {duration:.2f} seconds")

    cap.release()