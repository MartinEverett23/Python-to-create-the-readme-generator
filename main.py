
from information_for_readme import get_project_info
from readme_generator import ReadmeGenerator


def main():
    project_info = get_project_info()

    generator = ReadmeGenerator(project_info)
    generator.create_readme()

    print("\nREADME.md has been created successfully!")


if __name__ == "__main__":
    main()