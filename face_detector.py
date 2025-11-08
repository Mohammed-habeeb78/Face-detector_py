import cv2 

a=cv2.CascadeClassifier('haarcascade_frontalface_default.xml') 
b=cv2.VideoCapture(0) 
b.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
b.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

while True: 
    c_rec,d_image = b.read() 
    e=cv2.cvtColor(d_image,cv2.COLOR_BGR2GRAY) 
    f = a.detectMultiScale(e,1.3,6)
    for(x1,y1,w1,h1) in f:
         cv2.rectangle(d_image,(x1,y1),(x1+w1,y1+h1),(200,190,120),5) 
         cv2.imshow('img',d_image)
         h = cv2.waitKey(30) & 0xff == ord('q')
         if h==30: 
            break 
b.release() 
cv2.destroyAllWindows()
