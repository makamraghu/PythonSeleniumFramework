import json

test_data_Path = "../TestData/Test.json"
with open(test_data_Path) as file:
    test_data = json.load(file)
    test_list = test_data["SanityTestData"]

