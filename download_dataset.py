import os
from roboflow import Roboflow

api_key = os.environ["ROBOFLOW_API_KEY"]

rf = Roboflow(api_key=api_key)

project = rf.workspace("sumans-workspace-cpigq").project("weapon-mv8pr-jdjlt")

version = project.version(1)

dataset = version.download("yolov11")

print("Dataset downloaded successfully!")
print("Dataset location:", dataset.location)
