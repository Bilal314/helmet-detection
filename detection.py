import os
from roboflow import Roboflow

def detect_helmets(input_path, output_folder):
    """
    Detects helmets using the Roboflow API.
    """
    filename = os.path.basename(input_path)
    output_path = os.path.join(output_folder, filename)
    
    # Initialize Roboflow
    rf = Roboflow(api_key="0H2lCXaOqBvhbuCbRLec")
    project = rf.workspace().project("helmet-detection-kkpno")
    model = project.version(1).model
    
    # Predict
    # confidence=40, overlap=30 are reasonable defaults
    prediction = model.predict(input_path, confidence=40, overlap=30)
    
    # Save results
    # prediction.save() saves the image with bounding boxes
    prediction.save(output_path)
    
    # Get detection count
    predictions_data = prediction.json()
    detection_count = len(predictions_data['predictions'])
    
    return filename, detection_count
