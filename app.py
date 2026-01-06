import cv2

# # Load Haarcascade classifier
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def detect_faces_from_image(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor = 1.1, minNeighbors = 5, minSize = (30,30))

    for (x,y,w,h) in faces:
        cv2.rectangle(image, (x,y), (x+w, y+h), (0,255,0),2)
    
    cv2.imshow("Face Detection", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def detect_faces_from_webcam():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor = 1.1, minNeighbors = 5, minSize = (30,30))

        for (x,y,w,h) in faces:
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0),2)
            cv2.imshow("Real Time Face Detecton", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    
    cap.release()
    cv2.destroyAllWindows()

# Run the face detection app
print("Choose an option\n1. Detect faces from images\n2. Detect faces from webcam")
choice = input("Enter 1 & 2: ")

if choice == "1":
    image_path = input("Enter image path: ")
    detect_faces_from_image(image_path)
elif choice == "2":
    detect_faces_from_webcam()
else:
    print("Invalid choice. Existing.")
    



# # Load image
# # This is used to read image
# image = cv2.imread("C:\\Users\\admin\\Documents\\python tutorial\\Face Detection Project\\face.jpg")

# # this is used to convert the image from one color to another
# gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# # Detect faces
# faces = face_cascade.detectMultiScale(gray, scaleFactor = 1.1, minNeighbors = 5, minSize = (30,30))

# # Draw rectangle around detected faces
# for (x,y,w,h) in faces:
#     cv2.rectangle(image, (x,y), (x+w, y+h), (0,255,0), 2)

# # show the image
# cv2.imshow("Face Detecton", image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# # initialize webcam
# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

#     # Detect faces
#     faces = face_cascade.detectMultiScale(gray, scaleFactor = 1.1, minNeighbors = 5, minSize = (30,30))

#     # Draw rectangles
#     for (x,y,w,h) in faces:
#         cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)

#     # Desplay the result
#     cv2.imshow("Real-Time Face Detection", frame)

#     # press 'q' ti quit
#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# # Release resources
# cap.release()
# cv2.destroyAllWindows()
