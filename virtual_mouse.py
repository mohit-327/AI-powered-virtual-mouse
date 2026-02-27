import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time

pyautogui.FAILSAFE = False

cap = cv2.VideoCapture(0)
cap.set(3,640)
cap.set(4,480)

screen_w, screen_h = pyautogui.size()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1,
                       min_detection_confidence=0.8)

draw = mp.solutions.drawing_utils

frame_reduction = 80
smoothening = 8

prev_x, prev_y = 0,0

click_delay = 0

prev_time = 0

while True:

    success, img = cap.read()
    img = cv2.flip(img,1)

    h,w,c = img.shape

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    cv2.rectangle(img,
                  (frame_reduction,frame_reduction),
                  (w-frame_reduction,h-frame_reduction),
                  (255,0,255),2)

    if result.multi_hand_landmarks:

        hand = result.multi_hand_landmarks[0]
        lm = hand.landmark

        ix,iy = int(lm[8].x*w), int(lm[8].y*h)
        tx,ty = int(lm[4].x*w), int(lm[4].y*h)
        mx,my = int(lm[12].x*w), int(lm[12].y*h)

        screen_x = np.interp(ix,
                             (frame_reduction,w-frame_reduction),
                             (0,screen_w))

        screen_y = np.interp(iy,
                             (frame_reduction,h-frame_reduction),
                             (0,screen_h))

        curr_x = prev_x + (screen_x-prev_x)/smoothening
        curr_y = prev_y + (screen_y-prev_y)/smoothening

        pyautogui.moveTo(curr_x,curr_y)

        prev_x,prev_y = curr_x,curr_y

        current_time = time.time()

        click_dist = math.hypot(ix-tx, iy-ty)
        right_click_dist = math.hypot(tx-mx, ty-my)
        scroll_dist = math.hypot(ix-mx, iy-my)

        if click_dist < 30 and current_time-click_delay > 1:

            pyautogui.click()
            click_delay = current_time

            cv2.putText(img,"LEFT CLICK",(50,50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,(0,255,0),3)

        elif right_click_dist < 30 and current_time-click_delay > 1:

            pyautogui.rightClick()
            click_delay = current_time

            cv2.putText(img,"RIGHT CLICK",(50,50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,(0,255,0),3)

        elif scroll_dist > 60:

            if iy < my:

                pyautogui.scroll(30)

                cv2.putText(img,"SCROLL UP",(50,50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,(255,0,0),3)

            else:

                pyautogui.scroll(-30)

                cv2.putText(img,"SCROLL DOWN",(50,50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,(255,0,0),3)

        draw.draw_landmarks(img,hand,
                            mp_hands.HAND_CONNECTIONS)

    curr_time = time.time()

    fps = 1/(curr_time-prev_time)

    prev_time = curr_time

    cv2.putText(img,f"FPS: {int(fps)}",
                (500,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,(255,0,255),3)

    cv2.imshow("Festival Virtual Mouse",img)

    if cv2.waitKey(1)==27:
        break

cap.release()
cv2.destroyAllWindows()