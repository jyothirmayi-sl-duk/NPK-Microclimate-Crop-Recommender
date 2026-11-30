
import csv
import math
import os

dataset_path = "data/raw/Crop_recommendation.csv"
clean_file_path = "data/processed/clean_crop_soil.csv"
audit_file_path = "data/processed/crop_soil_audit.log"


def run_ingestion(
    dataset_path=dataset_path,
    clean_file_path=clean_file_path,
    audit_file_path=audit_file_path
):

    print("Starting crop dataset ingestion process")
    print("Dataset path:", dataset_path)

    if os.path.exists(dataset_path):
        print("Dataset file found.")

        try:
            os.makedirs(os.path.dirname(clean_file_path), exist_ok=True)

            with open(dataset_path, "r") as csv_file:
                csv_reader = csv.DictReader(csv_file)

                print("\nColumn names:")
                print(csv_reader.fieldnames)

                print("\nReading dataset rows...")

                required_columns = [
                    "N", "P", "K", "temperature",
                    "humidity", "ph", "rainfall", "label"
                ]

                missing_columns = []

                for column in required_columns:
                    if column not in csv_reader.fieldnames:
                        missing_columns.append(column)

                if len(missing_columns) > 0:
                    raise ValueError("Missing required columns: " + str(missing_columns))

                numerical_columns = [
                    "N", "P", "K", "temperature",
                    "humidity", "ph", "rainfall"
                ]

                valid_crop_labels = [
                    "rice", "maize", "chickpea", "kidneybeans",
                    "pigeonpeas", "mothbeans", "mungbean", "blackgram",
                    "lentil", "pomegranate", "banana", "mango",
                    "grapes", "watermelon", "muskmelon", "apple",
                    "orange", "papaya", "coconut", "cotton",
                    "jute", "coffee"
                ]

                row_count = 0
                valid_rows = []
                rejected_rows = []

                for row in csv_reader:
                    row_count = row_count + 1
                    reasons = []

                    for column in required_columns:
                        if row[column] is None or row[column].strip() == "":
                            reasons.append("Missing value in " + column)

                    if row["label"] is not None and row["label"].strip() != "":
                        if row["label"].strip().lower() not in valid_crop_labels:
                            reasons.append("Invalid crop label")

                    for column in numerical_columns:
                        value = row[column]

                        if value is not None and value.strip() != "":
                            try:
                                numeric_value = float(value)

                                if not math.isfinite(numeric_value):
                                    reasons.append("Invalid NaN or infinity in " + column)

                                elif column in ["N", "P", "K", "rainfall"]:
                                    if numeric_value < 0:
                                        reasons.append("Negative value in " + column)

                                elif column == "ph":
                                    if numeric_value < 0 or numeric_value > 14:
                                        reasons.append("Invalid pH value")

                                elif column == "temperature":
                                    if numeric_value < 0 or numeric_value > 50:
                                        reasons.append("Invalid temperature value")

                            except ValueError:
                                reasons.append("Non-numeric value in " + column)

                    if len(reasons) == 0:
                        valid_rows.append(row)
                    else:
                        rejected_rows.append({
                            "row_number": row_count,
                            "data": row,
                            "reasons": reasons
                        })

                    if row_count <= 5:
                        print(row)

                if len(valid_rows) > 0:
                    temperatures = [
                        float(row["temperature"]) for row in valid_rows
                    ]
                    print("Minimum temperature:", min(temperatures))
                    print("Maximum temperature:", max(temperatures))
                else:
                    print("No valid rows available to calculate temperature range.")

                print("\nTotal number of rows:", row_count)
                print("Valid rows:", len(valid_rows))
                print("Rejected rows:", len(rejected_rows))

                print("\nRejected Row Details:")

                for rejected in rejected_rows:
                    print("Row Number:", rejected["row_number"])
                    print("Data:", rejected["data"])
                    print("Reasons:", rejected["reasons"])
                    print("-----------------------------")

                with open(clean_file_path, "w", newline="") as clean_file:
                    csv_writer = csv.DictWriter(
                        clean_file,
                        fieldnames=required_columns
                    )

                    csv_writer.writeheader()
                    csv_writer.writerows(valid_rows)

                print("\nClean dataset saved successfully.")

                os.makedirs(os.path.dirname(audit_file_path), exist_ok=True)

                with open(audit_file_path, "w") as audit_file:

                    if len(rejected_rows) > 0:
                        for rejected in rejected_rows:
                            audit_file.write(
                                "Row Number: " + str(rejected["row_number"]) + "\n"
                            )
                            audit_file.write("Data: " + str(rejected["data"]) + "\n")
                            audit_file.write("Reasons: " + str(rejected["reasons"]) + "\n")
                            audit_file.write("-----------------------------\n")

                    else:
                        audit_file.write("No rejected rows found.\n")

                print("Audit log saved successfully.")

                return clean_file_path, audit_file_path

        except (OSError, csv.Error, ValueError) as error:
            print("Error while reading dataset:", error)
            raise

    else:
        raise FileNotFoundError("Dataset file not found: " + dataset_path)


class CropRecommenderEngine:

    def __init__(self):
        self._data = []
        self._crop_centroids = {}
        self._distance_metric = "euclidean"

    def load_from_csv(self, file_path):
        with open(file_path, "r") as csv_file:
            csv_reader = csv.DictReader(csv_file)
            self._data = list(csv_reader)

        print("Dataset loaded successfully.")
        print("Total records:", len(self._data))

    def train_nearest_centroid(self, distance_metric="euclidean"):

        if distance_metric not in ["euclidean", "manhattan"]:
            raise ValueError("Invalid distance metric")

        self._distance_metric = distance_metric

        numerical_columns = [
            "N", "P", "K", "temperature",
            "humidity", "ph", "rainfall"
        ]

        crop_data = {}

        for row in self._data:
            crop_name = row["label"]

            if crop_name not in crop_data:
                crop_data[crop_name] = []

            values = [float(row[column]) for column in numerical_columns]
            crop_data[crop_name].append(values)

        for crop_name, values in crop_data.items():
            centroid = []

            for i in range(len(numerical_columns)):
                average = sum(row[i] for row in values) / len(values)
                centroid.append(average)

            self._crop_centroids[crop_name] = centroid

        print("Nearest centroid model trained successfully.")
        print("Distance metric:", self._distance_metric)
        print("Total crop classes:", len(self._crop_centroids))

    def summary_report(self):

        print("\nCROP RECOMMENDER SUMMARY")
        print("-----------------------------")
        print("Total records:", len(self._data))
        print("Distance metric:", self._distance_metric)
        print("Total crop classes:", len(self._crop_centroids))

        print("\nCrop Centroids:")

        for crop_name, centroid in self._crop_centroids.items():
            print(crop_name, ":", centroid)


if __name__ == "__main__":

    clean_path, audit_path = run_ingestion()

    engine = CropRecommenderEngine()
    engine.load_from_csv(clean_path)
    engine.train_nearest_centroid()
    engine.summary_report()

    try:
        engine.train_nearest_centroid("invalid")
    except ValueError as error:
        print("Invalid metric test passed:", error)

