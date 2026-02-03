
import sys
import os

print(f"Python executable: {sys.executable}")
print(f"Path: {sys.path}")

try:
    import duckduckgo_search
    print(f"duckduckgo_search version: {duckduckgo_search.__version__}")
    print(f"duckduckgo_search file: {duckduckgo_search.__file__}")
except ImportError as e:
    print(f"Failed to import duckduckgo_search: {e}")

try:
    import ddgs
    print("Successfully imported ddgs")
    print(f"ddgs file: {ddgs.__file__}")
except ImportError as e:
    print(f"Failed to import ddgs: {e}")

try:
    from ddgs import DDGS
    print("Successfully imported DDGS from ddgs")
except ImportError as e:
    print(f"Failed to import DDGS from ddgs: {e}")
