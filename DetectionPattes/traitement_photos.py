from main import *

def traitement_photos(values, distance_calibrage):

    # On ouvre le dossier contenant les images et on stocke les chemins de chaque image
    chemin_dossier_photos = values['PhotosInput'] + "/*.png"
    liste_fichiers = glob.glob(chemin_dossier_photos)

    print(liste_fichiers)

    layout = [[sg.Text('Traitement:'), sg.ProgressBar(1000, orientation='h', size=(20, 20), key='progressbar')],
              [sg.Button('Démarrer', disabled=False)]]

    window = sg.Window('Traitement des images', layout)

    progress_bar = window['progressbar']

    while True:
        event, progress_values = window.read(timeout=10)

        if event == 'Démarrer':

            window['Démarrer'].update(disabled=True)

            for i in range(0, len(liste_fichiers)):
                img = cv2.imread(liste_fichiers[i])

                # Traitement des images

                # Enregistrement des images
                filename = values['CheminDossier'] + "/%d.png" % i
                cv2.imwrite(filename, img)

                progress_bar.UpdateBar(round(i * 1000 / len(liste_fichiers)))

            sg.popup("Traitement des images terminé !")

            break

        elif event == sg.WIN_CLOSED:
            break

    window.close()





