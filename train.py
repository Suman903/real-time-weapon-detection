from ultralytics import YOLO
import torch

def main():
    print("CUDA:", torch.cuda.is_available())
    print("GPU:", torch.cuda.get_device_name(0))

    model = YOLO("yolo11n.pt")

    model.train(
        data="Weapon-1/data.yaml",
        epochs=80,
        imgsz=416,
        batch=4,
        device=0,
        workers=0,
        patience=20,
        project="runs",
        name="weapon_yolo11n"
    )

if __name__ == "__main__":
    main()