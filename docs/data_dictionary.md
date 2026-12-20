# Data Dictionary

## 1. Introduction

This document describes the structure and meaning of the data collected from the Adzuna Jobs API for the Job Market Skill Pipeline project.

The purpose of this data dictionary is to understand the source data before performing data cleaning, transformation, and loading operations.

It documents the main API response structure, individual job fields, nested objects, and observations about the sample response.

## 2. API Response Structure

The API returns a JSON response containing general information about the search and a list of job postings.

The main keys in the response are:

| Key | Data Type | Description |
|---|---|---|
| `mean` | Number | Mean salary statistic returned by the API. |
| `count` | Integer | Total number of matching job results reported by the API. |
| `__CLASS__` | String | API metadata identifying the response class. |
| `results` | List | Contains the individual job posting records. Each item in this list is a dictionary/object. |

## 3. Individual Job Fields

Each item inside the `results` list represents an individual job posting.

The following table describes the fields observed in the sample API response.

| Field | Observed Data Type | Description |
|---|---|---|
| `id` | String | Unique identifier assigned to a job posting by Adzuna. |
| `title` | String | Title or name of the job position. |
| `created` | String | Date and time when the job posting was created, in ISO 8601 format. |
| `description` | String | Text describing the job role, responsibilities, and requirements. |
| `adref` | String | Reference identifier associated with the advertisement. |
| `redirect_url` | String | URL that directs users to the original job listing. |
| `latitude` | Number | Geographic latitude associated with the job location. |
| `longitude` | Number | Geographic longitude associated with the job location. |
| `salary_min` | Number | Minimum salary specified for the job, when available. |
| `salary_max` | Number | Maximum salary specified for the job, when available. |
| `salary_is_predicted` | String | Indicates whether the salary value is predicted. The sample response contains the value `"0"`. |
| `contract_time` | String | Describes the working-time arrangement, such as `full_time`. |
| `contract_type` | String | Describes the type of employment contract, when available. |
| `company` | Object | Contains information about the company offering the job. |
| `location` | Object | Contains information about the job's location. |
| `category` | Object | Contains the job category information. |
| `class` | Object | Contains additional classification information returned by the API. |

## 4. Nested Fields

Some fields in the job records contain nested JSON objects instead of simple values.

These objects contain additional information that can be accessed through their individual keys.

### 4.1 Company

The `company` field contains information about the company offering the job.

| Nested Field | Description |
|---|---|
| `company.display_name` | Display name of the company. |

### 4.2 Location

The `location` field contains information about the geographical location of the job.

| Nested Field | Description |
|---|---|
| `location.area` | List representing the geographical area hierarchy, such as country, state, and city. |
| `location.display_name` | Human-readable display name of the job location. |

### 4.3 Category

The `category` field contains information about the category assigned to the job posting.

| Nested Field | Description |
|---|---|
| `category.label` | Human-readable name of the job category. |
| `category.tag` | Category identifier or tag used by the API. |

## 5. Data Types and Missing Values

The API response is received in JSON format. After parsing the response using Python's JSON functionality, JSON objects become Python dictionaries and JSON arrays become Python lists.

Some observations from the five sample job records:

- The `results` field contains a list of job records.
- Individual job records contain different fields and nested objects.
- Some fields, including `salary_min`, `salary_max`, `contract_time`, `contract_type`, `latitude`, and `longitude`, were missing from at least one sample record.
- The `salary_is_predicted` field was observed as a string in the sample response.
- A field being absent from a record is not necessarily the same as a field being present with an explicit JSON `null` value.

The data types and missing values will need to be handled carefully during the transformation stage to ensure consistent processing.

## 6. Observations from the Sample Response

After inspecting the sample API response, the following observations were made:

1. The API returns general search information along with a list of job postings.
2. Each job posting is represented as a JSON object containing multiple fields.
3. Some fields contain nested objects, such as `company`, `location`, and `category`.
4. Not every job posting contains all the same fields.
5. The API response contains both descriptive information, such as job titles and descriptions, and structured information, such as salary, location, and employment type.
6. The total number of matching results reported by the API can be greater than the number of records returned in a single response. This is why pagination will be important when extracting larger amounts of data.

## 7. Purpose in the Pipeline

Understanding the API response structure will help determine how the raw data should be processed in the next stages of the pipeline.

The extracted JSON data will be preserved as raw data before transformation. Later stages will handle tasks such as cleaning, standardizing fields, extracting skills from job descriptions, handling missing values, and preparing records for loading into the database.

