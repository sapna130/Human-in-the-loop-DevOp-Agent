from github import Github

GITHUB_TOKEN = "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"

g= Github(GITHUB_TOKEN)

def get_repo_readme(repo_name):

    repo = g.get_repo(repo_name)

    file = repo.get_contents("README.md")

    content = file.decoded_content.decode()

    return content