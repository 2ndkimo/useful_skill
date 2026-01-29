#!/usr/bin/env python3
import os
import argparse
from datetime import datetime
import re

# Configuration
BASE_NOTE_DIR = "/home/kimo/note"

def slugify(text):
    """
    Converts text to a filename-friendly slug.
    Ex: "NCU Definition" -> "NCU_Definition"
    """
    # Replace spaces with underscores
    slug = text.replace(" ", "_")
    # Remove non-alphanumeric chars (except underscores and hyphens)
    slug = re.sub(r'[^\w\-_]', '', slug)
    return slug

def update_project_index(project_dir, relative_path, summary):
    """
    Appends the new note to the _project_summary.md file's Note Index.
    """
    summary_file = os.path.join(project_dir, "_project_summary.md")
    
    # Create summary file if it doesn't exist
    if not os.path.exists(summary_file):
        project_name = os.path.basename(project_dir)
        with open(summary_file, "w") as f:
            f.write(f"# Project: {project_name}\n\n")
            f.write("## 1. High-Level Goals\n- [Auto-generated]\n\n")
            f.write("## 2. Key Terminology\n\n")
            f.write("## 3. Active Status\n\n")
            f.write("## 4. Note Index (Chronological)\n")
    
    # Append the link
    # We want to insert it at the end of the file, or under "Note Index" if we can find it.
    # For simplicity/robustness in this version, we just append to the end.
    
    entry = f"- [[{relative_path}]] : {summary}\n"
    
    with open(summary_file, "a") as f:
        f.write(entry)

def main():
    parser = argparse.ArgumentParser(description="Write a conversation note to a markdown file.")
    parser.add_argument("--project", default="00_Inbox", help="Project name (folder). Defaults to 00_Inbox.")
    parser.add_argument("--category", default="Logs", choices=["Resolutions", "Ideas", "Logs", "General"], help="Category folder.")
    parser.add_argument("--title", required=True, help="Short title for filename.")
    parser.add_argument("--summary", required=True, help="One-sentence summary for the index.")
    parser.add_argument("--content", required=True, help="Main markdown content of the note.")
    
    args = parser.parse_args()

    # handle escape sequences from command line
    summary_text = args.summary.replace(r'\n', '\n')
    content_text = args.content.replace(r'\n', '\n')

    # Prepare Paths
    project_slug = slugify(args.project)
    
    # Special case for Inbox: It doesn't need categories strictly, but we can respect them or flatten.
    # Logic: If Project is "00_Inbox", we usually just dump files there, but structure is fine too.
    # Let's keep the structure uniform: Projects/{Name}/{Category}
    # But if project is 00_Inbox, maybe just BASE/00_Inbox ?
    # User asked for: "00_Inbox which just a place for random things".
    
    if args.project == "00_Inbox":
        target_dir = os.path.join(BASE_NOTE_DIR, "00_Inbox")
        # For inbox, we might not use categories subfolders, just flat files.
        # But to keep code simple, let's use the category if provided, or just root of inbox.
        # Let's dump directly into 00_Inbox for simplicity unless category is explicit.
    else:
        target_dir = os.path.join(BASE_NOTE_DIR, "Projects", project_slug, args.category)

    if not os.path.exists(target_dir):
        os.makedirs(target_dir, exist_ok=True)

    # Filename: YYYY-MM-DD_Title.md
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    title_slug = slugify(args.title)
    filename = f"{date_str}_{title_slug}.md"
    filepath = os.path.join(target_dir, filename)

    # File Content
    full_content = f"""# Date: {now.strftime('%Y-%m-%d %H:%M:%S')}
# Title: {args.title}

## Summary
{summary_text}

## Details
{content_text}
"""

    with open(filepath, "w") as f:
        f.write(full_content)
    
    print(f"Saved note to: {filepath}")

    # Indexing (Only for proper projects, not necessarily Inbox)
    if args.project != "00_Inbox":
        project_root = os.path.join(BASE_NOTE_DIR, "Projects", project_slug)
        # Calculate relative path from project root to the file
        # target_dir is project_root/category
        # so relative is category/filename
        relative_path = os.path.join(args.category, filename)
        update_project_index(project_root, relative_path, summary_text)
        print(f"Updated index in: {os.path.join(project_root, '_project_summary.md')}")

if __name__ == "__main__":
    main()