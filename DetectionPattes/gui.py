from main import *

def gui():

    # Initialisation du theme
    sg.theme('Dark Teal 9')

    # Layout
    layout = [
        [sg.Text('Sélection du flux d\'entrée')],
        [sg.Radio('LiveCam', "RADIO1", key='LiveCam', enable_events=True),
         sg.Radio('Fichier vidéo', "RADIO1", key='Fichier', enable_events=True),
         sg.Radio('Test', "RADIO1", key='Test', disabled=True),
         sg.Radio('Photos', "RADIO1", key='Photos', enable_events=True)],

        [sg.Text('Activer l\'enregistrement (case "Enregistrer") afin de traiter les données \net effectuer les calculs ultérieurement', key='Avertissement', visible=False)],

        [sg.Text(' ')],

        [sg.Text('Durée')],
        [sg.Radio('Arrêt manuel', "RADIO2", key='Arrêt manuel', disabled=False, enable_events=True),
         sg.Radio('Minuteur (en s)', "RADIO2", key='Minuteur', disabled=False, enable_events=True),
         sg.Input(key='MinuteurInput', visible=False, size=(10,5))],

        [sg.Text(' ')],

        [sg.Checkbox('Enregistrer', key='Enregistrer', disabled=False, enable_events=True),
         sg.Input(key='EnregistrerInput', visible=False)],
        [sg.Text('Enregistrement toutes les X images', key='TexteFps', visible=False)],
        [sg.Slider(range=(0, 30), default_value=5, orientation='h', size=(10, 20), key='Fps', visible=False)],

        [sg.Text(' ')],

        [sg.Button('Démarrer'), sg.Button('Quitter')]
    ]

    # Create the window
    window = sg.Window('Detecteur de pattes', layout, size=(500,470))

    # Event loop
    while True:
        event, values = window.read()

        if event == sg.WINDOW_CLOSED or event == 'Quitter':
            values['Quitter'] = True
            break

        elif event == 'LiveCam' or event == 'Fichier':
            window['Avertissement'].update(visible=True)
            window['Arrêt manuel'].update(disabled=False)
            window['Minuteur'].update(disabled=False)
            window['Enregistrer'].update(disabled=False)

        elif event == 'Photos':
            window['Avertissement'].update(visible=False)
            window['Arrêt manuel'].update(disabled=True, value=False)
            window['Minuteur'].update(disabled=True, value=False)
            window['Enregistrer'].update(disabled=True)

        elif event == 'Enregistrer':
            window['EnregistrerInput'].update(visible=values['Enregistrer'])
            window['Fps'].update(visible=values['Enregistrer'])
            window['TexteFps'].update(visible=values['Enregistrer'])

        elif event == 'Minuteur':
            window['MinuteurInput'].update(visible=values['Minuteur'])

        elif event == 'Arrêt manuel':
            window['MinuteurInput'].update(visible=False)

        elif event == 'Démarrer':
            values['Quitter'] = False

            if values['Fichier']:
                filename = sg.popup_get_file('Choisissez un fichier')
                values['FichierInput'] = filename

            if values['Photos']:
                foldername = sg.popup_get_folder('Sélectionnez le dossier contenant les images (format .png uniquement)')
                values['PhotosInput'] = foldername

                values['Enregistrer'] = True
                values['EnregistrerInput'] = sg.popup_get_text("Entrez le nom du dossier de sauvegarde (timestamp par défaut)")

            print(values)
            break

    window.close()

    return values




