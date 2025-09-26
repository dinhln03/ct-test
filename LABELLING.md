# How to guide

1. Install dependencies
    ```
   pip install -U label-studio
   ```

2. Start Label Studio
   ```
   DATA_UPLOAD_MAX_NUMBER_FILES=10000 label-studio start --port 8080
   ```
   Note: You can change the maximum number of files by modifying the `DATA_UPLOAD_MAX_NUMBER_FILES` environment variable.

3. Open your web browser and go to `http://localhost:8080` to access the Label Studio user interface. Then sign in or create an account.
   ![alt text](assets/1.png)

4. At the main page, click on the `Create Project` button to start a new labeling project.
   ![alt text](assets/2.png)

5. Input project details such as name and description.
   ![alt text](assets/3.png)

6. At `Data Import` tab, upload your dataset by clicking on the "Upload more files" button and selecting your files or dragging and dropping them into the designated area.
   ![alt text](assets/4.png)

7. Click `Save`

8. Click `Label All Tasks` then `Go to setup`
   ![alt text](assets/5.png)

9. Choose `Browse Templates` to select a labeling template for your project. In this project, we will use the `Object Detection with Bounding Boxes` template.
   ![alt text](assets/6.png)

10. Add class that you want to detect (e.g., car, truck, pedestrian) at the `Add label names` text box. Then click `Add`. For educational purposes, I add 2 classes:
   - Car
   - Truck
   ![alt text](assets/8.png)
   ![alt text](assets/7.png)
   ![alt text](assets/9.png)

11. Good to go!. Click `Save`

12. Return back to your project. Click `Label All Tasks`
   ![alt text](assets/10.png)

13. Select **class** you want to label and select the region to create bounding box with this class
   ![alt text](assets/11.png)
   ![alt text](assets/12.png)

   Then click `Submit` to save your annotations.

14. **Continue** to annotate for other images in the dataset.

15. **It's time** to import your dataset to some standard format in order to use it for training your machine learning model with popular library such as Ultralytics or Super Gradients, which we use in this project. Label Studio supports exporting to various formats such as COCO, YOLO, and others. To export your annotations, go to the `Export` tab in your project and choose the desired format.
**Note**: Make sure to export your annotations in the format compatible with your chosen library (or method that expect specific formats). For example, in this project, we will choose `YOLO` format, but you can alternatively export to `COCO` format, which is also a widely used format in the computer vision community.
   ![alt text](assets/13.png)
   Check out this [link](https://docs.ultralytics.com/datasets/detect/) to learn more about different formats for many popular computer vision tasks. 