import cv2

webcam = cv2.VideoCapture(0)
frames = []
gap = 6
area = 1000
while True:
    ret, frame = webcam.read()
    if not ret:
        break
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    frames.append(gray_frame)
    if len(frames) > gap:
        frames.pop(0)
    diff = cv2.absdiff(frames[0], frames[-1])
    b, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
    contours, a = cv2.findContours(thresh, cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        if cv2.contourArea(cnt) < area:
            continue    
        x,y,w,h = cv2.boundingRect(cnt)
        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,255), 2)
        
    motion = any(cv2.contourArea(cnt) >area for cnt in contours)
    if motion:
        cv2.putText(frame, "motion detected", (10,60), cv2.FONT_HERSHEY_COMPLEX, 1, (0,255,0))
        
    cv2.imshow('window', frame)
    if  cv2.waitKey(33) & 0XFF==ord('q'):
        break
    
webcam.release()
cv2.destroyAllWindows() 
