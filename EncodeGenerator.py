import cv2
import pickle
import os

import face_recognition

folderPath="images"
PathList=os.listdir(folderPath)
print(PathList)
imgList=[]
studentsId=[]
for path in PathList:
    imgList.append(cv2.imread(os.path.join(folderPath,path)))
    studentsId.append(os.path.splitext(path)[0])
print(studentsId)


def findEncondings(imagesList):
    encodeList=[]
    for img in imagesList:
        img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        encode=face_recognition.face_encodings(img)[0]
        encodeList.append(encode)
    return encodeList
print("Complete Started...")
encodeListKnown=findEncondings(imgList)
encodeListKnownWithIds=[encodeListKnown,studentsId]
print(encodeListKnown)
print("Complete Encoding")
file=open("EncoderFile.p","wb")
pickle.dump(encodeListKnownWithIds,file)
file.close()
print("file saved")