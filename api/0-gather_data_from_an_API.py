#!/usr/bin/python3
"""Module that gathers data from an API for a given employee ID.

This script displays the TODO list progress of an employee,
using a REST API (https://jsonplaceholder.typicode.com).
"""
import requests
import sys


if __name__ == "__main__":
    employee_id = int(sys.argv[1])

    base_url = "https://jsonplaceholder.typicode.com"
    user_url = "{}/users/{}".format(base_url, employee_id)
    todos_url = "{}/todos".format(base_url)

    user_data = requests.get(user_url).json()
    employee_name = user_data.get("name")

    todos_data = requests.get(todos_url, params={
        "userId": employee_id}).json()

    total_tasks = len(todos_data)
    done_tasks = [task for task in todos_data if task.get("completed")]
    number_of_done_tasks = len(done_tasks)

    print("Employee {} is done with tasks({}/{}):".format(
        employee_name, number_of_done_tasks, total_tasks))

    for task in done_tasks:
        print("\t {}".format(task.get("title")))
