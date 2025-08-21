# Sign Language Detector 🤟

A real-time sign language gesture recognition web application built with Python, Flask, OpenCV, and MediaPipe.

## Features

- 🎥 Real-time camera access and video processing
- 🤲 Hand gesture detection using MediaPipe
- 🔤 Gesture-to-text conversion
- 🌐 Modern web interface with live video feed
- 📝 Gesture history tracking
- 📱 Responsive design for desktop and mobile

## Supported Gestures

- **Thumbs Up** 👍 → "Good"
- **Peace Sign** ✌️ → "Peace"  
- **Open Hand** ✋ → "Hello"
- **Fist** ✊ → "Stop"
- **Pointing** 👉 → "You"
- **OK Sign** 👌 → "OK"

## Installation

1. **Clone or download this project**
   ```bash
   cd sign_language_detector
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your web browser**
   Navigate to `http://localhost:5000`

## Usage

1. **Grant camera permissions** when prompted by your browser
2. **Position your hand** in front of the camera
3. **Make gestures** - the app will detect and display the recognized text
4. **View history** of recent gestures in the sidebar

## Technical Details

### Architecture
- **Backend**: Flask web server with OpenCV and MediaPipe
- **Frontend**: HTML/CSS/JavaScript with real-time updates
- **Computer Vision**: MediaPipe Hands solution for landmark detection
- **Gesture Recognition**: Rule-based finger position analysis

### How it Works
1. Camera captures video frames
2. MediaPipe processes frames to detect hand landmarks
3. Custom algorithm analyzes finger positions
4. Gestures are mapped to text meanings
5. Results are displayed in real-time on the web interface

## Browser Compatibility

- ✅ Chrome (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge

**Note**: Camera access requires HTTPS in production or localhost for development.

## Extending the Application

### Adding New Gestures
1. Modify the `detect_gesture()` method in `app.py`
2. Add new gesture mappings to `gesture_mappings` dictionary
3. Update the instructions in `templates/index.html`

### Improving Accuracy
- Implement machine learning models instead of rule-based detection
- Add more training data for complex gestures
- Implement gesture smoothing and filtering

## Troubleshooting

### Camera Not Working
- Ensure camera permissions are granted
- Check if another application is using the camera
- Try refreshing the browser

### Poor Gesture Recognition
- Ensure good lighting
- Keep hands clearly visible
- Maintain proper distance from camera
- Try different hand orientations

### Performance Issues
- Close other resource-intensive applications
- Use a modern browser with hardware acceleration
- Ensure adequate system resources

## Dependencies

- Flask 2.3.3 - Web framework
- OpenCV 4.8.1.78 - Computer vision library
- MediaPipe 0.10.7 - Hand detection and tracking
- NumPy 1.24.3 - Numerical computations
- Pillow 10.0.1 - Image processing

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to:
- Add new gesture recognition capabilities
- Improve the user interface
- Optimize performance
- Add new features

## Future Enhancements

- [ ] Add more sign language gestures
- [ ] Implement letter recognition (A-Z)
- [ ] Add gesture recording and playback
- [ ] Multi-language support
- [ ] Export gesture history
- [ ] Voice synthesis for detected text
- [ ] Mobile app version