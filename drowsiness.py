import cv2
import pygame

# Initialize alarm
pygame.mixer.init()
pygame.mixer.music.load("alarm.wav")

# Load cascades from OpenCV
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

# Start camera
cap = cv2.VideoCapture(0)

print("Press Q to Quit")

while True:

    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    eyes_detected = False

    for (x, y, w, h) in faces:

        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)

        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.1,
            minNeighbors=6,
            minSize=(25,25)
        )

        if len(eyes) > 0:
            eyes_detected = True

        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color,(ex,ey),(ex+ew,ey+eh),(0,255,0),2)

    # ALERT LOGIC
    if eyes_detected:
        pygame.mixer.music.stop()
        cv2.putText(frame, "Eyes Open", (50,50),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

    else:
        cv2.putText(frame, "DROWSINESS ALERT!", (50,50),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play()

    cv2.imshow("Driver Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()