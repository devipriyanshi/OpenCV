import cv2
image = cv2.imread("priy1 8.jpg")

if image is None:
    print("Error : Image not found")

else:
    print("Image loaded successfully")