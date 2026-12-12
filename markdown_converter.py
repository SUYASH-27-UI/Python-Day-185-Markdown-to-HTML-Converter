
import re
import html


def convert_markdown(text):
    lines = text.splitlines()
    result = []
    in_list = False

    for line in lines:
        line = line.strip()

        if not line:
            if in_list:
                result.append("</ul>")
                in_list = False
            continue

        if line.startswith("#"):
            if in_list:
                result.append("</ul>")
                in_list = False

            level = len(line) - len(line.lstrip("#"))

            if level <= 6 and line[level:level + 1] == " ":
                content = html.escape(line[level:].strip())
                content = format_inline(content)
                result.append(f"<h{level}>{content}</h{level}>")
                continue

        if line.startswith("- "):
            if not in_list:
                result.append("<ul>")
                in_list = True

            content = html.escape(line[2:])
            content = format_inline(content)
            result.append(f"<li>{content}</li>")
            continue

        if in_list:
            result.append("</ul>")
            in_list = False

        content = html.escape(line)
        content = format_inline(content)
        result.append(f"<p>{content}</p>")

    if in_list:
        result.append("</ul>")

    return "\n".join(result)


def format_inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text


def main():
    try:
        with open("notes.md", "r", encoding="utf-8") as file:
            markdown = file.read()

        body = convert_markdown(markdown)

        html_page = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Converted Markdown</title>
</head>
<body>
{body}
</body>
</html>"""

        with open("output.html", "w", encoding="utf-8") as file:
            file.write(html_page)

        print("Markdown converted successfully!")
        print("Output saved in output.html")

    except FileNotFoundError:
        print("Error: notes.md not found.")


if __name__ == "__main__":
    main()
