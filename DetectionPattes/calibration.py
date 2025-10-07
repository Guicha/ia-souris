from main import *

# Fonction appelée lors du clic sur l'image
def on_mouse(event, x, y, flags, param):

    global click_count, points


    if event == cv2.EVENT_LBUTTONDOWN:
        if click_count == 0:
            points[0] = (x, y)
            click_count += 1
        elif click_count == 1:
            points[1] = (x, y)
            click_count += 1

    # Ajouter la fonctionnalité de suppression avec un clic droit
    elif event == cv2.EVENT_RBUTTONDOWN:

        if click_count > 0:
            # Réinitialiser le dernier point
            points[click_count - 1] = (0, 0)
            click_count -= 1




# Initialisation du compteur de clics et des points
click_count = 0
points = [(0, 0), (0, 0)]
def calibration(values):

    # Instructions
    sg.popup('Instructions de calibration!',
             'Clique gauche pour placer un point',
             'Clique droit pour retirer un point',
             'Q pour confirmer')

    if (values['Photos']):

        # On ouvre le dossier contenant les images et on stocke les chemins de chaque image
        chemin_dossier_photos = values['PhotosInput'] + "/*.png"
        liste_fichiers = glob.glob(chemin_dossier_photos)

        # Lecture de la première image du dossier
        img = cv2.imread(liste_fichiers[0])

        cv2.namedWindow('Calibration')
        cv2.setMouseCallback('Calibration', on_mouse)

        while True:

            # Dessiner le cercle au premier point cliqué
            if click_count > 0:
                cv2.circle(img, points[0], 5, (0, 255, 0), -1)

            # Dessiner la ligne entre les deux points
            if click_count == 2:
                cv2.line(img, points[0], points[1], (0, 0, 255), 2)

                # Calculer la distance entre les deux points
                distance = np.sqrt(abs(points[1][0] - points[0][0]) ** 2 + abs(points[1][1] - points[0][1]) ** 2)

                # Afficher la distance
                cv2.putText(img, f"1 cm = {distance:.2f} pixels", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)


            # On affiche l'image à l'écran
            cv2.imshow("Calibration", img)


            if cv2.waitKey(1) & 0xFF == ord('q'):
                break


        cv2.destroyAllWindows()

        return distance

    else:


        # On ouvre le flux vidéo requis
        if (values['LiveCam']):

            flux = 0

        elif (values['Test']):

            flux = "video_souris.mp4"

        elif (values['Fichier']):

            flux = values['FichierInput']

        cap = cv2.VideoCapture(flux)

        cv2.namedWindow('Calibration')
        cv2.setMouseCallback('Calibration', on_mouse)

        while True:

            # On lit le flux de la caméra
            success, img_brute = cap.read()

            # On retourne l'image pour la remettre droite
            img = cv2.flip(img_brute, 1)

            # Dessiner le cercle au premier point cliqué
            if click_count > 0:
                cv2.circle(img, points[0], 5, (0, 255, 0), -1)

            # Dessiner la ligne entre les deux points
            if click_count == 2:
                cv2.line(img, points[0], points[1], (0, 0, 255), 2)

                # Calculer la distance entre les deux points
                distance = np.sqrt( abs(points[1][0] - points[0][0]) ** 2 + abs(points[1][1] - points[0][1]) ** 2)

                # Afficher la distance
                cv2.putText(img, f"1 cm = {distance:.2f} pixels", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break


            # On affiche l'image à l'écran
            cv2.imshow("Calibration", img)

        cv2.destroyAllWindows()

        return distance

