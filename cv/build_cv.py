"""Build the downloadable academic CV from the facts on the homepage."""

from pathlib import Path
import pymupdf


OUT = Path(__file__).resolve().parent.parent / "Zhewen_Yang_CV.pdf"
BLUE = (0.19, 0.34, 0.89)
INK = (0.08, 0.09, 0.08)
MUTED = (0.34, 0.36, 0.35)
PAGE = pymupdf.paper_rect("a4")
LEFT, RIGHT = 44, PAGE.width - 44

doc = pymupdf.open()
page = doc.new_page(width=PAGE.width, height=PAGE.height)
y = 49


def line(text, size=9, bold=False, color=INK, gap=13, link=None):
    global y
    font = "hebo" if bold else "helv"
    page.insert_text((LEFT, y), text, fontsize=size, fontname=font, color=color)
    if link:
        width = pymupdf.get_text_length(text, fontname=font, fontsize=size)
        page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(LEFT, y-size, LEFT+width, y+3), "uri": link})
    y += gap


def wrap(text, size=8.7, font="helv", indent=0):
    global y
    words = text.split()
    current = ""
    width = RIGHT - LEFT - indent
    for word in words:
        candidate = f"{current} {word}".strip()
        if pymupdf.get_text_length(candidate, fontname=font, fontsize=size) <= width:
            current = candidate
        else:
            page.insert_text((LEFT+indent, y), current, fontsize=size, fontname=font, color=INK)
            y += 11.8
            current = word
    if current:
        page.insert_text((LEFT+indent, y), current, fontsize=size, fontname=font, color=INK)
        y += 11.8


def section(title):
    global y
    y += 9
    page.insert_text((LEFT, y), title.upper(), fontsize=9, fontname="hebo", color=BLUE)
    y += 5
    page.draw_line((LEFT, y), (RIGHT, y), color=(0.72, 0.74, 0.78), width=0.6)
    y += 15


def entry(title, detail, body=None, link=None):
    global y
    words = title.split()
    current = ""
    for word in words + [""]:
        candidate = f"{current} {word}".strip()
        if word and pymupdf.get_text_length(candidate, fontname="hebo", fontsize=9) <= RIGHT-LEFT:
            current = candidate
            continue
        page.insert_text((LEFT, y), current, fontsize=9, fontname="hebo", color=INK)
        if link:
            width = pymupdf.get_text_length(current, fontname="hebo", fontsize=9)
            page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(LEFT, y-9, LEFT+width, y+3), "uri": link})
        y += 12
        current = word
    page.insert_text((LEFT, y), detail, fontsize=8.2, fontname="helv", color=MUTED)
    y += 12
    if body:
        wrap(body, size=8.4)
    y += 4


line("Zhewen Yang (Lucas)", size=22, bold=True, gap=25)
line("PhD Student, Computer Engineering  |  Northeastern University  |  Boston, MA", size=9.4, gap=15)
line("yang.zhewe@northeastern.edu  |  yangzhewen.github.io  |  linkedin.com/in/zhewen-yang/", size=8.7, color=MUTED, gap=12)
page.draw_line((LEFT, y+3), (RIGHT, y+3), color=BLUE, width=1.2)

section("Research interests")
wrap("Network systems, network measurement, network infrastructure, and data center networking.")

section("Selected publications")
entry(
    "Video on the Wheels: A Cross-Country Measurement Study of Cellular and Satellite Video Streaming under Vehicular Mobility",
    "ACM SIGMETRICS '27 - accepted",
    "Zhewen Yang, Zhekun Yu, Yufei Feng, Moinak Ghoshal, Mallesham Dasari, and Dimitrios Koutsonikolas.",
    "https://www.sigmetrics.org/sigmetrics2027/",
)
entry(
    "Fine-Grained Loss Recovery via Packet-Level Content-Awareness for Ultra-low-latency Video Communications",
    "ACM SIGOPS ATC '26",
    "Wei Li, Zhewen Yang, Hua Meng, and Zili Meng.",
    "https://atc.sigops.org/2026/",
)
entry(
    "Deriving Semantic Checkers from Tests to Detect Silent Failures in Production Distributed Systems",
    "USENIX OSDI '25",
    "Chang Lou, Dimas Shidqi Parikesit, Yujin Huang, Zhewen Yang, et al.",
    "https://www.usenix.org/conference/osdi25/presentation/lou",
)
entry(
    "Norma: Towards Practical Network Load Testing",
    "USENIX NSDI '23",
    "Yanqing Chen, Bingchuan Tian, Chen Tian, Li Dai, Yu Zhou, Mengjing Ma, Ming Tang, Hao Zheng, Zhewen Yang, et al.",
    "https://www.usenix.org/conference/nsdi23/presentation/chen-yanqing",
)
entry(
    "ProNet: Network-level Bandwidth Sharing among Tenants in Cloud",
    "arXiv preprint, 2023",
    "Zhewen Yang, Changrong Wu, Chen Tian, and Zhaochen Zhang.",
    "https://arxiv.org/abs/2305.02560",
)

section("Research experience")
entry("PhD Research Intern  |  ByteDance Inc.", "Virtual Network Group  |  Bellevue, WA  |  Jan-Aug 2026")
entry("PhD Student  |  Northeastern University", "Networking research with Prof. Dimitrios Koutsonikolas  |  Boston, MA  |  2025-present")
entry("Research Assistant  |  HKUST", "Video streaming research with Prof. Zili Meng  |  2024")
entry("Research Intern  |  University of Michigan / UC Berkeley", "Silent failure detection / network architecture  |  2023-2024")
entry("Research Assistant  |  Nanjing University", "Programmable networks with Prof. Chen Tian  |  2021-2022")

section("Education")
entry("Northeastern University", "PhD, Computer Engineering  |  2025-present")
entry("Johns Hopkins University", "M.Eng., Computer Science  |  2023-2024")
entry("Xi'an Jiaotong University", "B.Eng., Computer Science and Technology  |  2017-2021")

assert y < PAGE.height - 30, f"CV content exceeds page: {y}"
page.insert_text((RIGHT-65, PAGE.height-21), "December 2026", fontsize=7.5, fontname="helv", color=MUTED)
doc.set_metadata({"title": "Zhewen Yang - Academic CV", "author": "Zhewen Yang"})
doc.save(OUT, garbage=4, deflate=True)
print(f"Saved {OUT} (content ends at y={y:.1f})")
