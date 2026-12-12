
# Palmer Penguins ETL Pipeline

## Project Overview

This project builds a containerized ETL (Extract, Transform, Load) pipeline using the Palmer Penguins dataset. The pipeline reads penguin data from a CSV file, cleans and transforms the data, and saves a summary of average body mass by species and island.

## Dataset

The input dataset is `data/penguins.csv`, which contains 344 penguin observations.

Source: [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)

## ETL Process

1. **Extract:** Reads penguin records from the input CSV file.
2. **Transform:** Rejects records with missing or invalid body mass, converts body mass from grams to kilograms, and groups records by species and island.
3. **Load:** Writes the number of penguins and average body mass for each group to `output/penguin_summary.csv`.

## Architecture

![Architecture diagram](assets/architecture.png)

## Requirements

Docker is required to build and run the pipeline. Python dependencies are managed inside the container.

## Build the Docker Image

From the project root directory, run:

```bash
docker build -t penguin-pipeline .
```

## Run the Pipeline Locally

Run the pipeline using Docker:

```bash
docker run --rm -v "$(pwd)/output:/app/output" penguin-pipeline
```

The output is saved to `output/penguin_summary.csv` in the project directory.

## Run the Published Docker Image

The published image is available through GitHub Container Registry:

`ghcr.io/graceh-uva/palmer-penguins-pipeline:1.0.1`

To run the published image directly:

```bash
docker run --rm -v "$(pwd)/output:/app/output" ghcr.io/graceh-uva/palmer-penguins-pipeline:1.0.1
```

This allows users to run the pipeline without building the Docker image themselves.

## Run Tests

To run the automated tests inside the container:

```bash
docker run --rm penguin-pipeline python -m unittest discover -s tests
```

The test suite contains five tests covering extraction, transformation, invalid data handling, loading, and the complete pipeline.

## Pipeline Metrics

The pipeline reports:
- Number of records read
- Number of records rejected
- Number of summary records written
- Total elapsed time

## Expected Output

The pipeline produces five summary records, grouped by species and island, containing penguin counts and average body mass in kilograms.

## Credits

Dataset: [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)

Code: Original implementation developed for the DS2022 Data Project 1 assignment.