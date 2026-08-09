import cv2

image = cv2.imread("priy1 8.jpg")

if image is not None:
    cv2.imshow("Image showing",image) #open the window
    cv2.waitKey(0) #wait for a key
    cv2.destroyAllWindows() #close the windows

else:
    print("Could not load the image")
