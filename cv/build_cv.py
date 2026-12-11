"""Build a current CV in the classic two-page style of the earlier CV."""

from pathlib import Path
import pymupdf


OUT = Path(__file__).resolve().parent.parent / "Zhewen_Yang_CV.pdf"
doc = pymupdf.open()
RECT = pymupdf.paper_rect("a4")
MARGIN = 36
LEFT, RIGHT = MARGIN, RECT.width - MARGIN
BLACK = (0, 0, 0)
BLUE = (0, 0, 0.8)
page = None
y = 0


def new_page():
    global page, y
    page = doc.new_page(width=RECT.width, height=RECT.height)
    y = 37


def draw(text, x=LEFT, size=9.2, font="tiro", color=BLACK, advance=12):
    global y
    page.insert_text((x, y), text, fontname=font, fontsize=size, color=color)
    y += advance


def right(text, baseline, size=9.2, font="tiro"):
    width = pymupdf.get_text_length(text, fontname=font, fontsize=size)
    page.insert_text((RIGHT-width, baseline), text, fontname=font, fontsize=size, color=BLACK)


def wrapped(text, indent=0, size=9.2, font="tiro", leading=11.6, bullet=False, url=None):
    global y
    if bullet:
        page.draw_circle((LEFT+19, y-3), 1.6, color=BLACK, fill=BLACK)
        indent = max(indent, 35)
    words = text.split()
    current = ""
    for word in words + [""]:
        trial = (current + " " + word).strip()
        if word and pymupdf.get_text_length(trial, fontname=font, fontsize=size) <= RIGHT-LEFT-indent:
            current = trial
            continue
        if current:
            page.insert_text((LEFT+indent, y), current, fontname=font, fontsize=size, color=BLACK)
            if url:
                width = pymupdf.get_text_length(current, fontname=font, fontsize=size)
                page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(LEFT+indent, y-size, LEFT+indent+width, y+2), "uri": url})
            y += leading
        current = word


def heading(text):
    global y
    y += 9
    baseline = y
    draw(text, size=10.7, font="tibo", advance=3)
    page.draw_line((LEFT, y), (RIGHT, y), color=BLACK, width=0.65)
    y += 12


def position(organization, place, role, dates, bullets=()):
    global y
    baseline = y
    draw(organization, size=9.6, font="tibo", advance=12)
    right(place, baseline, size=9.2, font="tibo")
    baseline = y
    draw(role, size=9.2, font="tiit", advance=11)
    right(dates, baseline, size=9.2, font="tiit")
    for bullet in bullets:
        wrapped(bullet, bullet=True)
    y += 3


new_page()
name = "Zhewen Yang"
name_width = pymupdf.get_text_length(name, fontname="tibo", fontsize=13)
page.insert_text(((RECT.width-name_width)/2, y), name, fontname="tibo", fontsize=13)
y += 16
contact = "yang.zhewe@northeastern.edu  |  linkedin.com/in/zhewen-yang/  |  yangzhewen.github.io"
contact_width = pymupdf.get_text_length(contact, fontname="tiro", fontsize=8.7)
page.insert_text(((RECT.width-contact_width)/2, y), contact, fontname="tiro", fontsize=8.7, color=BLUE)
y += 12

heading("Education")
position("Northeastern University", "Boston, MA", "Ph.D. in Computer Engineering", "2025 - Present", ["Networking research with Prof. Dimitrios Koutsonikolas."])
position("Johns Hopkins University", "Baltimore, MD", "M.Eng. in Computer Science", "2023 - 2024", ["Coursework included software-defined networks, computer vision, and deep learning."])
position("Xi'an Jiaotong University", "Xi'an, China", "B.Eng. in Computer Science and Technology (Honors Science Program)", "2017 - 2021", ["Graduated with honors; ranked 10th in the Computer Science and Technology major."])

heading("Research Experiences")
position("ByteDance Inc.", "Bellevue, WA", "Ph.D. Research Intern, Virtual Network Group", "Jan 2026 - Aug 2026", ["Worked on virtual networking and network systems in ByteDance's Virtual Network Group.", "Contributed to two network systems papers in progress."])
position("Northeastern University", "Boston, MA", "Ph.D. Student with Prof. Dimitrios Koutsonikolas", "2025 - Present", ["Research on network systems, network measurement, infrastructure, and data center networking."])
position("Hong Kong University of Science and Technology", "Hong Kong", "Research Assistant with Prof. Zili Meng", "2024", ["Studied video streaming and networking methods for high-quality transmission.", "Worked on a video streaming framework; the resulting loss-recovery paper was accepted to ATC '26."])
position("University of Michigan", "Ann Arbor, MI", "Research Intern with Prof. Ryan Huang and Prof. Chang Lou", "2023 - 2024", ["Analyzed HBase and ZooKeeper to identify failures that evade conventional detection.", "Designed and implemented a system for runtime failure detection in distributed systems.", "Evaluated semantic checkers against baseline detectors; the work was published at OSDI '25."])
position("University of California, Berkeley", "Berkeley, CA", "Research Intern with Prof. Scott Shenker", "2023 - 2024", ["Built services for a service-oriented network architecture, including work related to IPFS and HTTP/3.", "Developed a publish/subscribe service module and tested it in a cloud environment."])
position("Nanjing University", "Nanjing, China", "Research Assistant with Prof. Chen Tian", "2021 - 2022", ["Developed a bandwidth-allocation system using NS-3, C++, P4, and programmable switches.", "Designed end-host allocation to reduce in-network calculation and scheduling overhead.", "Led implementation of ProNet, later posted as an arXiv preprint."])
position("Nanjing University", "Nanjing, China", "Developer, Norma network load-testing project", "2021 - 2022", ["Developed the switch data plane in P4 and control software in C++.", "Designed controlled experiments and evaluated the tester under high-speed network conditions; published at NSDI '23."])
position("Xi'an Jiaotong University", "Xi'an, China", "Research Intern with Prof. Peng Zhang and Prof. Hao Li", "2020 - 2021", ["Evaluated network verification with Batfish and helped develop incremental checks for BGP and OSPF routing.", "Worked with Differential Datalog and Souffle for incremental data-plane verification."])
assert y < RECT.height - 30, f"Page 1 overflow: {y:.1f}"

new_page()
heading("Publications")
wrapped("Zhewen Yang, Zhekun Yu, Yufei Feng, Moinak Ghoshal, Mallesham Dasari, and Dimitrios Koutsonikolas. Video on the Wheels: A Cross-Country Measurement Study of Cellular and Satellite Video Streaming under Vehicular Mobility. ACM SIGMETRICS '27, accepted.", bullet=True, url="https://www.sigmetrics.org/sigmetrics2027/")
y += 4
wrapped("Wei Li, Zhewen Yang, Hua Meng, and Zili Meng. Fine-Grained Loss Recovery via Packet-Level Content-Awareness for Ultra-low-latency Video Communications. ACM SIGOPS ATC '26.", bullet=True, url="https://atc.sigops.org/2026/")
y += 4
wrapped("Chang Lou, Dimas Shidqi Parikesit, Yujin Huang, Zhewen Yang, et al. Deriving Semantic Checkers from Tests to Detect Silent Failures in Production Distributed Systems. USENIX OSDI '25.", bullet=True, url="https://www.usenix.org/conference/osdi25/presentation/lou")
y += 4
wrapped("Yanqing Chen, Bingchuan Tian, Chen Tian, Li Dai, Yu Zhou, Mengjing Ma, Ming Tang, Hao Zheng, Zhewen Yang, et al. Norma: Towards Practical Network Load Testing. USENIX NSDI '23.", bullet=True, url="https://www.usenix.org/conference/nsdi23/presentation/chen-yanqing")
y += 4
wrapped("Zhewen Yang, Changrong Wu, Chen Tian, and Zhaochen Zhang. ProNet: Network-level Bandwidth Sharing among Tenants in Cloud. arXiv preprint, 2023.", bullet=True, url="https://arxiv.org/abs/2305.02560")

heading("Conference Presentations")
wrapped("Zhewen Yang. Norma: Towards Practical Network Load Testing. USENIX NSDI '23, Boston, MA.", bullet=True)

heading("Teaching & Mentoring Experiences")
position("Nanjing University", "Nanjing, China", "Teaching Assistant, Computer Networks", "Feb 2022 - May 2022", ["Prepared lectures and lab sessions on SDN and programmable networking for more than 50 undergraduate students.", "Held office hours and helped design and grade course assessments."])

heading("Professional Experiences")
position("Baidu, Inc.", "Beijing, China", "Software Developer Intern", "Jan 2020 - Feb 2020", ["Developed solutions for site acceleration, continuous delivery, capacity management, failure analysis, traffic distribution, and performance tuning.", "Built C++ and Java programs for the Baidu Voice Assistant system during peak holiday traffic; reported a 10-20% reduction in error rate.", "Presented the work to the company for incorporation into DuerOS."])

heading("Honors")
wrapped("Honorary Graduate, Xi'an Jiaotong University; ranked 10th in Computer Science and Technology.", bullet=True)

heading("Research Interests & Skills")
wrapped("Research interests: Network systems, network measurement, network infrastructure, and data center networking.")
y += 3
wrapped("Programming languages: C++, Python, C, SQL, Bash, P4, Java, Go, and R.")
y += 3
wrapped("Tools and frameworks: Git, NS-3, MySQL, Kubernetes, Docker, PyTorch, TensorFlow, and scikit-learn.")

assert y < RECT.height - 30, f"Page 2 overflow: {y:.1f}"
doc.set_metadata({"title": "Zhewen Yang - Academic CV", "author": "Zhewen Yang"})
doc.save(OUT, garbage=4, deflate=True)
print(f"Saved {OUT}; page 2 content ends at y={y:.1f}")
