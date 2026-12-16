# Data Dictionary – Operation Delay Analysis

## Overview

This document describes the important columns in the Surat Textile Manufacturing dataset.

The cleaned dataset contains 12,000 records and 28 columns.

## Core Dataset Columns

### Order Information
- **order_id:** Unique identifier assigned to each order.
- **order_date:** Date when the order was placed.
- **order_priority:** Priority assigned to the order.
- **order_status:** Current completion status of the order.

### Production Information
- **production_start_date:** Date when production started.
- **planned_completion_date:** Scheduled completion date.
- **actual_completion_date:** Actual date when the order was completed.
- **department:** Department responsible for handling the order.
- **machine_id:** Machine assigned to the order.
- **fabric_type:** Type of fabric being manufactured.
- **shift:** Production shift during which the work was performed.

### Quantity and Workforce Information
- **order_quantity_m:** Total order quantity measured in meters.
- **worker_count:** Number of workers assigned to the order.
- **expected_duration_days:** Planned duration for completing the order.
- **actual_duration_days:** Actual time taken to complete the order.

### Delay and Operational Information
- **delay_days:** Difference between actual and planned completion dates.
- **material_delay:** Indicates whether a material delay occurred.
- **machine_breakdown:** Indicates whether a machine breakdown occurred.
- **quality_rework:** Indicates whether quality-related rework was required.
- **downtime_hours:** Total machine downtime in hours.
- **electricity_kwh:** Electricity consumed during production, measured in kilowatt-hours.

## Engineered Columns

The cleaned dataset also contains additional columns created during preprocessing and analysis. These include:

- Standardized date columns ending with `_clean`.
- Parsed date columns created during date conversion.
- Derived duration and delay-related fields.
- Other columns generated during data cleaning and validation.

## Data Types

The dataset contains the following types of data:

- **String:** Unique identifiers and text-based values.
- **Date:** Order and production-related dates.
- **Numeric:** Quantities, durations, delays, worker counts, downtime, and electricity consumption.
- **Categorical:** Departments, machines, fabric types, shifts, priorities, and order statuses.

## Important Notes

- Negative delay values indicate that an order was completed earlier than planned.
- Zero delay indicates on-time completion.
- Positive delay values indicate late completion.
- Actual completion dates, actual durations, and delay values may be missing for orders that have not yet been completed.
- Missing values in incomplete orders are not necessarily data errors.
- The dataset is synthetic and does not represent actual factory records.