#pip install opencv-python
import cv2
import os

def separate_video_into_frames(video_path, output_folder):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(fps * 2)  
    frame_count = 0
    saved_frame_count = 0

    os.makedirs(output_folder, exist_ok=True)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % frame_interval == 0:
            filename = os.path.join(output_folder, f"frame_{saved_frame_count}.jpg")
            cv2.imwrite(filename, frame)
            print(f"Saved {filename}")
            saved_frame_count += 1

        frame_count += 1

    cap.release()
    print(f"Total frames saved: {saved_frame_count}")

se

video_path = "C:/Users/User/Desktop/Ollama/womanrotation.mp4"
separate_video_into_frames(video_path, "frames")
