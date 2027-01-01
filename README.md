# IT Asset Management System

A command-line Python application for maintaining a small inventory of IT assets. Built as a practical Python fundamentals project with a networking and IT support focus.

## Features

- Add devices with a name, IP address, device type and status.
- Display and search inventory records by device name.
- Update an existing device's IP address, type or status.
- Delete devices by name.
- Generate a summary of total, online and offline devices.
- Save and reload inventory using a local JSON file.
- Handle non-numeric menu input and a missing inventory file.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Interactive menu and inventory operations |
| `devices.py` | Device class, information display and dictionary conversion |
| `storage.py` | JSON serialization and loading |
| `devices.json` | Sample inventory from manual testing |
| `.gitignore` | Python files excluded from version control |
| `.gitattributes` | Text-file normalization for Git |

## Getting started

Requires Python 3. No third-party packages are required.

Open a terminal in the project directory and run:

```bash
python main.py
```

The application reads `devices.json` from the current working directory. Run it from the project folder. Add, update or delete a device to save changes automatically. If the inventory file does not exist, the application starts with an empty list.

### Menu

```text
===== IT Asset Management System =====
1. Add device
2. View devices
3. Search device
4. Update device
5. Delete device
6. Generate report
7. Exit
```

## Concepts practiced

Object-oriented programming, classes and methods, lists, loops, conditions, modules, file handling, JSON and exception handling.

## Testing

The application was manually exercised for adding, viewing, searching, updating and deleting records, generating reports, rejecting non-numeric menu input, and reloading saved inventory after restart.

## Scope and current limitations

This is a learning project, not a production asset-management platform. Device statuses are entered manually; the program does not perform network discovery or live monitoring. IP addresses and statuses are not validated, duplicate device names are allowed, lookups require exact name matches, and malformed JSON is not handled. Use only fictional inventory data in a public repository; do not commit real infrastructure details or credentials.

## Author

Hussain Almanab — [GitHub](https://github.com/hussein-al-mansb)

## Learning Status

Python fundamentals completed.