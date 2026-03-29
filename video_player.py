import cv2
import sys
import time


def play_video(video_path: str):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Error: Could not open video file '{video_path}'")
        sys.exit(1)

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30  # fallback FPS

    frame_delay = 1.0 / fps  # seconds per frame

    window_title = "Video Player"
    cv2.namedWindow(window_title, cv2.WINDOW_NORMAL)

    print(f"Playing: {video_path}")
    print("Press 'Q' to quit.")

    while True:
        start_time = time.time()

        ret, frame = cap.read()
        if not ret:
            break  # End of video

        cv2.imshow(window_title, frame)

        # Calculate how long to wait to maintain correct FPS
        elapsed = time.time() - start_time
        wait_ms = max(1, int((frame_delay - elapsed) * 1000))

        # Press 'q' to quit early
        if cv2.waitKey(wait_ms) & 0xFF == ord('q'):
            print("Playback stopped by user.")
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Playback finished.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python video_player.py <path_to_video.mp4>")
        sys.exit(1)

    play_video(sys.argv[1])
