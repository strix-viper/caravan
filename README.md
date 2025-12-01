# Caravan Reservation System

This project is a simple application to manage caravan reservations.

## Features

*   Create new caravan reservations.
*   Check for conflicts with existing reservations.
*   Uses AWS DynamoDB for data persistence.

## Architecture

*   Python backend with a service layer and a data access layer.
*   Utilizes the `boto3` library for AWS interactions.

## Setup and Installation

Follow these steps to get the project running:

1.  **Create Python Virtual Environment:**
    ```bash
    python3 -m venv .venv
    ```

2.  **Activate Virtual Environment:**
    ```bash
    source .venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install boto3
    ```

4.  **Install and Configure AWS CLI:**
    If not already installed, refer to the [AWS CLI Documentation](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) to install it.
    You will need to configure your AWS credentials. Run the following command and follow the prompts to enter your access key, secret access key, default region, etc.:
    ```bash
    aws configure
    ```
    Alternatively, you can set environment variables:
    ```bash
    export AWS_ACCESS_KEY_ID="YOUR_ACCESS_KEY"
    export AWS_SECRET_ACCESS_KEY="YOUR_SECRET_ACCESS_KEY"
    export AWS_DEFAULT_REGION="your-aws-region" # e.g., us-east-1
    ```

5.  **Create DynamoDB Table:**
    Use the `create_table.sh` script provided in the project root to create the DynamoDB table.
    ```bash
    bash create_table.sh
    ```
    This script will create a table named `CaravanReservations` with `reservation_id` as the partition key, and add a Global Secondary Index (GSI) named `CaravanIndex` with `caravan_id` as its partition key.

## How to Run

Once all the setup is complete, you can run the application using the following command:

```bash
.venv/bin/python src/app.py
```

This script will demonstrate various scenarios of the caravan reservation system, attempting to save and retrieve data from DynamoDB.