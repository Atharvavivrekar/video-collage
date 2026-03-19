import cv2
import os
from PIL import Image
path = "/Users/atharvavivrekar/Desktop/]]]/Pro python game developer course/Open CV"
os.chdir("/Users/atharvavivrekar/Desktop/]]]/Pro python game developer course/Open CV")
#'/Users/atharvavivrekar/Desktop/]]]'
mh = 0
mw = 0
total = len(os.listdir("."))
for i in os.listdir("."):
    image = Image.open(os.path.join(path,i))
    w,h = image.size
    mw += w
    mh += h
mw = mw//total
mh = mh//total

for i in os.listdir("."):
    if i.endswith(".png") or i.endswith(".jpeg"):
        image = Image.open(os.path.join(path,i))
        w,h = image.size
        image_resized = image.resize((mw,mh),Image.ANTIALIAS)
        image_resized.save(i,"JPEG",quality = 95)

def video_generator():
    video_name = "myvideo.mp3"
    images = []
    for i in os.listdir("."):
        if i.endswith(".png") or i.endswith(".jpeg"):
            images.append(i)
    frame = cv2.imread(os.path.join(".",images[0]))