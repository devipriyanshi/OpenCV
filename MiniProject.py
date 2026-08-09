import cv2
image_path = input("Enter Image path:")

image = cv2.imread(image_path)

if image is None:
    print("Image not found")

else:
    print("Image loaded successfully")

    while True:
        print("\nChoose an option")
        print("1.Display Image")
        print("2.Save Image")
        print("3.Convert to Grayscale")
        print("4.Exit")

        choice = input("Enter your choice:") 
    if choice == "1":
        cv2.imshow("Image", img)
        cv2.waitKey(0)
        cv2.distroyAllWindows()
    elif choice == "2":
        output_name = input("Enter output image name (with extension):") 
        cv2.imwrite(output_name, image) 
print(f"Image saved successfully a (output_name)")



