import cv2 

#comment/uncomment korte: ctrl+/

# Reading images 

img = cv2.imread("resources/lena.png")
print(img.shape)  
cv2.imshow("Output", img)
cv2.waitKey(0) #display stir takbe


# Reading videos

cap = cv2.VideoCapture("resources/elon.mp4")

while True:
   success, img = cap.read()
   cv2.imshow("Output", img)

   if cv2.waitKey(1) & 0xFF == ord('e'): #exit korte e chapte hobe
      break



# Reading from webcam
cap = cv2.VideoCapture(0)

cap.set(3, 640)  # Width
cap.set(4, 480)  # Height


while True:
   success, img = cap.read()
   cv2.imshow("Output", img)

   if cv2.waitKey(1) & 0xFF == ord('e'): #exit korte e chapte hobe
      break

