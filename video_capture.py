import cv2  # import OpenCV library

cam = cv2.VideoCapture(0)   # Open camera

# Get the default frame width and height
frame_width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Define the codec and create VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, 20.0, (frame_width, frame_height))

while True:
    ret, frame = cam.read()
    out.write(frame)    # Write the frame to the output file
    cv2.imshow('Camera', frame) # Display the caputred frame
    if cv2.waitKey(1) == ord('q'):  # Exit loop by pressing 'q'
        break

# Release the capture and writer objects
cam.release()
out.release()
cv2.destroyAllWindows()