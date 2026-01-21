from ultralytics import YOLO

model = YOLO("yolo11n.pt")
model.train(
    data="./yolo_config.yaml",
    epochs=100,
    imgsz=512,
    batch=2,
    device=0,
)

