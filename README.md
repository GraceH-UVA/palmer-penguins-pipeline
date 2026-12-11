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