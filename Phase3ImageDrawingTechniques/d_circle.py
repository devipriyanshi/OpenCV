import cv2

image = cv2.imread("Phase3/priy1 8.jpg")

if image is None:
    print("Oops! Your image is not working")

else:
    print("Image loaded successfully!")
    
    cv2.circle(image, (150,150), 100, (255,0,0), -1)

    cv2.imshow("Drawing circle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()