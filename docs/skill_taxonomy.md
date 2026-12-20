# Skill Taxonomy

## 1. Purpose

The purpose of this document is to define a standardized list of technical skills that our Job Market Skill Pipeline will identify from job descriptions.

Job descriptions may mention the same skill using different names, abbreviations, or spelling variations. A skill taxonomy helps map these variations to one standardized skill name.

This will make skill extraction and analysis more consistent.

## 2. Skill Categories

The skills in this project are grouped into the following categories:

| Category | Description |
|---|---|
| Programming | Languages used to write programs and process data |
| Database | Languages and systems used to store, query, and manage structured data |
| Data Analysis | Tools used to analyze and work with data |
| Data Visualization | Tools used to create reports, charts, and dashboards |
| Big Data / Streaming | Technologies used to process large datasets and streaming data |
| Data Engineering | Tools used to build and orchestrate data pipelines |
| Cloud | Cloud platforms used to host and manage data infrastructure |
| Data Warehousing | Platforms used to store and analyze large amounts of data |
| Infrastructure | Operating systems and technologies used to manage computing environments |

## 3. Standardized Skills

The initial V1 taxonomy contains 15 standardized skills.

| Skill | Category |
|---|---|
| Python | Programming |
| SQL | Database |
| PostgreSQL | Database |
| MySQL | Database |
| Excel | Data Analysis |
| Power BI | Data Visualization |
| Tableau | Data Visualization |
| Apache Spark | Big Data / Streaming |
| Apache Kafka | Big Data / Streaming |
| Apache Airflow | Data Engineering |
| dbt | Data Engineering |
| AWS | Cloud |
| Azure | Cloud |
| Snowflake | Data Warehousing |
| Linux | Infrastructure |

## 4. Keyword Variations

The following keywords and variations will be used to identify standardized skills in job descriptions.

| Standardized Skill | Keyword Variations |
|---|---|
| Python | python |
| SQL | sql |
| PostgreSQL | postgresql, postgres, postgre |
| MySQL | mysql, my sql |
| Excel | excel, microsoft excel |
| Power BI | power bi, powerbi, microsoft power bi |
| Tableau | tableau |
| Apache Spark | apache spark, spark, pyspark |
| Apache Kafka | kafka, kafka streams, kafka connect |
| Apache Airflow | apache airflow, airflow, airflow dags |
| dbt | dbt, data build tool |
| AWS | aws, amazon web services |
| Azure | azure, microsoft azure |
| Snowflake | snowflake, snowflake data warehouse |
| Linux | linux, linux operating system |

## 5. Matching Considerations

- Broad keywords can produce false positives because they may refer to multiple technologies or general concepts.
- Spelling variations and alternative names should be considered to avoid missing relevant skills due to differences in how job descriptions are written.
- Related technologies should not automatically be treated as the same skill.
- SQL and PostgreSQL must remain separate because SQL is a query language, whereas PostgreSQL is a relational database management system that uses SQL.
- Each keyword variation should map to one standardized skill name to maintain consistency during analysis.
- Keyword matching should account for capitalization and word boundaries wherever appropriate.

## 6. Scope and Limitations

- This is an initial V1 taxonomy containing 15 selected skills.
- The taxonomy can be expanded as more job descriptions are collected and analyzed.
- Keyword matching may not identify every skill because job descriptions can use unfamiliar abbreviations, synonyms, or context-dependent terminology.
- More advanced text-matching techniques may be considered in future versions.