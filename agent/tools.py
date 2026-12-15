"""
tools.py - All tool implementations for the Wiki-LLM agent.
The agent can read/write wiki files, list notes, execute Python code, and search.
"""

import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
WIKI_DIR = BASE_DIR / "wiki"
RAW_DIR = BASE_DIR / "raw"
CLIPPINGS_DIR = BASE_DIR / "Clippings"
SKILL_DIR = BASE_DIR / "Skills"

for _d in (WIKI_DIR, RAW_DIR, CLIPPINGS_DIR, SKILL_DIR):
    _d.mkdir(exist_ok=True)


# ─────────────────────────────────────────────
# Shared File Helpers
# ─────────────────────────────────────────────
def _safe_resolve(base_dir: Path, filename: str) -> Path | None:
    """Resolve filename inside base_dir, preventing path traversal."""
    try:
        base_resolved = base_dir.resolve()
        target = (base_resolved / filename).resolve()
        if target.is_relative_to(base_resolved):
            return target
    except (ValueError, OSError):
        pass
    return None


def _list_dir_files(directory: Path, pattern: str = "**/*") -> dict:
    """List all matching files in directory with size and modified timestamp."""
    directory.mkdir(exist_ok=True)
    result = []
    for f in sorted(directory.glob(pattern)):
        if not f.is_file():
            continue
        stat = f.stat()
        result.append({
            "name": f.relative_to(directory).as_posix(),
            "size_bytes": stat.st_size,
            "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
        })
    return {"files": result, "count": len(result)}


def _read_dir_file(directory: Path, filename: str, label: str) -> dict:
    """Safely read a UTF-8 text file relative to directory."""
    path = _safe_resolve(directory, filename)
    if path is None:
        return {"error": f"Invalid file path '{filename}'."}
    if not path.is_file():
        return {"error": f"File '{filename}' not found in {label}."}
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
        return {
            "filename": path.relative_to(directory.resolve()).as_posix(),
            "content": content,
            "lines": len(content.splitlines()),
        }
    except Exception as e:
        return {"error": str(e)}


def _search_dir_files(
    directory: Path,
    query: str,
    pattern: str = "**/*.md",
    max_matches_per_file: int = 15,
    max_files: int = 20,
) -> dict:
    """Case-insensitive substring search across files in directory."""
    directory.mkdir(exist_ok=True)
    query_lower = query.lower()
    results = []
    for path in sorted(directory.glob(pattern)):
        if not path.is_file():
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        matches = []
        for i, line in enumerate(content.splitlines(), 1):
            if query_lower in line.lower():
                matches.append({"line": i, "text": line.strip()[:240]})
                if len(matches) >= max_matches_per_file:
                    break
        if matches:
            results.append({
                "file": path.relative_to(directory).as_posix(),
                "matches": matches,
            })
            if len(results) >= max_files:
                break
    return {"query": query, "results": results, "total_files_matched": len(results)}


def _extract_wiki_meta(content: str, max_len: int = 150) -> tuple[str, list[str]]:
    """Extract a plain-text preview and tag list from markdown content."""
    tags: list[str] = []
    tag_match = re.search(r"Tags?:\s*([^\n]+)", content, re.IGNORECASE)
    if tag_match:
        tags = [
            re.sub(r"[\[\]*#]", "", t).strip()
            for t in re.split(r"[,|;]", tag_match.group(1))
        ]
        tags = [t for t in tags if t][:4]
    else:
        h1 = re.search(r"^#\s+(.+)", content, re.MULTILINE)
        if h1:
            tags = [" ".join(h1.group(1).split()[:2])]

    clean = re.sub(r"^#{1,6}\s+.*$", "", content, flags=re.MULTILINE)
    clean = re.sub(r"\*\*|__|~~|`", "", clean)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = re.sub(r"\[\[([^\]]+)\]\]", r"\1", clean).strip()
    lines = [ln.strip() for ln in clean.splitlines() if len(ln.strip()) > 10]
    preview = " ".join(lines[:5]).strip()
    if len(preview) > max_len:
        preview = preview[:max_len] + "…"
    return preview, tags


# ─────────────────────────────────────────────
# Raw Files Tools
# ─────────────────────────────────────────────
def list_raw_files() -> dict:
    """List all raw files in the raw directory."""
    return _list_dir_files(RAW_DIR, "**/*")


def read_raw_file(filename: str) -> dict:
    """Read the content of a raw file by name (relative to raw/)."""
    return _read_dir_file(RAW_DIR, filename, "raw")


# ─────────────────────────────────────────────
# Wiki Tools
# ─────────────────────────────────────────────
def list_wiki_files(include_meta: bool = False) -> dict:
    """List all markdown files in the wiki directory."""
    listing = _list_dir_files(WIKI_DIR, "**/*.md")
    if include_meta:
        for item in listing["files"]:
            path = WIKI_DIR / item["name"]
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
                preview, tags = _extract_wiki_meta(content)
                item["preview"] = preview
                item["tags"] = tags
            except OSError:
                item["preview"] = ""
                item["tags"] = []
    return listing


def read_wiki_file(filename: str) -> dict:
    """Read the content of a wiki file by name (relative to wiki/)."""
    return _read_dir_file(WIKI_DIR, filename, "wiki")


def write_wiki_file(filename: str, content: str) -> dict:
    """Write or overwrite a markdown file in the wiki directory."""
    if not filename.endswith(".md"):
        filename += ".md"
    filename = Path(filename).name
    path = WIKI_DIR / filename
    try:
        path.write_text(content, encoding="utf-8")
        return {"success": True, "filename": filename, "bytes_written": len(content.encode("utf-8"))}
    except Exception as e:
        return {"error": str(e)}


def append_wiki_file(filename: str, content: str) -> dict:
    """Append content to an existing wiki file (creates it if missing)."""
    if not filename.endswith(".md"):
        filename += ".md"
    filename = Path(filename).name
    path = WIKI_DIR / filename
    try:
        existing = path.read_text(encoding="utf-8") if path.exists() else ""
        new_content = f"{existing}\n{content}" if existing else content
        path.write_text(new_content, encoding="utf-8")
        return {"success": True, "filename": filename, "total_lines": len(new_content.splitlines())}
    except Exception as e:
        return {"error": str(e)}


def search_wiki(query: str) -> dict:
    """Search all wiki files for a keyword or phrase (case-insensitive)."""
    return _search_dir_files(WIKI_DIR, query, "**/*.md")


def delete_wiki_file(filename: str) -> dict:
    """Delete a wiki file by name."""
    filename = Path(filename).name
    path = WIKI_DIR / filename
    if not path.is_file():
        return {"error": f"File '{filename}' not found."}
    path.unlink()
    return {"success": True, "deleted": filename}


# ─────────────────────────────────────────────
# Clippings & Skills Tools
# ─────────────────────────────────────────────
def list_clippings() -> dict:
    """List all clipping files in the clippings directory."""
    return _list_dir_files(CLIPPINGS_DIR, "**/*.md")


def read_clipping_file(filename: str) -> dict:
    """Read the content of a clipping file."""
    return _read_dir_file(CLIPPINGS_DIR, filename, "Clippings")


def search_clippings(query: str) -> dict:
    """Search all clipping files for a keyword or phrase (case-insensitive)."""
    return _search_dir_files(CLIPPINGS_DIR, query, "**/*.md")


def list_skills() -> dict:
    """List all skill files in the skills directory."""
    return _list_dir_files(SKILL_DIR, "**/*")


def read_skill_file(filename: str) -> dict:
    """Read the content of a skill file."""
    return _read_dir_file(SKILL_DIR, filename, "Skills")


def search_skills(query: str) -> dict:
    """Search all skill files for a keyword or phrase (case-insensitive)."""
    return _search_dir_files(SKILL_DIR, query, "**/*")


# ─────────────────────────────────────────────
# Execution & Search Tools
# ─────────────────────────────────────────────
def execute_python(code: str) -> dict:
    """Execute a Python code snippet and return stdout/stderr. Timeout: 15s."""
    try:
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=15,
        )
        return {
            "stdout": result.stdout[:4000],
            "stderr": result.stderr[:2000],
            "returncode": result.returncode,
        }
    except subprocess.TimeoutExpired:
        return {"error": "Code execution timed out (15s limit)."}
    except Exception as e:
        return {"error": str(e)}


def google_search(query: str) -> dict:
    """Perform a Google web search and return the top results."""
    api_key = os.getenv("SERPAPI_KEY")
    if not api_key:
        return {"error": "SERPAPI_KEY environment variable is not set."}
    try:
        import serpapi
    except ImportError:
        return {"error": "serpapi package is not installed."}

    try:
        client = serpapi.Client(api_key=api_key)
        raw_results = client.search(q=query, engine="google")
        organic = raw_results.get("organic_results", [])[:5]
        compact = [
            {
                "title": r.get("title", ""),
                "link": r.get("link", ""),
                "snippet": r.get("snippet", ""),
            }
            for r in organic
        ]
        return {"results": compact}
    except Exception as e:
        return {"error": str(e or "Unknown error during search")}


def list_tools() -> dict:
    """Return a list of all available tools."""
    return {"tools": list(TOOL_MAP.keys())}


# ─────────────────────────────────────────────
# Gemini function declarations (tool schemas)
# ─────────────────────────────────────────────
TOOL_DECLARATIONS = [
    {
        "name": "list_raw_files",
        "description": "List all files in the raw directory.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "name": "read_raw_file",
        "description": "Read the content of a file in the raw directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "The filename (e.g. 'source.txt') relative to raw/.",
                }
            },
            "required": ["filename"],
        },
    },
    {
        "name": "list_wiki_files",
        "description": "List all markdown note files in the wiki knowledge base.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "name": "read_wiki_file",
        "description": "Read the full content of a specific wiki note file.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "The markdown filename (e.g. 'transformers.md') relative to the wiki directory.",
                }
            },
            "required": ["filename"],
        },
    },
    {
        "name": "write_wiki_file",
        "description": "Create or overwrite a markdown note in the wiki. Use this to save research, summaries, or findings.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "The filename to write (e.g. 'transformers.md').",
                },
                "content": {
                    "type": "string",
                    "description": "The full markdown content to write into the file.",
                },
            },
            "required": ["filename", "content"],
        },
    },
    {
        "name": "append_wiki_file",
        "description": "Append new content to an existing wiki note (e.g. add new findings to an existing topic).",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {"type": "string"},
                "content": {"type": "string"},
            },
            "required": ["filename", "content"],
        },
    },
    {
        "name": "search_wiki",
        "description": "Search the wiki knowledge base for a keyword or phrase across all notes.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search term or phrase to look for.",
                }
            },
            "required": ["query"],
        },
    },
    {
        "name": "execute_python",
        "description": "Execute a Python code snippet and return the output. Use for calculations, data processing, or verification.",
        "parameters": {
            "type": "object",
            "properties": {
                "code": {
                    "type": "string",
                    "description": "Valid Python code to execute.",
                }
            },
            "required": ["code"],
        },
    },
    {
        "name": "delete_wiki_file",
        "description": "Delete a wiki note file that is no longer needed.",
        "parameters": {
            "type": "object",
            "properties": {"filename": {"type": "string"}},
            "required": ["filename"],
        },
    },
    {
        "name": "google_search",
        "description": "Perform a Google web search and return the top results.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query.",
                }
            },
            "required": ["query"],
        },
    },
    {
        "name": "list_tools",
        "description": "List all available tools.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "name": "list_clippings",
        "description": "List all clipping files in the clippings directory.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "name": "search_clippings",
        "description": "Search all clipping files for a keyword or phrase (case-insensitive).",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query.",
                }
            },
            "required": ["query"],
        },
    },
    {
        "name": "read_clipping_file",
        "description": "Read the content of a clipping file.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "The filename of the clipping to read.",
                }
            },
            "required": ["filename"],
        },
    },
    {
        "name": "list_skills",
        "description": "List all skill files in the skills directory.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "name": "search_skills",
        "description": "Search all skill files for a keyword or phrase (case-insensitive).",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query.",
                }
            },
            "required": ["query"],
        },
    },
    {
        "name": "read_skill_file",
        "description": "Read the content of a skill file.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "The filename of the skill to read.",
                }
            },
            "required": ["filename"],
        },
    },
]


# Dispatcher
TOOL_MAP = {
    "list_raw_files": lambda args: list_raw_files(),
    "read_raw_file": lambda args: read_raw_file(args["filename"]),
    "list_wiki_files": lambda args: list_wiki_files(),
    "read_wiki_file": lambda args: read_wiki_file(args["filename"]),
    "write_wiki_file": lambda args: write_wiki_file(args["filename"], args["content"]),
    "append_wiki_file": lambda args: append_wiki_file(args["filename"], args["content"]),
    "search_wiki": lambda args: search_wiki(args["query"]),
    "execute_python": lambda args: execute_python(args["code"]),
    "delete_wiki_file": lambda args: delete_wiki_file(args["filename"]),
    "google_search": lambda args: google_search(args["query"]),
    "list_tools": lambda args: list_tools(),
    "list_clippings": lambda args: list_clippings(),
    "search_clippings": lambda args: search_clippings(args["query"]),
    "read_clipping_file": lambda args: read_clipping_file(args["filename"]),
    "list_skills": lambda args: list_skills(),
    "search_skills": lambda args: search_skills(args["query"]),
    "read_skill_file": lambda args: read_skill_file(args["filename"]),
}


def dispatch_tool(name: str, args: dict) -> dict:
    """Execute a registered tool safely by name with keyword arguments."""
    handler = TOOL_MAP.get(name)
    if handler is None:
        return {"error": f"Unknown tool: {name}"}
    try:
        return handler(args)
    except KeyError as e:
        return {"error": f"Missing required argument {e} for tool '{name}'."}
    except Exception as e:
        return {"error": f"Tool '{name}' failed: {e}"}
