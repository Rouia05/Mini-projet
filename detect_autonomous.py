import cv2
from ultralytics import YOLO

# Charger le modèle YOLO
model = YOLO("yolov8n.pt")  # plus rapide (tu peux changer en yolov8m.pt)

# Fonction de décision
def prendre_decision(labels):
    labels = [l.lower() for l in labels]

    if "person" in labels:
        return "STOP"
    elif "car" in labels:
        return "RALENTIR"
    else:
        return "AVANCER"

# Ouvrir la caméra
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Erreur: caméra non accessible")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Détection
    results = model(frame)

    # Récupérer les labels correctement
    names = model.names
    labels = [names[int(c)] for c in results[0].boxes.cls]

    # Prendre décision
    decision = prendre_decision(labels)

    # Afficher les résultats sur l'image
    annotated_frame = results[0].plot()

    # Afficher la décision sur l'écran
    cv2.putText(annotated_frame, f"Decision: {decision}",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 0, 255), 2)

    print("Objets:", labels, "| Action:", decision)

    # Affichage
    cv2.imshow("Detection Autonome", annotated_frame)

    # Quitter avec ESC
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Libérer la caméra
cap.release()
cv2.destroyAllWindows()
