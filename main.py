from typing import Any
import github_mcp
from dotenv import load_dotenv



def main():
    load_dotenv()
    github_mcp.run()

if __name__ == "__main__":
    main()
