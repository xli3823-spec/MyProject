import cv2
import numpy as np
from numpy.matlib import empty
def empty(v):
    pass

img = cv2.imread('ghug1.png')
img = cv2.resize(img, (0, 0),fx=0.2,fy=0.2)


cv2.namedWindow('image')
cv2.resizeWindow('image',640,320)

cv2.createTrackbar('hue min','image',0,179,empty)
cv2.createTrackbar('hue max','image',179,179,empty)
cv2.createTrackbar('sat min','image',0,255,empty)
cv2.createTrackbar('sat max','image',255,255,empty)
cv2.createTrackbar('val min','image',0,255,empty)
cv2.createTrackbar('val max','image',255,255,empty)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

while True:
    h_min = cv2.getTrackbarPos('hue min','image')
    h_max = cv2.getTrackbarPos('hue max', 'image')
    s_min = cv2.getTrackbarPos('sat min', 'image')
    s_max = cv2.getTrackbarPos('sat max', 'image')
    v_min = cv2.getTrackbarPos('val min', 'image')
    v_max = cv2.getTrackbarPos('val max', 'image')
    print(h_min, h_max, s_min, s_max, v_min, v_max)

    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    cv2.inRange(hsv, lower, upper)
    mask = cv2.inRange(hsv, lower, upper)

    result = cv2.bitwise_and(img, img, mask=mask)


    cv2.imshow('img',img)
    cv2.imshow('hsv',hsv)
    cv2.imshow('mask',mask)
    cv2.imshow('result',result)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break