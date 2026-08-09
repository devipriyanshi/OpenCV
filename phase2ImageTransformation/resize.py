import cv2

image = cv2.imread("Phase2/priy1 8.jpg")

#width ,hight

if image is None:
    print("Image not Found")
else:
    print("Image loaded")

    resized = cv2.resize(image,(300 , 300))  

    cv2.imshow("Original Image" , image)
    cv2.imshow("Resized Image" , resized)  

    cv2.imwrite("resized_output.jpg" , resized)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
