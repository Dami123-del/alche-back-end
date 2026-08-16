#!/usr/bin/python3
"""Module that gathers data from an API for a given employee ID.

This script exports the TODO list progress of an employee to a
JSON file, using a REST API (https://jsonplaceholder.typicode.com).
"""
import json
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

    tasks_list = [
        {
            "task": task.get("title"),
            "completed": task.get("completed"),
            "username": employee_username
        }
        for task in todos_data
    ]

    json_filename = "{}.json".format(employee_id)
    json_data = {str(employee_id): tasks_list}

    with open(json_filename, "w") as json_file:
        json.dump(json_data, json_file)
