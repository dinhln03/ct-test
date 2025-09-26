DATASET_URL = https://app.roboflow.com/ds/RwDqkyvmDN?key=yMigO1Hd7h
DATASET_DIR = data/vehicle_dataset
ZIP_FILE = roboflow.zip

.PHONY: download-dataset clean

download-dataset:
	mkdir -p $(DATASET_DIR)
	curl -L "$(DATASET_URL)" -o $(ZIP_FILE)
	unzip -o $(ZIP_FILE) -d $(DATASET_DIR)
	rm $(ZIP_FILE)

clean-dataset:
	rm -rf $(DATASET_DIR)
