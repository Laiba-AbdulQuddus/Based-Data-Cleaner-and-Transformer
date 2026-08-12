import csv
import config
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
path = "data/raw_input.csv"

try:
    with open(path, "r") as file:
        reader = csv.DictReader(file, delimiter=",")
        rows = list(reader)

        def quality_check():

            with open("output/quality_report.txt" , 'w') as f:

                f.write("\n======== Pre-Cleaning Quality Report ========\n\n")
                total_rows = len(rows)
                f.write(f"Total Rows: {total_rows}\n")

                f.write("\n------ Null count per column ------\n")
                counter_null = {}
                for row in rows:
                    for key, value in row.items():
                        if key not in counter_null:
                            counter_null[key] = 0
                        if value == "":
                            counter_null[key] += 1
                for key, value in counter_null.items():
                    f.write(f"{key} : {value}\n")

                f.write("\n------ Duplicate row count ------\n")
                counter_dup = []
                counter = 0
                for row in rows:
                    if row not in counter_dup:
                        counter_dup.append(row)
                    else:
                        counter += 1
                f.write(f"Duplicate Rows: {counter}\n")

                f.write("\n------ Unique value count per categorical column ------\n")
                unique_values = {"category" : 0, "region" : 0, "status" : 0}
                category_uniq = []
                region_uniq = []
                status_uniq = []
                for row in rows:
                    categ = row["category"].title().strip()
                    reg = row["region"].title().strip()
                    stat = row["status"].title().strip()
                    if categ == "":
                        continue
                    if categ not in category_uniq:
                        category_uniq.append(categ)
                    if reg == "":
                        continue
                    if reg not in region_uniq:
                        region_uniq.append(reg)
                    if stat == "":
                        continue
                    if stat not in status_uniq:
                        status_uniq.append(stat)
                unique_values["category"] = len(category_uniq)
                unique_values["region"] = len(region_uniq)
                unique_values["status"] = len(status_uniq)
                for key, value in unique_values.items():
                    f.write(f"{key} : {value}\n")


        def handle_nulls():
            for row in rows:
                for key, value in row.items():
                    if config.type_map[key] == "int" or config.type_map[key] == "float":
                        if value == "":
                            row[key] = config.null_handle["numeric"]
                    elif config.type_map[key] == "str":
                        if value == "":
                            row[key] = config.null_handle["categorical"]

        def remove_duplicate_rows():
            global rows
            unique_rows = []
            for row in rows:
                if row not in unique_rows:
                    unique_rows.append(row)
            rows = unique_rows

        def standardize_strings():
            for row in rows:
                for key, value in row.items():
                    if config.type_map[key] == "str":
                        value = value.strip().title()
                    row[key] = value

        def convert_types():
            for row in rows:
                for key, value in row.items():
                    if config.type_map[key] == "int":
                        value = int(value)
                    elif config.type_map[key] == "float":
                        value = float(value.replace(",", ""))
                    elif config.type_map[key] == "str":
                        value = str(value)
                    row[key] = value

        def standardized_date():
            formats = [
                "%Y-%m-%d",
                "%Y/%m/%d",
                "%d-%m-%Y",
                "%d/%m/%Y",
                "%b %d %Y",
                "%B %d %Y",
            ]
            for row in rows:
                for key, value in list(row.items()):
                    if config.type_map[key] == "date":
                        for fmt in formats:
                            try:
                                row["processed_timestamp"] = datetime.strptime(
                                    value.strip(), fmt
                                ).strftime("%Y-%m-%d")
                                break
                            except ValueError:
                                pass

    logging.info("Running quality check")
    quality_check()

    logging.info("Starting null handling")
    handle_nulls()

    logging.info("Removing duplicate rows")
    remove_duplicate_rows()

    logging.info("Standardizing string columns")
    standardize_strings()

    logging.info("Converting data types")
    convert_types()

    logging.info("Standardizing dates")
    standardized_date()

    #results to output files

    with open("output/output_clean.csv", 'w', newline="") as f:
            fieldnames = [
                "record_id",
                "event_date",
                "category",
                "region",
                "sales_amount",
                "quantity",
                "status",
                "processed_timestamp"
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for row in rows:
                writer.writerow(row)

except FileNotFoundError:
    print("File does not exist")
