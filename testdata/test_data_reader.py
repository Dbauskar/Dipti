import json
from pathlib import Path


TESTDATA_DIR = Path(__file__).resolve().parent


class TestDataReader:

    @staticmethod
    def read_json(file_name):

        file_path = TESTDATA_DIR / file_name

        if not file_path.is_file():

            raise FileNotFoundError(
                f"Test data file not found: {file_path}"
            )

        try:

            with file_path.open(
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)

        except json.JSONDecodeError as error:

            raise ValueError(
                f"Invalid JSON file: {file_path}"
            ) from error
            
    @staticmethod
    def read_excel(file_name, sheet_name):

        from openpyxl import load_workbook

        file_path = TESTDATA_DIR / file_name

        if not file_path.is_file():

            raise FileNotFoundError(
                f"Excel file not found: {file_path}"
            )

        workbook = load_workbook(
            file_path,
            read_only=True,
            data_only=True
        )

        try:

            if sheet_name not in workbook.sheetnames:

                raise ValueError(
                    f"Worksheet not found: {sheet_name}"
                )

            sheet = workbook[sheet_name]

            rows = sheet.iter_rows(values_only=True)

            headers = next(rows, None)

            if not headers:

                return []

            headers = [
                str(header).strip() if header is not None else ""
                for header in headers
            ]

            if any(not header for header in headers):

                raise ValueError(
                    "Excel contains an empty column header"
                )

            if len(headers) != len(set(headers)):

                raise ValueError(
                    "Excel contains duplicate column headers"
                )

            test_data = []

            for row in rows:

                if all(value is None for value in row):
                    continue

                test_data.append(
                    dict(zip(headers, row))
                )

            return test_data

        finally:

            workbook.close()