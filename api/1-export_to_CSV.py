#!/usr/bin/python3
"""Module that gathers data from an API for a given employee ID.

This script exports the TODO list progress of an employee to a
CSV file, using a REST API (https://jsonplaceholder.typicode.com).
"""
import csv
import requests
import sys


if __name__ == "__main__":
    employee_id = int(sys.argv[1])

    base_url = "https://jsonplaceholder.typicode.com"
    user_url = "{}/users/{}".format(base_url, employee_id)
    todos_url = "{}/todos".format(base_url)

    user_data = requests.get(user_url).json()
    employee_username = user_data.get("username")

    todos_data = requests.get(todos_url, params={
        "userId": employee_id}).json()

    csv_filename = "{}.csv".format(employee_id)

    with open(csv_filename, "w", newline="") as csv_file:
        writer = csv.writer(csv_file, quoting=csv.QUOTE_ALL)
        for task in todos_data:
            writer.writerow([
                employee_id,
                employee_username,
                task.get("completed"),
                task.get("title")
            ])
