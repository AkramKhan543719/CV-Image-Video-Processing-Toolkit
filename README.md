# CV Image & Video Processing Toolkit

A modular Python-based computer vision toolkit for performing essential
image and video processing operations through a single command-line
interface.

The toolkit brings together commonly required computer vision utilities
such as image viewing, video playback, image annotation, frame extraction,
blur detection, brightness analysis, FPS analysis, and automated image
quality assessment.

---

## Overview

Computer vision workflows frequently require a collection of small but
essential image and video processing operations before advanced analysis
can be performed.

This project provides these operations through a unified and modular
toolkit.

The application is designed around a simple command-line interface where
the user selects an operation and provides the required image or video
path at runtime.

### Core Capabilities

- Image viewing
- Video playback
- Image annotation
- Video frame extraction
- Blur detection
- Brightness detection
- FPS and video metadata analysis
- Automated image quality assessment
- Text-based quality report generation

---

## Architecture

The toolkit follows a modular architecture in which each computer vision
operation is implemented independently and controlled through a central
application interface.

```text
                         +----------------------+
                         |       USER           |
                         +----------+-----------+
                                    |
                                    v
                         +----------------------+
                         |      main.py         |
                         |   Main Menu / CLI    |
                         +----------+-----------+
                                    |
            +-----------------------+-----------------------+
            |                       |                       |
            v                       v                       v
     +-------------+         +-------------+         +-------------+
     | Image Tools |         | Video Tools |         |  Analysis   |
     +------+------+         +------+------+         +------+------+
            |                       |                       |
     +------+------+          +------+------+       +------+------+
     |             |          |             |       |      |      |
     v             v          v             v       v      v      v
 Image         Annotation   Video       Frame     Blur  Brightness Quality
 Viewer          Tool       Player     Extractor Detection Detection Report
                                             |
                                             v
                                       FPS Analysis
Project Structure

text
CV-Image-Video-Processing-Toolkit/
│
├── input/
│   └── Local test images and videos
│
├── output/
│   ├── Annotated images
│   ├── Extracted frames
│   └── Generated reports
│
├── src/
│   ├── image_viewer.py
│   ├── video_player.py
│   ├── annotation.py
│   ├── frame_extractor.py
│   ├── blur_detection.py
│   ├── brightness_detection.py
│   ├── fps_counter.py
│   └── quality_report.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
Features
1. Image Viewer
Loads and displays an image provided by the user.

The viewer also displays basic image information such as:

Image path

Image width

Image height

Processing Flow

text
Image Path
    |
    v
OpenCV Image Loading
    |
    v
Image Validation
    |
    v
Image Information
    |
    v
Display Image
The user can close the viewer using the Q key.

2. Video Player
Provides basic video playback using OpenCV.

The player reads video frames sequentially and displays them in real
time.

Video Information

The application extracts:

Resolution

FPS

Total frame count

Duration

Controls

P → Pause

R → Resume

Q → Quit

Processing Flow

text
Video Path
    |
    v
VideoCapture
    |
    v
Read Frames
    |
    v
Display Frames
    |
    +---- P → Pause
    |
    +---- R → Resume
    |
    +---- Q → Exit
3. Image Annotation Tool
Provides a basic mouse-driven annotation interface.

Users can draw rectangular bounding boxes around objects in an image.

Workflow

text
Image
  |
  v
Display Image
  |
  v
Mouse Selection
  |
  v
Bounding Box
  |
  v
Annotated Image
  |
  v
Save to output/
Controls

Mouse Drag → Draw Bounding Box

S → Save Annotation

Q → Exit

The annotated image is saved to:

text
output/annotated_image.jpg
This provides a foundation for manual image annotation workflows used in
computer vision datasets.

4. Video Frame Extractor
Extracts individual frames from a video at a user-defined time interval.

For example, if the user enters:

text
2
the application extracts approximately one frame every two seconds.

Processing Flow

text
Video
  |
  v
Read FPS
  |
  v
Calculate Frame Interval
  |
  v
Read Frames
  |
  v
Select Frames
  |
  v
Save JPEG Images
Extracted frames are stored under:

text
output/frames/
Example:

text
output/
└── frames/
    ├── frame_0000.jpg
    ├── frame_0001.jpg
    ├── frame_0002.jpg
    └── ...
5. Blur Detection
Determines whether an image is likely to be blurry or sharp.

The implementation uses the variance of the Laplacian as a simple
image sharpness metric.

Processing Pipeline

text
Image
  |
  v
Grayscale Conversion
  |
  v
Laplacian Operator
  |
  v
Variance Calculation
  |
  v
Blur Score
  |
  +--------+
  |        |
  v        v
Low Score High Score
  |        |
  v        v
BLURRY    SHARP
Interpretation

A lower Laplacian variance generally indicates fewer high-frequency
edges and therefore a potentially blurry image.

The current implementation uses a configurable threshold of 100.0.

text
Blur Score < 100  → BLURRY
Blur Score ≥ 100  → SHARP
The threshold can be calibrated for different camera systems and
datasets.

6. Brightness Detection
Analyzes the overall brightness of an image.

The image is converted to grayscale and the average pixel intensity is
calculated.

Pixel intensity approximately ranges from:

text
0   → Black
255 → White
Processing Pipeline

text
Image
  |
  v
Grayscale Conversion
  |
  v
Mean Pixel Intensity
  |
  v
Brightness Score
  |
  +-----------------------------+
  |             |               |
  v             v               v
< 60          60–200           > 200
  |             |               |
  v             v               v
Too Dark      Normal         Too Bright
The current classification thresholds are:

text
< 60      → TOO DARK
60–200    → NORMAL
> 200     → TOO BRIGHT
7. FPS Counter
Analyzes video metadata and reports the video's frame rate.

The module extracts:

Frames per second

Total frame count

Video resolution

Duration

Duration Calculation

When FPS is available:

text
Duration = Total Frames / FPS
Example

text
===== FPS COUNTER =====

FPS        : 30.00
Frames     : 900
Resolution : 1920 x 1080
Duration   : 30.00 seconds
This information is useful when evaluating video sources for computer
vision pipelines.

8. Image Quality Report
Combines basic image-quality measurements into a single report.

The current report evaluates:

Image resolution

Brightness

Blur/sharpness

The system generates an overall assessment:

GOOD

ACCEPTABLE

POOR

Assessment Flow

text
                   IMAGE
                     |
          +----------+----------+
          |                     |
          v                     v
     Brightness               Blur
      Analysis               Analysis
          |                     |
          +----------+----------+
                     |
                     v
             Overall Assessment
                     |
                     v
             Quality Report
                     |
                     v
              output/*.txt
Quality Interpretation

GOOD

The image has normal brightness and sufficient sharpness according to
the configured thresholds.

ACCEPTABLE

The image can still be processed, but one or more quality conditions
should be reviewed.

POOR

Multiple quality conditions indicate that the image may require
improvement before further computer vision processing.

Application Workflow
The complete application is accessed through a central menu.

text
============================================================
          IMAGE & VIDEO PROCESSING TOOLKIT
============================================================

1. Image Viewer
2. Video Player
3. Image Annotation
4. Frame Extractor
5. Blur Detection
6. Brightness Detection
7. FPS Counter
8. Image Quality Report
9. Exit

Enter Choice:
Each option invokes an independent processing module.

Technologies Used
Programming Language

Python

Computer Vision

OpenCV

Numerical Processing

NumPy

Image Processing

Pillow

Installation
Prerequisites
Make sure Python is installed and available from the command line.

Verify:

bash
python --version
or on Windows:

bash
py --version
Clone the Repository
bash
git clone https://github.com/AkramKhan543719/CV-Image-Video-Processing-Toolkit.git
Navigate to the project:

bash
cd CV-Image-Video-Processing-Toolkit
Install Dependencies
bash
py -m pip install -r requirements.txt
or:

bash
pip install -r requirements.txt
Running the Application
From the project root:

bash
py main.py
The application will display the main menu.

Select the required operation and provide the image or video path when
prompted.

Input Handling
The application accepts file paths at runtime instead of relying on
hard-coded filenames.

For example:

text
Enter image path:
C:\Users\User\Pictures\retail_shelf.jpg
or:

text
Enter video path:
C:\Users\User\Videos\sample.mp4
This allows the same application to process different images and videos
without modifying the source code.

Output
Generated files are stored in the output directory.

Possible outputs include:

text
output/
│
├── annotated_image.jpg
│
├── image_quality_report.txt
│
└── frames/
    ├── frame_0000.jpg
    ├── frame_0001.jpg
    └── ...
Input media and generated output files are excluded from version control
through .gitignore.

Computer Vision Concepts Demonstrated
This project provides practical implementation of several fundamental
computer vision concepts.

Image Processing

Image loading

Image display

Image dimensions

Grayscale conversion

Pixel intensity analysis

Video Processing

Video capture

Frame-by-frame processing

Frame extraction

FPS analysis

Video metadata extraction

Image Quality

Blur detection

Sharpness estimation

Brightness analysis

Image quality assessment

Annotation

Mouse event handling

Coordinate extraction

Bounding box drawing

Annotated image generation

Software Engineering

Modular architecture

Separation of functionality

Reusable Python modules

Centralized application interface

Runtime input handling

Output management

Error handling

Error Handling
The toolkit performs basic validation for:

Missing image paths

Missing video paths

Invalid image files

Invalid video files

Invalid extraction intervals

Unsupported or unreadable input media

The application reports errors to the user rather than terminating the
entire program unnecessarily.

Design Principles
The project follows several simple engineering principles.

Modular Design

Each computer vision operation is implemented in a separate module.

Reusability

Functions can be imported and reused independently from the main
application.

Runtime Configuration

Input files are provided at runtime instead of being permanently
hard-coded.

Separation of Concerns

The main application handles navigation while individual modules handle
specific processing operations.

Extensibility

New computer vision utilities can be added as independent modules and
connected to the central menu.

Limitations
This project is designed as a lightweight computer vision processing
toolkit rather than a complete production-grade vision system.

Blur Detection

The Laplacian variance method is a simple sharpness metric. Its
classification threshold may need calibration for different cameras,
resolutions, lighting conditions, and application domains.

Brightness Detection

Average grayscale intensity provides a global brightness estimate.
It does not independently identify local illumination problems,
backlighting, shadows, or uneven exposure.

Annotation

The current annotation tool supports rectangular bounding boxes and
manual interaction. It does not currently provide advanced polygon,
segmentation, or automated object annotation.

Frame Extraction

Frame extraction is based on a fixed time interval. More advanced
sampling strategies can be introduced for scene-change detection or
content-aware extraction.

Quality Assessment

The current quality report uses brightness and blur as its primary
quality indicators. It is not intended to replace a comprehensive
image-quality model.

Future Enhancements
Potential future improvements include:

Real-time camera input

RTSP stream support

Batch image processing

Batch video processing

Multiple annotation shapes

Polygon annotations

Automatic object detection

YOLO-based detection

Object tracking

Scene-change based frame extraction

Advanced image-quality metrics

JSON report generation

CSV report generation

Annotated quality-report images

Graphical user interface

Web-based interface

Real-time FPS monitoring

Configurable processing thresholds

Project Status
Status: Functional Prototype

Implemented

Image Viewer

Video Player

Image Annotation Tool

Frame Extractor

Blur Detection

Brightness Detection

FPS Counter

Image Quality Report

Runtime image/video path input

Modular source structure

Output generation

Basic error handling

Planned

Real-time RTSP processing

Automated object detection

Advanced annotation

Batch processing

GUI

Advanced quality metrics

Learning Outcomes
Through this project, the following practical skills were developed:

Working with OpenCV

Reading and processing images

Reading and processing videos

Working with video frames

Understanding FPS and video metadata

Implementing blur detection

Implementing brightness analysis

Handling mouse events for annotation

Extracting frames from videos

Generating automated reports

Designing modular Python applications

Building reusable computer vision utilities

Handling runtime user input

Structuring a multi-module computer vision project

Repository Workflow
The project follows a structured Git workflow:

text
feature branch
      |
      | Pull Request
      v
development
      |
      | Pull Request
      v
main
The main branch represents the stable version of the project, while
development is used for integration and feature branches are used for
individual development tasks.

Author
Akram Khan

Computer Science & Engineering
Artificial Intelligence & Machine Learning

License
This project is intended for educational, experimental, and development
purposes.

One important recommendation before you push
For a professional GitHub repository, don't commit actual .mp4, .jpg, extracted frames, or generated reports. Your .gitignore should keep those local.

Your GitHub repository should primarily contain:

text
CV-Image-Video-Processing-Toolkit/
│
├── src/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore