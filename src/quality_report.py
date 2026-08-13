import cv2
from pathlib import Path


def generate_quality_report():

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

    # --------------------------------
    # Image Information
    # --------------------------------

    height, width = image.shape[:2]

    # --------------------------------
    # Brightness Analysis
    # --------------------------------

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    brightness_score = float(gray.mean())

    if brightness_score < 60:
        brightness_status = "TOO DARK"

    elif brightness_score > 200:
        brightness_status = "TOO BRIGHT"

    else:
        brightness_status = "NORMAL"

    # --------------------------------
    # Blur Analysis
    # --------------------------------

    blur_score = float(
        cv2.Laplacian(
            gray,
            cv2.CV_64F
        ).var()
    )

    blur_threshold = 100.0

    if blur_score < blur_threshold:
        blur_status = "BLURRY"

    else:
        blur_status = "SHARP"

    # --------------------------------
    # Overall Quality
    # --------------------------------

    if (
        brightness_status == "NORMAL"
        and blur_status == "SHARP"
    ):
        overall_quality = "GOOD"

        recommendation = (
            "Image quality is suitable for "
            "further computer vision processing."
        )

    elif (
        brightness_status != "NORMAL"
        and blur_status == "BLURRY"
    ):
        overall_quality = "POOR"

        recommendation = (
            "Improve lighting and image sharpness "
            "before further processing."
        )

    else:
        overall_quality = "ACCEPTABLE"

        recommendation = (
            "Image can be processed, but one or more "
            "quality conditions should be reviewed."
        )

    # --------------------------------
    # Generate Report
    # --------------------------------

    report = f"""
============================================================
                 IMAGE QUALITY REPORT
============================================================

Image Path        : {image_path}

Image Resolution  : {width} x {height}

------------------------------------------------------------
BRIGHTNESS ANALYSIS
------------------------------------------------------------

Brightness Score  : {brightness_score:.2f}
Brightness Status : {brightness_status}

------------------------------------------------------------
BLUR ANALYSIS
------------------------------------------------------------

Blur Score        : {blur_score:.2f}
Blur Status       : {blur_status}

------------------------------------------------------------
OVERALL ASSESSMENT
------------------------------------------------------------

Overall Quality   : {overall_quality}

Recommendation:
{recommendation}

============================================================
                    END OF REPORT
============================================================
"""

    # Display report
    print(report)

    # --------------------------------
    # Save Report
    # --------------------------------

    output_dir = Path("output")
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    report_path = (
        output_dir / "image_quality_report.txt"
    )

    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    print(
        f"📄 Report saved to: {report_path}"
    )
    