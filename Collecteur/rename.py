from main import *

def rename():

    index = 0

    for i in range(800):

        old_filename = "./data/%d.png" % i

        if os.path.isfile(old_filename):

            new_filename = "./data/%d.png" % index

            print("Le nouveau nom de", old_filename, "est ", new_filename)

            os.rename(old_filename, new_filename)

            index = index + 1
