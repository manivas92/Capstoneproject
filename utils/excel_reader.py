import openpyxl


def get_test_data():

    path = "testdata/testdata.xlsx"

    workbook = openpyxl.load_workbook(path)
    sheet = workbook.active

    data = []

    for row in sheet.iter_rows(min_row=2, values_only=True):
        data.append(row)

    return data