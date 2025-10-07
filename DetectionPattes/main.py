# BILBIOTHEQUES
import os
import glob
import cv2
from datetime import datetime
import math
import time
import csv
import numpy as np
import mediapipe as mp
import PySimpleGUI as sg
from cvzone import HandTrackingModule
from cvzone.HandTrackingModule import HandDetector


# HEADER
from camera import *
from gui import *
from calibration import *
from credits import *
from traitement_photos import *


if __name__ == '__main__':

    # On affiche les crédits
    credits()

    # On affiche le menu
    values = gui()

    if (values['Quitter'] != True):

        # Création du dossier de sauvegarde si l'option est activée
        if (values['Enregistrer']):

            now = datetime.now()

            date_actuelle = now.strftime("%d-%m-%Y_%H-%M-%S")

            DATA_DIR = './saves/'
            if not os.path.exists(DATA_DIR):
                os.makedirs(DATA_DIR)

            if (len(values['EnregistrerInput']) == 0):

                nom_dossier = DATA_DIR + date_actuelle + '/'
            else:

                nom_dossier = DATA_DIR + str(values['EnregistrerInput']) + '/'

            if (os.path.exists(nom_dossier)):
                nom_dossier = nom_dossier + "-" + date_actuelle + '/'

            values['CheminDossier'] = nom_dossier

            os.makedirs(nom_dossier)

        # Lancement de la calibration
        distance_calibrage = calibration(values)

        if (values['Photos']):

            # Lancement du traitement des images
            traitement_photos(values, distance_calibrage)

        else:

            # Lancement de la caméra avec les paramètres
            camera(values, distance_calibrage)








