print("RUN_PIPELINE FILE STARTED", flush=True)

import argparse
import sys
from pathlib import Path

from src import ingestion, visualizer

BASE_DIR = Path(__file__).resolve().parent


def run_pipeline(input_path, output_dir, report_dir):

    print("\n======================================")
    print("NPK CROP RECOMMENDATION PIPELINE")
    print("======================================")

    input_path = Path(input_path)
    output_dir = Path(output_dir)
    report_dir = Path(report_dir)

    if not input_path.is_absolute():
        input_path = BASE_DIR / input_path

    if not output_dir.is_absolute():
        output_dir = BASE_DIR / output_dir

    if not report_dir.is_absolute():
        report_dir = BASE_DIR / report_dir

    output_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    clean_file = output_dir / "clean_crop_soil.csv"
    audit_file = output_dir / "crop_soil_audit.log"

    # STEP 1: DATA INGESTION
    print("\n[1/3] DATA INGESTION")

    clean_path, audit_path = ingestion.run_ingestion(
        dataset_path=str(input_path),
        clean_file_path=str(clean_file),
        audit_file_path=str(audit_file)
    )

    print("Clean dataset:", clean_path)
    print("Audit log:", audit_path)

    # STEP 2: DATA ANALYSIS
    print("\n[2/3] DATA ANALYSIS")
    from src import analyzer

    data = analyzer.run_analysis(clean_path)

    # STEP 3: DATA VISUALIZATION
    print("\n[3/3] DATA VISUALIZATION")

    visualizer.generate_visualizations(data)

    print("\n======================================")
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("======================================")


def main():

    parser = argparse.ArgumentParser(
        description="NPK and Micro-Climate Crop Recommendation Pipeline"
    )

    parser.add_argument(
        "--input",
        default="data/raw/crop_recommendation.csv"
    )

    parser.add_argument(
        "--output-dir",
        default="data/processed"
    )

    parser.add_argument(
        "--report-dir",
        default="reports"
    )

    args = parser.parse_args()

    try:
        run_pipeline(
            args.input,
            args.output_dir,
            args.report_dir
        )

    except Exception as error:
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
