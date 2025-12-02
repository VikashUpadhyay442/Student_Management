# STUDENT MANAGEMENT SYSTEM

It is a project i took as a challenge to practice using CRUD with python with the help of json. It contains Creating a json file database, reading that database, updating the database,and deleting the data from it. YOu can also sort the data you want to display or search the data.you can run it yourself or see IMG.

## Screenshot
<p align="center">
<img src="img/1.png" width="45%">
<img src="img/7.png" width="45%">
<img src="img/6.png" width="45%">
<img src="img/8.png" width="45%">
</p>

## Table Of Contents
- [Overview](#overview)
- [Features](#features)
- [My Process](#my-process)
  - [Library Used](#library-used)
  - [What I Learned](#what-i-learned)
  - [Working Design](#working-design)
- [How To Run](#how-to-run)
- [Author](#author)



## Overview
This is a simple command-line Student Management system, i created it as a fun project to learn more about CRUD and json file.

# Features
- Uses file handling so data is saved outside the code in json file.
- Asks user what to do at the menu, depending on that rest of operation are performed.
- It can Create, read, update, delete, search and sort the data.
- It also gives out table for for the output when required.
- It can give a summery report containing many metrics for the summery of the data.
- If json file is corrupted or empty it starts to work with an empty json.
- Uses Command-line so is cross platformed.

## My Process

This project is a fun project i took to practice json file handling with load and dump. I worked to create data, read date, update data and delete data all directly in json. I also learned to work on data, where there can be multiple options, like you can sort in multiple ways, but it depends on what user wants.

### Library Used

- **Python 3**: The core programming language used is Python 3.
- **'Colorama'**: This is a third party library which i used to add colored text directly in CLI to make it much more attractive.
- **json**: In Built library to work with json file format. it is used to get and update the data.

### What I Learned

I learned multiple things during this project, major ones are:
- Working with json and how to load and dump data.
- Handling error from json if file corrupted.
- Working with multiple options and using them based on user input.

### Working Design
The working Design and calling of each file is:
1. You run 'main' file and it takes you to 'functions' file to ask for code.
2. Depending on what you choose you might have to choose multiple code as there are option within those too.
3. You choose code it asks you for details via 'functions' only.
4. Now it takes you to 'database', which in-turn calls 'json' file for load and dump.
5. The Database class work thing around and gives data back to 'main'.
6. Main beatify it and prints it into your Command-line.


## How To Run

1. Ensure You have python 3 and 'Colorama' library for colored CLI with "pip install colorama".(If you do not want to install Colorama just comment out top 10 lines from funciton.)
2. Run the script directly in Command-line using "main.py".

## Author
- Github - [Vikash Upadhyay](https://github.com/VikashUpadhyay442)