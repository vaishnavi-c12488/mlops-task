import pandas as pd
import numpy as np
import yaml
import logging
import argparse
import json
import time
import sys


def setup_logging(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def load_config(config_path):
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    if not all(k in config for k in ["seed", "window", "version"]):
        raise ValueError("Invalid config structure")

    return config


def load_data(input_path):
    try:
        df = pd.read_csv(input_path)
    except FileNotFoundError:
        raise Exception("Input file not found")
    except Exception:
        raise Exception("Invalid CSV format")

    if df.empty:
        raise Exception("Empty file")

    if "close" not in df.columns:
        raise Exception("Missing 'close' column")

    return df


def main(args):
    start_time = time.time()

    try:
        setup_logging(args.log_file)
        logging.info("Job started")

        config = load_config(args.config)
        logging.info(f"Config loaded: {config}")

        np.random.seed(config["seed"])

        df = load_data(args.input)
        logging.info(f"Rows loaded: {len(df)}")

        window = config["window"]

        df["rolling_mean"] = df["close"].rolling(window).mean()
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

        valid_df = df.dropna()

        rows_processed = len(valid_df)
        signal_rate = valid_df["signal"].mean()

        latency_ms = int((time.time() - start_time) * 1000)

        result = {
            "version": config["version"],
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": config["seed"],
            "status": "success"
        }

        logging.info(f"Metrics: {result}")
        logging.info("Job completed successfully")

        with open(args.output, "w") as f:
            json.dump(result, f, indent=2)

        print(json.dumps(result, indent=2))
        sys.exit(0)

    except Exception as e:
        latency_ms = int((time.time() - start_time) * 1000)

        error_result = {
            "version": "v1",
            "status": "error",
            "error_message": str(e)
        }

        logging.error(str(e))

        with open(args.output, "w") as f:
            json.dump(error_result, f, indent=2)

        print(json.dumps(error_result, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()
    main(args)