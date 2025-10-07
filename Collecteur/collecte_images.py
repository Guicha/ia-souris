from main import *

def collecte_images():
    DATA_DIR = './data'
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    frame_counter = 0
    i = 0

    cap = cv2.VideoCapture('film J1.m4v')

    # Check if camera opened successfully
    if (cap.isOpened() == False):
        print("Error opening video stream or file")

    # Read until video is completed
    while (cap.isOpened()):
        # Capture frame-by-frame
        ret, frame = cap.read()
        if ret == True:

            if (frame_counter == 5):

                filename = "./data/%d.png" % i

                cv2.imwrite(filename, frame)

                frame_counter = 0

                i = i + 1

            else:

                frame_counter = frame_counter + 1

            # Display the resulting frame
            cv2.imshow('Frame', frame)

            # Press Q on keyboard to  exit
            if cv2.waitKey(25) & 0xFF == ord('q'):
                break

        # Break the loop
        else:
            break

    # When everything done, release the video capture object
    cap.release()

    # Closes all the frames
    cv2.destroyAllWindows()
