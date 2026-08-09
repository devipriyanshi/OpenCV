import cv2

image = cv2.imread("Phase3/priy1 8.jpg")

if image is None:
    print("Oops! Your image is not working")

else:
    print("Image loaded successfully!")
    pt1 = (50,250)
    pt2 = (250,200)

    color = (255,0,0)
    thickness = 3

    cv2.rectangle(image, pt1, pt2, color, thickness)

    cv2.imshow("Image focusing rectangle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()