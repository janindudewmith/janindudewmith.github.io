"""Build the static portfolio from its shared layout and editable page fragments."""
from html import escape
import json
from pathlib import Path
import re
from string import Template

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
LAYOUT = Template((CONTENT / "layout.html").read_text(encoding="utf-8"))
PAGES = {
    "about": ("About Me", "Academic background and research interests in wireless communications, Open RAN and network security."),
    "publications": ("Publications", "Publications, author contributions and public research resources."),
    "experience": ("Experience", "Engineering education, university teaching and industrial appointments."),
    "projects": ("Projects", "Research and engineering projects in mobile networks, telemetry, automation and software."),
    "achievements": ("Achievements", "National selection for Huawei Seeds for the Future."),
    "credentials": ("Credentials", "Course completions and professional training in networking, security, cloud and signal processing."),
    "activities": ("Activities", "Engineering outreach, IEEE volunteering and community mathematics education."),
    "cv": ("CV", "Read or download Janindu Dewmith's academic curriculum vitae."),
}


def route(key):
    return "/" if key == "about" else f"/{key}/"


def render(key, title, description, body):
    links = []
    for section, (label, _) in PAGES.items():
        active = ""
        if key == section:
            active = ' aria-current="page"'
        elif key.startswith(section + "/"):
            active = ' aria-current="location"'
        links.append(f'<a href="{route(section)}"{active}>{label}</a>')
    path = route(key)
    page = LAYOUT.substitute(title=escape(title), description=escape(description),
                             route=path, navigation="\n".join(links),
                             body=f"<h1>{escape(title)}</h1>\n{body}")
    output = ROOT / path.strip("/") / "index.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(page, encoding="utf-8")


def project_catalogue():
    entries = json.loads((CONTENT / "projects.json").read_text(encoding="utf-8"))
    articles = []
    counts = {"All": len(entries)}
    for item in entries:
        key = "projects/" + item["slug"]
        text = (CONTENT / f"{key}.html").read_text(encoding="utf-8")
        intro = text.split("<h2>", 1)[0]
        category = item["category"]
        group = category if "Research" in category else "Engineering Projects"
        counts[group] = counts.get(group, 0) + 1
        meta = f'<p class="meta"><em>{category} | {item["date"]}</em></p>'
        github = f'<a href="{item["repo"]}">GitHub</a>' if item["repo"] else ""
        actions = f'<div class="actions"><a href="{route(key)}">Details</a>{github}</div>'
        title = escape(item["title"])
        articles.append(f'<article class="project" data-category="{group}"><h2><a href="{route(key)}">{title}</a></h2>{meta}{intro}{actions}</article>')
        resources = f'<div class="actions"><a href="/projects/">All projects</a>{github}</div>'
        render(key, item["title"], re.sub("<[^>]+>", "", text.split("</p>")[0]), meta + text + resources)
    buttons = []
    for label, count in counts.items():
        pressed = str(label == "All").lower()
        buttons.append(f'<button type="button" data-filter="{label}" aria-pressed="{pressed}">{label} ({count})</button>')
    return ('<div hidden class="filters" role="group" aria-label="Filter projects">'
            + "".join(buttons) + '</div><p class="counts" role="status"></p>' + "\n".join(articles))


for key, (label, description) in PAGES.items():
    if key == "projects":
        body = project_catalogue()
    else:
        body = (CONTENT / f"{key}.html").read_text(encoding="utf-8")
    if key == "publications":
        body = body.replace("$count", str(len(re.findall(r"<li>\s*<article>", body))))
    render(key, "Curriculum Vitae" if key == "cv" else label, description, body)
