
from InquirerPy import inquirer

def get_project_info():
    project = {}

    project["title"] = inquirer.text(
        message="Project Title:"
    ).execute()

    project["description"] = inquirer.text(
        message="Project Description:"
    ).execute()

    project["installation"] = inquirer.text(
        message="Installation Instructions:"
    ).execute()

    project["usage"] = inquirer.text(
        message="Usage Information:"
    ).execute()

    project["license"] = inquirer.select(
        message="Select a License:",
        choices=[
            "MIT",
            "Apache 2.0",
            "GPL v3",
            "BSD 3-Clause",
            "None"
        ]
    ).execute()

    project["author"] = inquirer.text(
        message="Author Name:"
    ).execute()

    project["contact"] = inquirer.text(
        message="Contact Information:"
    ).execute()

    return project