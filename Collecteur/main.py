# BIBLIOTHEQUES
import os
import cv2
import glob
import tensorflow as tf

# HEADER
from rename import *
from collecte_images import *
from ia import *


if __name__ == "__main__":

    collecte_images()

    rename()

    #tensor_ia()

    print("N'oublie pas d'activer les programmes a utiliser!")

