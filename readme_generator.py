
class ReadmeGenerator:
    def __init__(self, project):
        self.project = project

    def create_readme(self):
        content = f"""# {self.project['title']}

{self.project['description']}

{self.project['installation']}

{self.project['usage']}

{self.project['license']} License.

{self.project['author']}

{self.project['contact']}
"""

        with open("README.md", "w", encoding="utf-8") as file:
            file.write(content)