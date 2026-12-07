"""House-style icons for the htsecurity CLI tools: ink tile, signal-yellow line art (24-unit grid)."""
from pathlib import Path

SIGNAL, INK, EDGE = "#FFC21A", "#0E1B3D", "#2C3D70"
OUT = Path(__file__).parent.parent / "assets/icons"

SHIELD = "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"

ICONS = {
    "llm-web-guard": (
        f'<path d="{SHIELD}"/>'
        '<path d="M12 7.6l1.05 2.85 2.85 1.05-2.85 1.05L12 15.4l-1.05-2.85-2.85-1.05 2.85-1.05z" fill="currentColor" stroke-width="1"/>',
        "",
    ),
    "header-replay": (
        '<rect x="2" y="4" width="20" height="16" rx="2.5"/><path d="M2 8.5h20"/>'
        '<path d="M8.6 14.2a3.6 3.6 0 1 0 1.05-2.55L8.4 12.9"/><path d="M8.4 10.6v2.3h2.3"/>',
        "",
    ),
    "ipp-doctor": (
        '<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/>'
        '<path d="M6 9V3h12v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>',
        "check",
    ),
    "cups-support-bundle": (
        '<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"/>'
        '<path d="M12 22V12"/><path d="M3.3 7 12 12l8.7-5"/>',
        "lock",
    ),
}

BADGES = {
    "check": f'<circle cx="398" cy="114" r="62" fill="{SIGNAL}"/>'
    f'<path d="M370 115l19 19 37-40" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>',
    "lock": f'<circle cx="398" cy="114" r="62" fill="{SIGNAL}"/>'
    f'<rect x="372" y="112" width="52" height="38" rx="7" fill="{INK}"/>'
    f'<path d="M383 112v-12a15 15 0 0 1 30 0v12" fill="none" stroke="{INK}" stroke-width="10"/>',
}


def icon_svg(body: str, badge: str) -> str:
    scale = 12.6
    offset = (512 - 24 * scale) / 2
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">'
        f'<rect width="512" height="512" rx="116" fill="{INK}"/>'
        f'<rect x="4" y="4" width="504" height="504" rx="112" fill="none" stroke="{EDGE}" stroke-width="8"/>'
        f'<g transform="translate({offset:.1f} {offset:.1f}) scale({scale})" fill="none" color="{SIGNAL}" '
        f'stroke="{SIGNAL}" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
        f'{BADGES.get(badge, "")}</svg>\n'
    )


OUT.mkdir(parents=True, exist_ok=True)
for name, (body, badge) in ICONS.items():
    (OUT / f"{name}.svg").write_text(icon_svg(body, badge))
print("wrote", len(ICONS), "icons to", OUT)
