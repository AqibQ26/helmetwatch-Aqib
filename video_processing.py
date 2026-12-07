import cv2

# Open the input video
cap = cv2.VideoCapture("sample.mp4")

if not cap.isOpened():
    print("Error: Could not open sample.mp4")
    exit()

# Get video properties
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

print("Video width:", width)
print("Video height:", height)
print("FPS:", fps)
print("Total frames:", total_frames)

# Create the output video
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(
    "output.mp4", fourcc, fps, (width, height)
)

frame_number = 0

# Read and process each frame
while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_number += 1
    timestamp = (frame_number - 1) / fps

    # Draw a rectangle in the middle
    x1, y1 = width // 4, height // 4
    x2, y2 = 3 * width // 4, 3 * height // 4

    cv2.rectangle(
        frame, (x1, y1), (x2, y2), (0, 255, 0), 3
    )

    # Add frame number and timestamp
    text = f"Frame: {frame_number} | Time: {timestamp:.2f}s"

    cv2.putText(
        frame, text, (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX, 0.7,
        (0, 255, 255), 2
    )

    # Save the processed frame
    out.write(frame)

    # Show the video
    cv2.imshow("HelmetWatch - Week 1", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()

print("Processing complete!")
print("Frames processed:", frame_number)
print("Saved output as output.mp4")