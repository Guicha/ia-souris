from main import *

# Initialisation de la police d'écriture
font = cv2.FONT_HERSHEY_SIMPLEX

def calculate_finger_distance(pt1, pt2):
    distance = np.sqrt(abs((pt2[0] - pt1[0]))**2 + abs((pt2[1]-pt1[1]))**2)
    return distance
def camera(values, distance_calibrage):

    # On ouvre le flux vidéo requis
    if (values['LiveCam']):

        flux = 0

    elif (values['Test']):

        flux = "video_souris.mp4"

    elif (values['Fichier']):

        flux = values['FichierInput']

    cap = cv2.VideoCapture(flux)

    # Création et paramétrage du modele de détection de la main
    mpHands = mp.solutions.hands
    hands = mpHands.Hands(static_image_mode=False,
                          max_num_hands=2,
                          min_detection_confidence=0.3,
                          min_tracking_confidence=0.3)
    mpDraw = mp.solutions.drawing_utils

    # Démarrage du minuteur
    if (values['Minuteur']):
        temps_debut = time.time()

    # Initialisation de l'index d'enregistrement et du compteur d'images
    # Initialisation du fichier .CSV contenant la sauvegarde
    if (values['Enregistrer']):

        index_image = 0
        compteur_images = 0

        csv_filename = values['CheminDossier'] + "data.csv"
        file = open(csv_filename, 'w', newline='')
        writer = csv.writer(file)
        field = ["Numéro image", "Distance 2 à 18", "Distance 3 à 19", "Distance 6 à 14", "Distance 7 à 15", "Calcul", "Résultat"]

        writer.writerow(field)


    while True:

        # On lit le flux de la caméra
        success, img_brute = cap.read()

        # On retourne l'image pour la remettre droite
        img = cv2.flip(img_brute, 1)

        # On convertit l'image de BGR a RGB pour mieux la traiter par la suite
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        #On affiche le rectange d'informations
        cv2.rectangle(img, (0, 0), (285, 100), (255, 255, 255), -1)  # Rectangle pour afficher les valeurs
        cv2.putText(img, f"Temps : ", (0,10),cv2.FONT_HERSHEY_PLAIN, 1, (34, 34, 178), 1)
        cv2.putText(img, f"Distance entre 2 et 18 : ", (0,30),cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)
        cv2.putText(img, f"Distance entre 3 et 19 : ", (0,50),cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)
        cv2.putText(img, f"Distance entre 6 et 14 : ", (0,70),cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)
        cv2.putText(img, f"Distance entre 7 et 15 : ", (0,90),cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)

        # On cherche les mains dans l'image
        results = hands.process(imgRGB)

        # Si on trouve des mains, on trace les points et les liaisons de celle-ci
        if results.multi_hand_landmarks:
            for handLms in results.multi_hand_landmarks:
                for id, lm in enumerate(handLms.landmark):
                    # print(id,lm)
                    h, w, c = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    # if id ==0:
                    cv2.circle(img, (cx, cy), 3, (0, 255, 0), cv2.FILLED)



                mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

                # Extraire les coordonnées du point THUMB_MCP (pouce pt numero 2) et THUMP_IP (poucez pt nb 3)
                thumb_mcp = (int(handLms.landmark[mpHands.HandLandmark.THUMB_MCP].x * img.shape[1]),
                             int(handLms.landmark[mpHands.HandLandmark.THUMB_MCP].y * img.shape[0]))
                thumb_ip = (int(handLms.landmark[mpHands.HandLandmark.THUMB_IP].x * img.shape[1]),
                            int(handLms.landmark[mpHands.HandLandmark.THUMB_IP].y * img.shape[0]))

                # Extraire les coordonnées du point INDEX_FINGER_PIP (pt nb 6) et INDEX_FINGER_DIP (pt nb 7)
                index_finger_pip = (int(handLms.landmark[mpHands.HandLandmark.INDEX_FINGER_PIP].x * img.shape[1]),
                                    int(handLms.landmark[mpHands.HandLandmark.INDEX_FINGER_PIP].y * img.shape[0]))
                index_finger_dip = (int(handLms.landmark[mpHands.HandLandmark.INDEX_FINGER_DIP].x * img.shape[1]),
                                    int(handLms.landmark[mpHands.HandLandmark.INDEX_FINGER_DIP].y * img.shape[0]))

                # Extraire les coordonnées du point RING_FINGER_PIP (pt nb 14) et RING_FINGER_DIP (pt nb 15)
                ring_finger_pip = (int(handLms.landmark[mpHands.HandLandmark.RING_FINGER_PIP].x * img.shape[1]),
                                   int(handLms.landmark[mpHands.HandLandmark.RING_FINGER_PIP].y * img.shape[0]))
                ring_finger_dip = (int(handLms.landmark[mpHands.HandLandmark.RING_FINGER_DIP].x * img.shape[1]),
                                   int(handLms.landmark[mpHands.HandLandmark.RING_FINGER_DIP].y * img.shape[0]))

                # Extraire les coordonnées du point PINKY_PIP (pt nb 18) et PINKY_DIP (pt nb 19)
                pinky_pip = (int(handLms.landmark[mpHands.HandLandmark.PINKY_PIP].x * img.shape[1]),
                             int(handLms.landmark[mpHands.HandLandmark.PINKY_PIP].y * img.shape[0]))
                pinky_dip = (int(handLms.landmark[mpHands.HandLandmark.PINKY_DIP].x * img.shape[1]),
                             int(handLms.landmark[mpHands.HandLandmark.PINKY_DIP].y * img.shape[0]))

                # Calcul distance
                # entre 2 et 18
                distance_thumb_mcp_to_pinky_pip = calculate_finger_distance(thumb_mcp, pinky_pip) / distance_calibrage
                affichage = str(round(distance_thumb_mcp_to_pinky_pip, 3))
                cv2.putText(img, f"{affichage}", (220, 30),
                            cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)

                distance_thumb_ip_to_pinky_dip = calculate_finger_distance(thumb_ip, pinky_dip) / distance_calibrage
                affichage = str(round(distance_thumb_ip_to_pinky_dip, 3))
                cv2.putText(img, f"{affichage}", (220, 50),
                            cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)

                distance_index_finger_pip_to_ring_finger_pip = calculate_finger_distance(index_finger_pip,
                                                                                         ring_finger_pip) / distance_calibrage
                affichage = str(round(distance_index_finger_pip_to_ring_finger_pip, 3))
                cv2.putText(img, f"{affichage}", (220, 70),
                            cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)

                distance_index_finger_dip_to_ring_finger_dip = calculate_finger_distance(index_finger_dip,
                                                                                         ring_finger_dip) / distance_calibrage
                affichage = str(round(distance_index_finger_dip_to_ring_finger_dip, 3))
                cv2.putText(img, f"{affichage}", (220, 90),
                            cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)


        if (values['Enregistrer']):
            if (compteur_images == values['Fps']):

                filename = values['CheminDossier'] + "%d.png" % index_image

                cv2.imwrite(filename, img)

                if (results.multi_hand_landmarks):
                    writer.writerow([index_image,
                                     round(distance_thumb_mcp_to_pinky_pip, 3),
                                     round(distance_thumb_ip_to_pinky_dip, 3),
                                     round(distance_index_finger_pip_to_ring_finger_pip, 3),
                                     round(distance_index_finger_dip_to_ring_finger_dip, 3), 0, 0])
                else:
                    writer.writerow([index_image,
                                     "NaN",
                                     "NaN",
                                     "NaN",
                                     "NaN",
                                     "NaN",
                                     "NaN"])

                compteur_images = 0
                index_image = index_image + 1
            else:

                compteur_images = compteur_images + 1


        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        elif (values['Minuteur']):
            temps_actuel = time.time()

            cv2.putText(img, str(round(temps_actuel-temps_debut)), (70, 10), cv2.FONT_HERSHEY_PLAIN, 1, (34, 34, 178), 1, cv2.LINE_AA)

            if (temps_actuel - temps_debut >= float(values['MinuteurInput'])):
                break

        # On affiche l'image à l'écran
        cv2.imshow("Detection des pattes", img)

