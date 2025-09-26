# How to guide

1. Install the required dependencies:
   ```bash
   uv sync --all-groups
   ```
2. Change the download dir as a workaround: [link](https://github.com/Deci-AI/super-gradients/issues/2057#issuecomment-2560628052)
    ```bash
    
    sed -i -e "s/sghub.deci.ai/sg-hub-nv.s3.amazonaws.com/g" .venv/lib/python3.9/site-packages/super_gradients/training/pretrained_models.py

    sed -i -e "s/sghub.deci.ai/sg-hub-nv.s3.amazonaws.com/g" .venv/lib/python3.9/site-packages/super_gradients/training/utils/checkpoint_utils.py

    ```

## Tracking guide
1. Explore the notebooks `tracking.ipynb` for vehicle tracking tasks using pretrained Yolo-Nas model.

## Fine-tuning guide
1. Download Vehicle dataset. This dataset is taken from Roboflow 100 project. See more: [Link](https://universe.roboflow.com/roboflow-100)
   ```bash
   make download-dataset
   ```
2. Explore the notebooks `finetune.ipynb` for fine-tuning Yolo-Nas model on vehicle dataset.