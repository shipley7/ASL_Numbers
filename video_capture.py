import cv2  # import cv2
import os   # import os

cam = cv2.VideoCapture(0)   # Open camera
cv2.namedWindow("ASL Numbers Recognition")  # Create a window to display the captured frames

img_counter = 0  # Initialize a counter for the number of images captured
path = "Images"  # Directory to save captured images
os.makedirs(path, exist_ok = True)  # Create the directory if it doesn't exist

while True:
    ret, frame = cam.read()
    if not ret:
        print("Failed to grab frame")
        break
    cv2.imshow("ASL Numbers Recognition", frame)  # Display the captured frame

    k = cv2.waitKey(1)
    if k % 256 == 27:   # Exit loop by pressing ESC
        print("Escape hit, closing...")
        break
    elif k % 256 == 32:  # Capture image by pressing SPACE
        img_name = "opencv_frame_{}.png".format(img_counter)
        cv2.imwrite(os.path.join(path, img_name), frame)  # Save the captured frame as an image
        print("{} written!".format(img_name))
        img_counter += 1    # Increment the image counter

# Release the capture objects
cam.release()
cv2.destroyAllWindows()