# Write your csv to json transformation code here 
import csv

# from my previous lab 
def csv_to_json(csv_file_path):
    with open(csv_file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        data = list(csv.DictReader(csvfile))
    return data