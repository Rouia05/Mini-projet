from ultralytics import YOLO
import cv2

# Charger modèle
model = YOLO("yolov8m.pt")

# Ouvrir webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    if not ret:
        break

    # Détection
    results = model(frame)

    # Affichage
    annotated_frame = results[0].plot()

    cv2.imshow("YOLO Detection", annotated_frame)

    # Quitter avec q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
 
labels_fr = {
    "person": "personne",
    "car": "voiture",
    "cell phone": "téléphone",
    "dog": "chien",
    "cat": "chat"
}
for r in results:
    for box in r.boxes:
        cls = int(box.cls[0])
        label = model.names[cls]
        label_fr = labels_fr.get(label, label)

        print(label_fr)
