## Mini-projet YOLO - Détection en temps réel
Ce projet réalise une détection d'objets en temps réel en utilisant YOLOv8 l'un des algorithmes de détection les plus performants. Grâce à une simple webcam, le système analyse chaque frame du flux vidéo et identifie automatiquement les objets présents, comme les personnes et les chats.

 ## Objectif principal
Identifier et classifier automatiquement des objets en temps réel à partir d'un flux vidéo d'une webcam.

## Fonctionnement
- La caméra s'ouvre automatiquement
- Si une personne est détectée affiche `personne`
- Si un chat est détecté  affiche `chat`
- Détection en temps réel, frame par frame

## Technologies utilisées
- Python 3
- YOLOv8 (Ultralytics)
- OpenCV

## Comment lancer le projet
 bash
cd yolo_project
python detect_cam.py
