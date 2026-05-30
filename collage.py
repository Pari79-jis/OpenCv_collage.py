import cv2
import numpy as np

# video file path
video_path = "aot_video.webm"
output_path = "collage.jpg"
num_frames = 6

# size for each frame
frame_width = 640
frame_height = 360

# open the video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("could not open video file")
    exit()

# get total number of frames in video
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)

print("video opened successfully")
print("total frames:", total_frames)
print("fps:", fps)

# calculate positions to extract frames evenly
# staying away from the very last frame to avoid read errors
positions = []
for i in range(num_frames):
    pos = int(i * (total_frames - 800) / (num_frames - 1))
    positions.append(pos)

print("extracting frames at:", positions)

# extract frames from video
frames = []
for pos in positions:
    cap.set(cv2.CAP_PROP_POS_FRAMES, pos)
    ret, frame = cap.read()
    if ret:
        frames.append((frame, pos))
    else:
        print("could not read frame at position", pos)

cap.release()
print("extracted", len(frames), "frames")

# resize all frames to same size and add label
resized_frames = []
for i in range(len(frames)):
    frame = frames[i][0]
    pos = frames[i][1]

    # resize the frame
    resized = cv2.resize(frame, (frame_width, frame_height))

    # add black bar at bottom for label
    h = resized.shape[0]
    w = resized.shape[1]
    cv2.rectangle(resized, (0, h - 40), (w, h), (0, 0, 0), -1)

    # write frame number on it
    label = "Frame " + str(i + 1) + "  pos: " + str(pos)
    cv2.putText(resized, label, (10, h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    resized_frames.append(resized)

# arrange frames into a grid (2 rows, 3 columns)
row1 = np.hstack((resized_frames[0], resized_frames[1], resized_frames[2]))
row2 = np.hstack((resized_frames[3], resized_frames[4], resized_frames[5]))
collage = np.vstack((row1, row2))

# save the collage
cv2.imwrite(output_path, collage)
print("collage saved as collage.jpg")

# display the collage
cv2.imshow("my collage", collage)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("done!")