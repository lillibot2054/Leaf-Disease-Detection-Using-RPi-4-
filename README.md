# Leaf-Disease-Detection-Using-RPi-4-

AI-BASED AGRICULTURAL LEAF DISEASE DETECTION ROVER
1. Introduction
Agriculture plays an important role in food production and the livelihood of millions of people. One of the major challenges faced by farmers is the early identification of plant diseases. Diseases that are not detected at the right time can spread rapidly and affect crop quality and yield. Traditionally, identifying plant diseases often depends on visual inspection by farmers or agricultural experts, which can be time-consuming and may not always provide consistent results.
This project proposes an AI-based agricultural rover that combines computer vision, artificial intelligence, robotics, and IoT-based monitoring to assist in the detection of plant leaf diseases. The rover is designed to move through agricultural environments, capture images of plant leaves using a camera, and analyze the captured images using a trained deep-learning model.
The system is implemented around a Raspberry Pi 4, allowing image processing and AI inference to be performed locally without depending on a continuous internet connection. A mobile dashboard provides a convenient interface for viewing the live camera feed, capturing leaf images, monitoring AI predictions, controlling the rover motors, and positioning the camera using a servo motor.
2. Problem Statement
Plant diseases can significantly reduce agricultural productivity when they are not identified at an early stage. Manual inspection of large agricultural areas requires considerable time and effort, and disease identification based only on visual observation can be difficult, especially when symptoms of different diseases appear similar.
There is therefore a need for a compact and practical system that can:
Capture plant images directly in the field.
Process images automatically.
Identify disease patterns using artificial intelligence.
Provide results quickly to the user.
Allow the user to remotely control the agricultural platform.
Operate using an affordable and portable computing platform.
The proposed rover addresses these requirements by combining a mobile robotic platform with an AI-based leaf disease detection system.


3. Objectives
The main objective of this project is to develop a mobile agricultural rover capable of assisting in plant disease identification using AI-based image analysis.
The specific objectives are:
To develop a camera-based system for capturing plant leaf images.
To preprocess captured images before AI analysis.
To use a trained deep-learning model for plant disease classification.
To deploy the AI model on a Raspberry Pi 4 using a .tflite model.
To support disease classification across multiple crop types.
To use image processing techniques such as HSV-based green masking to identify the leaf region.
To provide the original captured image and corresponding green mask for visual comparison.
To provide a mobile dashboard for remote monitoring and control.
To control the rover's movement using two DC motors.
To control the camera direction using a servo motor.
To provide LED indicators for important system states such as startup and hotspot readiness.
To reject unsupported plant images instead of blindly assigning them to an unrelated crop or disease class.
4. Proposed System
The proposed system consists of a Raspberry Pi 4 mounted on a mobile rover platform. A camera is positioned above a servo motor so that the viewing direction can be adjusted remotely.
When the system is started, the Raspberry Pi initializes the camera, AI model, GPIO devices, servo, motors, and wireless hotspot. The system also clears previous captured images so that each session starts with a clean capture directory.
The rover creates its own Wi-Fi hotspot, allowing a mobile phone to connect directly to the Raspberry Pi. Through the mobile dashboard, the user can view the live camera stream, move the rover, adjust the camera position, capture a leaf image, and view the AI analysis.
When the Capture command is pressed, the current camera image is captured and processed. The image is converted into a suitable format for the AI model, while an HSV-based green mask is generated to visually identify the leaf region. The captured image and its corresponding mask are displayed together in the dashboard.
The AI model then analyzes the image and produces a disease prediction along with a confidence value. The system extracts the crop and disease information from the model's classification result and displays it on the mobile dashboard.


5. System Architecture
The overall system can be represented as:
Camera → Image Capture → Image Preprocessing → Green Mask Generation → AI Inference → Crop/Disease Classification → Result Display
At the same time:
Mobile Dashboard → Raspberry Pi → Motor Control
and:
Mobile Dashboard → Raspberry Pi → Servo Control → Camera Position
The Raspberry Pi acts as the central controller, connecting the camera, AI model, motors, servo, LED indicator, and mobile dashboard into a single system.
6. Image Processing
Before AI inference, the captured image is processed to improve its suitability for analysis.
The system uses HSV (Hue, Saturation, Value) color space processing to generate a green color mask. This mask helps isolate the green leaf region from the surrounding background.
The general processing sequence is:
Captured RGB Image → HSV Conversion → Green Color Mask → Leaf Region Identification → AI Input
The dashboard displays both the original image and the generated green mask. This provides a visual comparison between the captured scene and the region identified as the leaf.
This feature also makes the processing stage easier to understand and helps in observing whether the captured leaf is suitable for analysis.
7. Artificial Intelligence
The project uses a deep-learning image-classification model deployed on the Raspberry Pi in TensorFlow Lite format.
The current model accepts an image with an input size of:
224 × 224 × 3
and produces predictions for 38 disease/healthy classes.

The current model covers 15 crop categories, including:
Apple
Blueberry
Cherry
Corn (Maize)
Grape
Paddy
Orange
Peach
Bell Pepper
Potato
Raspberry
Soybean
Squash
Strawberry
Tomato
The model includes both healthy and diseased classes for the crops represented in the training dataset.
The Raspberry Pi performs inference locally, allowing the system to operate without sending the captured image to an external server.
8. Unsupported Crop Handling
A major practical limitation of a classification model is that it may produce a prediction even when the input image does not belong to any of the crops used during training.
For example, if a guava leaf is presented to a model trained on the above crop categories, the model may incorrectly assign it to the class with the highest numerical confidence.
To address this issue, the project introduces an additional validation stage. The system checks the detected leaf and the model prediction before presenting the result.
If the system determines that the input does not belong to a supported crop category, the dashboard can report:
Unknown / Unsupported Crop
instead of presenting a misleading disease prediction.
This makes the system more practical for real-world use.



9. Raspberry Pi Deployment
The entire application is designed to run directly on the Raspberry Pi 4.
The Raspberry Pi performs:
Camera operation
Image capture
Image preprocessing
HSV mask generation
AI inference
Disease result processing
Web server operation
Wi-Fi hotspot operation
DC motor control
Servo control
LED status indication
Using a .tflite model reduces the computational requirements compared with running a full training framework on the Raspberry Pi.
The AI model is therefore used only for inference on the rover, while model training can be performed separately when improved or expanded datasets are available.
10. Mobile Dashboard
A browser-based mobile dashboard has been developed to provide a simple interface for operating the rover.
The dashboard provides:
Live Camera
The user can view the live camera feed from the Raspberry Pi.
Rover Motor Control
The dashboard provides controls for:
Forward
Backward
Left
Right
Stop
These commands are sent to the Raspberry Pi through Flask and control the two DC motors connected to the motor driver.
Camera Servo Control
A slider allows the user to position the camera continuously between approximately:
0° – 180°
The servo is mounted below the camera so that the viewing direction can be changed remotely.
The servo is detached when it is not being moved to reduce unnecessary vibration and power consumption.
Capture and AI Analysis
The user can press the Capture button to analyze the current camera view.
The dashboard displays:
Current captured image
Green HSV mask
Leaf area information
Crop
Disease
Confidence
AI analysis result
Only the newly captured image and its corresponding mask are displayed for the current analysis rather than showing all previous images in the capture folder.
11. Rover Movement System
The rover uses two DC motors connected through a motor driver.
The motor control configuration is:
Motor 1
GPIO 6
GPIO 13
Motor 2
GPIO 19
GPIO 26
The two motors can be operated in different directions to achieve forward, backward, left, and right movement.
The motor system is controlled remotely through the mobile dashboard.
12. Camera Positioning System
A servo motor is connected to GPIO18 and supports remote camera positioning.
The camera is mounted on top of the servo, allowing it to scan different directions without physically moving the entire rover.
The mobile dashboard uses a linear slider to select the required camera angle from approximately 0° to 180°.
The servo is detached during idle periods to minimize vibration.
13. LED Status Indication
An LED connected to GPIO23 is used as a visual system-status indicator.
During startup, the LED provides a slow blinking sequence to indicate that the system is initializing.
After the rover successfully creates its Wi-Fi hotspot, the LED performs a faster blinking sequence to indicate that the dashboard is ready for connection.
This provides a simple hardware-level indication of the rover's operating state.
14. Wireless Communication
The Raspberry Pi creates a local Wi-Fi hotspot named:
LeafRover
The mobile phone connects directly to this hotspot and accesses the dashboard through the Raspberry Pi's local IP address.
This arrangement allows the rover to be operated in locations where an external Wi-Fi network or internet connection may not be available.
The communication between the mobile dashboard and Raspberry Pi is handled using a Flask-based web application.





15. Working Principle
The complete operation of the system can be summarized as follows:
The Raspberry Pi is powered on.
The system initializes the GPIO devices, LED, servo, camera, and AI model.
Previous capture images are cleared.
The Raspberry Pi creates the LeafRover Wi-Fi hotspot.
The user connects a mobile phone to the hotspot.
The mobile dashboard displays the live camera stream.
The user can move the rover using the motor controls.
The camera can be positioned using the servo slider.
The user presses Capture when a leaf is positioned in front of the camera.
The current image is saved.
The image is processed and an HSV green mask is generated.
The image is resized and prepared for AI inference.
The TensorFlow Lite model performs disease classification.
The predicted crop and disease are extracted from the result.
Confidence is calculated and displayed.
Unsupported crops can be reported as Unknown / Unsupported Crop.
The captured image and corresponding green mask are displayed on the mobile dashboard.
The user can continue scanning and analyzing additional leaves.
16. Advantages
The proposed system provides several advantages:
Portable: The system is mounted on a mobile rover.
Real-time: AI inference is performed locally on the Raspberry Pi.
Remote operation: The rover can be controlled through a mobile phone.
Offline capable: Internet connectivity is not required for normal AI inference.
Multi-crop support: The current model supports 14 crop categories.
Visual processing: The green mask provides a clear view of the detected leaf region.
Expandable: Additional crop and disease classes can be incorporated through improved training datasets.
Low-cost platform: Raspberry Pi and commonly available robotic components are used.
Integrated system: AI, computer vision, robotics, camera control, and wireless communication are combined into one platform.



17. Limitations
The current system also has some limitations.
The accuracy of disease detection depends strongly on the quality and variety of the training dataset. Lighting conditions, leaf orientation, background, camera distance, and disease severity can affect the prediction.
The current AI model supports only the crop and disease classes represented in its training dataset. Therefore, crops outside these categories require an unsupported-crop handling mechanism rather than being treated as known diseases.
The Raspberry Pi also has limited computational resources compared with a desktop or dedicated AI accelerator, so the model needs to remain reasonably lightweight for real-time operation.
18. Future Scope
The project can be further developed in several directions.
Future versions can include a larger and more diverse dataset covering additional crops and diseases. Model optimization can also improve accuracy and inference speed.
The rover can be enhanced with:
GPS-based field mapping
IoT cloud monitoring
Disease-location mapping
Automated crop-row navigation
Obstacle detection
Environmental sensors
Soil moisture monitoring
Temperature and humidity sensing
Automated disease severity estimation
Multiple-camera imaging
Improved edge-AI hardware
Automatic scanning of multiple plants
Historical disease monitoring
Farmer notification systems
The system could eventually evolve from a remotely controlled disease-detection rover into a more autonomous agricultural monitoring platform.




19. Expected Outcome
The expected outcome of this project is a functional AI-powered agricultural rover capable of capturing plant leaf images, processing them locally, identifying supported crop diseases, and presenting the results through a mobile dashboard.
The system brings together Artificial Intelligence, Computer Vision, Robotics, Embedded Systems, and IoT-based communication in a single practical agricultural application.
Rather than replacing farmers or agricultural experts, the proposed system is intended to act as a technological assistance tool that can make crop monitoring faster, more accessible, and more consistent.
20. Conclusion
The proposed AI-based agricultural leaf disease detection rover demonstrates how modern technologies can be combined to address a practical agricultural problem. By integrating a Raspberry Pi 4, camera, AI-based image classification, image processing, robotic movement, servo-based camera positioning, and a mobile dashboard, the system provides a compact platform for intelligent crop-health monitoring.
The project began as a simple image-based disease detection concept and has been developed toward a mobile field platform capable of bringing AI-based crop monitoring closer to real agricultural environments.
With further improvements in datasets, model accuracy, autonomous navigation, and environmental sensing, the system has the potential to become a more comprehensive precision-agriculture platform.

