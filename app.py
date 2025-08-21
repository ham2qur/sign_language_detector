from flask import Flask, render_template, Response, jsonify
import cv2
import mediapipe as mp
import numpy as np
import json
import threading
import time

app = Flask(__name__)

class SignLanguageDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.current_gesture = "No gesture detected"
        self.gesture_history = []
        
        # Basic gesture mappings based on landmark positions
        self.gesture_mappings = {
            'thumbs_up': 'Good',
            'peace': 'Peace',
            'open_hand': 'Hello',
            'fist': 'Stop',
            'pointing': 'You',
            'ok_sign': 'OK'
        }
    
    def detect_gesture(self, landmarks):
        """
        Detect gesture based on hand landmarks
        This is a simplified version - in a real application, you'd use ML models
        """
        if not landmarks:
            return "no_gesture"
        
        # Get landmark positions
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        index_tip = landmarks[8]
        index_pip = landmarks[6]
        middle_tip = landmarks[12]
        middle_pip = landmarks[10]
        ring_tip = landmarks[16]
        ring_pip = landmarks[14]
        pinky_tip = landmarks[20]
        pinky_pip = landmarks[18]
        
        # Simple gesture detection logic
        fingers_up = []
        
        # Thumb
        if thumb_tip.x > thumb_ip.x:  # Assuming right hand
            fingers_up.append(1)
        else:
            fingers_up.append(0)
        
        # Other fingers
        for tip, pip in [(index_tip, index_pip), (middle_tip, middle_pip), 
                        (ring_tip, ring_pip), (pinky_tip, pinky_pip)]:
            if tip.y < pip.y:
                fingers_up.append(1)
            else:
                fingers_up.append(0)
        
        # Gesture recognition based on finger positions
        if sum(fingers_up) == 0:
            return 'fist'
        elif sum(fingers_up) == 5:
            return 'open_hand'
        elif fingers_up == [1, 0, 0, 0, 0]:
            return 'thumbs_up'
        elif fingers_up == [0, 1, 1, 0, 0]:
            return 'peace'
        elif fingers_up == [0, 1, 0, 0, 0]:
            return 'pointing'
        elif fingers_up == [1, 1, 0, 0, 1]:
            return 'ok_sign'
        else:
            return 'unknown'

detector = SignLanguageDetector()

def generate_frames():
    camera = cv2.VideoCapture(0)
    
    while True:
        success, frame = camera.read()
        if not success:
            break
        
        # Flip frame horizontally for mirror effect
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process frame for hand detection
        results = detector.hands.process(rgb_frame)
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw hand landmarks
                detector.mp_drawing.draw_landmarks(
                    frame, hand_landmarks, detector.mp_hands.HAND_CONNECTIONS
                )
                
                # Detect gesture
                gesture_key = detector.detect_gesture(hand_landmarks.landmark)
                gesture_text = detector.gesture_mappings.get(gesture_key, gesture_key)
                detector.current_gesture = gesture_text
                
                # Add to history if it's a new gesture
                if len(detector.gesture_history) == 0 or detector.gesture_history[-1] != gesture_text:
                    detector.gesture_history.append(gesture_text)
                    if len(detector.gesture_history) > 10:  # Keep only last 10 gestures
                        detector.gesture_history.pop(0)
        else:
            detector.current_gesture = "No gesture detected"
        
        # Add text overlay
        cv2.putText(frame, f"Gesture: {detector.current_gesture}", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Encode frame
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
    
    camera.release()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/get_gesture')
def get_gesture():
    return jsonify({
        'current_gesture': detector.current_gesture,
        'gesture_history': detector.gesture_history
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)