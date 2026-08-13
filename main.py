from src.image_viewer import view_image
from src.video_player import play_video
from src.annotation import annotate_image
from src.frame_extractor import extract_frames
from src.blur_detection import detect_blur
from src.brightness_detection import detect_brightness
from src.fps_counter import count_fps
from src.quality_report import generate_quality_report


def main():

    while True:

        print("\n" + "=" * 60)
        print("          IMAGE & VIDEO PROCESSING TOOLKIT")
        print("=" * 60)

        print("\n1. Image Viewer")
        print("2. Video Player")
        print("3. Image Annotation")
        print("4. Frame Extractor")
        print("5. Blur Detection")
        print("6. Brightness Detection")
        print("7. FPS Counter")
        print("8. Image Quality Report")
        print("9. Exit")

        choice = input("\nEnter Choice: ").strip()

        try:

            if choice == "1":
                view_image()

            elif choice == "2":
                play_video()

            elif choice == "3":
                annotate_image()

            elif choice == "4":
                extract_frames()

            elif choice == "5":
                detect_blur()

            elif choice == "6":
                detect_brightness()

            elif choice == "7":
                count_fps()

            elif choice == "8":
                generate_quality_report()

            elif choice == "9":
                print("\nThank You!")
                print(
                    "Exiting Image & Video Processing Toolkit..."
                )
                break

            else:
                print(
                    "\n❌ Invalid choice."
                    " Please select a number from 1 to 9."
                )

        except KeyboardInterrupt:
            print("\n\n⚠️ Operation cancelled by user.")

        except Exception as error:
            print(f"\n❌ Error: {error}")


if __name__ == "__main__":
    main()