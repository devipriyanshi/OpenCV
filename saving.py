import cv2

image = cv2.imread("priy1 8.jpg")

if image is not None:
    success = cv2.imwrite("output_priy1 8.jpg",image)
    if success:
        print("Image saved successfully as 'output_priy1 8.jpg'")
    else:
        print("Failed to save an image")    