from ultralytics import YOLO

# Load model architecture (FROM SCRATCH)
model = YOLO('yolov8n.yaml')

# Train model
model.train(
    data='datasets/product_images/data.yaml',  # your YAML
    epochs=100,        # start with 100 (faster)
    imgsz=640,
    batch=8,           # reduce if memory issues
    pretrained=False,
    project='D:/yolo_runs',   # save outside C drive
    name='retail_scratch'
)

print("Training started!")