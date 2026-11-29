# SWYNEX Python Automation Tool

A Python tool that automates file organization. It sorts the files in a folder into category folders (Images, Documents, Videos, Music, Code, Others) based on file type.

## How It Works
1. The tool reads every file in the chosen folder.
2. It checks the file extension and picks a category.
3. It creates the category folder if needed and moves the file into it.
4. It prints each move and the total number of files organized.

## How to Run
1. Install Python 3
2. Download or clone this repository
3. Run: python organizer.py
4. Choose 1 to try it on demo files, or 2 to organize your own folder (enter its path)

Note: option 2 moves real files, so try it on a test folder first.

## Features
- Automatic file sorting by extension
- Demo mode that creates sample files
- Error handling for missing folders and permission problems

## Learnings
Learned how to automate a repetitive task with Python using the os and shutil modules, functions and exception handling.
