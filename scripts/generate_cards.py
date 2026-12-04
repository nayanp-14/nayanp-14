# 4. TECH STACK CARD
stack_rows = [
    ("CLOUD &amp; OS", ["AWS", "Amazon EC2", "Linux", "Ubuntu", "SSH", "Server Admin"]),
    ("CI/CD &amp; BUILD", ["Jenkins", "Declarative Pipelines", "Maven", "Build Automation", "CI/CD"]),
    ("CONTAINERS &amp; VCS", ["Docker", "Git", "GitHub", "GitHub Actions", "Version Control"]),
    ("LANGUAGES", ["Java", "Python", "Bash / Shell", "SQL"]),
    ("DATABASES", ["MySQL", "Relational Modeling", "Querying"]),
    ("WORKFLOWS", ["Repo Integration", "Build Verification", "Infrastructure Practice"]),
]

rows_svg = ""
for idx, (cat, pills) in enumerate(stack_rows):
    y = 85 + idx * 54
    text_y = y + 21
    rows_svg += f'<text x="36" y="{text_y}" fill="#2563EB" font-family="monospace" font-size="13" font-weight="700" letter-spacing="1">{cat}</text>\n'
    x_cursor = 245
    for pill in pills:
        w = max(84, len(pill) * 9 + 28)
        cx = int(x_cursor + w / 2)
        rows_svg += f'<rect x="{x_cursor}" y="{y}" width="{w}" height="32" rx="7" fill="#0B1324" stroke="#1E293B"/>\n'
        rows_svg += f'<text x="{cx}" y="{text_y}" text-anchor="middle" fill="#E2E8F0" font-family="sans-serif" font-size="13" font-weight="600">{pill}</text>\n'
        x_cursor += w + 12

write_svg(
    "stack.svg",
    f"""<svg width="1200" height="430" viewBox="0 0 1200 430" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="430" rx="14" fill="#060D1A" stroke="#1E293B"/>
  <text x="36" y="46" fill="#FFFFFF" font-family="sans-serif" font-size="24" font-weight="800" letter-spacing="1.5">STACK</text>
  <line x1="112" y1="38" x2="155" y2="38" stroke="#2563EB" stroke-width="3"/>
  {rows_svg}
</svg>""",
)
```[cite: 4]

If you view `assets/stack.svg` directly in your browser or GitHub repo and still see no text, let me know what appears when you open `assets/stack.svg` as raw code.
