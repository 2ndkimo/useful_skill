---
name: conversation-scribe
description: Captures and saves conversation summaries and notes. Use when the user says "take note", "summarize this", "save this conversation", or implies they want a record of the current interaction saved to a file.
---

# Conversation Scribe

This skill allows you to summarize the current conversation context and save it as a markdown note.

## Workflow

1.  **Analyze Context**: Review the recent conversation history to generate a concise but comprehensive summary.
2.  **Identify User Notes**: Check if the user provided specific points to include (e.g., "Take a note that I need to buy milk").
3.  **Make directory**: Make folder at /home/kimo/note/. Name with the topic of the conversation. 
4.  **Create a note file**: Create a markdown file and write the note in markdown format. The markdown file name as the time of the conversation [YY-MM-DD-hh-mm-ss.md].

## Guidelines

-   **Summary Quality**: Focus on decisions made, facts established, and pending action items.
-   **Formatting**: Pass the notes as a single string. If there are multiple points, separate them with newlines or represent them as a markdown list in the string.
-   **Structure of the note directory**: The note should be store at /home/kimo/note/[conversation_topic].
