# ML/MLOps Task - Batch Pipeline

## Overview

This project is a simple Python-based data pipeline.

It reads a dataset containing price data, calculates a rolling average of the "close" values, and generates a signal:

* 1 when the current value is higher than the average
* 0 otherwise

The goal of this project is to demonstrate basic MLOps concepts such as reproducibility, logging, error handling, and Docker-based execution.


## Configuration

The pipeline uses a configuration file (`config.yaml`):

```yaml
seed: 42
window: 5
version: "v1"
```

* seed ensures reproducible results
* window defines the rolling average size
* version identifies the pipeline version


## What the Program Does

1. Loads and validates the configuration file
2. Reads the dataset and checks if the `close` column exists
3. Computes rolling mean on the `close` values
4. Generates a signal:

   * 1 if close > rolling_mean
   * 0 otherwise
5. Calculates metrics:

   * rows_processed
   * signal_rate
   * latency (execution time)



## Run Locally

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```



## Docker Build

```bash
docker build -t mlops-task .
```

---

## Docker Run

```bash
docker run --rm mlops-task
```



## Example Output (metrics.json)

```json
{
  "version": "v1",
  "rows_processed": 9996,
  "metric": "signal_rate",
  "value": 0.4991,
  "latency_ms": 19,
  "seed": 42,
  "status": "success"
}
```



## Project Structure

```
mlops-task/
│
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── metrics.json
├── run.log
├── README.md
```



## Error Handling

The program handles:

* Missing input file
* Invalid CSV format
* Empty dataset
* Missing `close` column
* Invalid configuration

If an error occurs, the program still creates a `metrics.json` file with error details.



## Notes

* Results are reproducible using a fixed seed
* Initial rows without enough data for rolling mean are ignored
* No hardcoded paths are used
* The project can be run locally or using Docker


