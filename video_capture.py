# Imports
import cv2 
import os   
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model

cam = cv2.VideoCapture(0)   # Open camera
cv2.namedWindow("ASL Numbers Recognition")  # Create a window to display the captured frames

img_counter = 0  # Initialize a counter for the number of images captured
path = "Images"  # Directory to save captured images
os.makedirs(path, exist_ok = True)  # Create the directory if it doesn't exist

saved_standard_model = load_model('standard_model.keras') # Loading my model
class_names = ['1', '10', '2', '3', '4', '5', '6', '7', '8', '9', 'Blank'] # Our class names for the model

# Loop until ESC is pressed or the camera fails to capture a frame
while True:
    ret, frame = cam.read() # Capture a frame from the camera
    if not ret:
        print("Failed to grab frame")
        break
    cv2.imshow("ASL Numbers Recognition", frame)  # Display the captured frame

    k = cv2.waitKey(1)  # Wait for a key press for 1 millisecond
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

# Loop through all captured images
for entry in os.scandir(path):
    if entry.is_file() and entry.name.endswith(".png"):  # Check if the entry is a file and has a .png extension
        image = cv2.imread(entry.path)  # Read the image
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB) # Thank you AI for explaining this to me
        image = cv2.resize(image, (180, 180)) # Resize to our image size
        img_array = tf.expand_dims(image, 0)  # Making the image valid

        # Getting the prediction and confidence
        predictions = saved_standard_model.predict(img_array)
        score = tf.nn.softmax(predictions[0])

        # Output
        print(
            "This image most likely belongs to {} with a {:.2f} percent confidence."
            .format(class_names[np.argmax(score)], 100 * np.max(score))
        )