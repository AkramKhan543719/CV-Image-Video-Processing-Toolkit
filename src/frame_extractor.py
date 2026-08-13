import cv2
from pathlib import Path


def extract_frames():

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

    if fps <= 0:
        print("❌ Could not determine video FPS.")
        cap.release()
        return

    interval_input = input(
        "\nExtract one frame every how many seconds? "
    ).strip()

    try:
        interval = float(interval_input)

        if interval <= 0:
            raise ValueError

    except ValueError:
        print("❌ Please enter a valid positive number.")
        cap.release()
        return

    output_dir = Path("output") / "frames"
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    frame_interval = max(1, int(fps * interval))

    frame_number = 0
    saved_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        if frame_number % frame_interval == 0:

            output_path = (
                output_dir /
                f"frame_{saved_count:04d}.jpg"
            )

            cv2.imwrite(
                str(output_path),
                frame
            )

            saved_count += 1

        frame_number += 1

    cap.release()

    print("\n===== FRAME EXTRACTION =====")
    print(f"Total frames processed : {frame_number}")
    print(f"Frames extracted       : {saved_count}")
    print(f"Saved to               : {output_dir}")