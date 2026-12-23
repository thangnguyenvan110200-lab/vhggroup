#!/usr/bin/env python3
"""Tạo các trang HTML từ content/ho-so-vhg.md.  Chạy: python3 tools/build.py"""
import re, pathlib, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = "assets/img/"

# ---------- Đọc nội dung ----------
def parse(md):
    secs, cur = {}, None
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        s = lines[i].rstrip()
        m = re.match(r"## ([\d.]+?)\.? (.+)", s)
        if m:
            cur = secs[m[1]] = {"title": m[2], "p": [], "items": [], "subs": [], "stats": []}
        elif cur is not None and s:
            if s.startswith("### "):
                cur["subs"].append([s[4:], []])
            elif s.startswith("+"):
                cells = None
                while i < len(lines) and lines[i][:1] in "+|" and lines[i]:
                    if lines[i][0] == "|":
                        cols = [x.strip() for x in lines[i].strip().strip("|").split("|")]
                        cells = cells or [[] for _ in cols]
                        for c, x in zip(cells, cols):
                            if x: c.append(x)
                    elif cells:
                        cur["stats"] += [(c[0], " ".join(c[1:])) for c in cells if c]; cells = None
                    i += 1
                continue
            elif not s.startswith("#"):
                s = re.sub(r"(?<!-)--(?!-)", "–", s)
                b = re.match(r"\*\*(.+?)\*\*\s*(.*)", s)
                if b:
                    it = (b[1].rstrip(" –").rstrip("."), b[2]); (cur["subs"][-1][1] if cur["subs"] else cur["items"]).append(it)
                elif cur["subs"]: cur["subs"][-1][1].append(s)
                else: cur["p"].append(s)
        i += 1
    return secs
S = parse((ROOT / "content/ho-so-vhg.md").read_text(encoding="utf-8"))
e = html.escape
def cap(s): return s[0].upper() + s[1:].lower()

# ---------- Đơn vị kinh doanh ----------
UNITS = [  # mục, trang, tên, màu, ảnh, ảnh phụ, logo
    ("3.2.1", "vhg-living-furniture", "VHG Living Furniture", "#0f7c79", "phong-an", ["phong-khach", "tu-lavabo"], "logo-vhg-living-furniture.png"),
    ("3.2.2", "vhg-home", "VHG Home", "#4b7f22", "tu-bep", ["van-ep", "tu-lavabo"], "logo-vhg-home.png"),
    ("3.2.3", "vhg-ex-import", "VHG Ex-Import", "#c2410c", "may-anh-nikon", ["kho-hang", "ho-chi-minh"], "logo-vhg-ex-import.png"),
    ("3.2.4", "mega-cargo", "Mega Cargo", "#1668b8", "cau-cang", ["tau-container", "container"], "logo-mega-cargo.svg"),
    ("3.2.5", "vhg-energy", "VHG Energy", "#a66a00", "tam-pin", ["dien-mat-troi", "mai-nha"], "logo-vhg-energy.png"),
]
TITLE = {"vhg-living-furniture": "Cung ứng nội thất tích hợp tại hai quốc gia", "vhg-home": "Nền tảng sản xuất nội thất chủ lực của Tập đoàn", "vhg-ex-import": "Đưa thương hiệu quốc tế đến Việt Nam",
         "mega-cargo": "Giải pháp Logistics Thông minh, Kết nối Việt Nam với Quốc tế", "vhg-energy": "Đầu tư năng lượng sạch cho tăng trưởng có trách nhiệm"}
NAV = [("gioi-thieu", "Giới thiệu"), ("he-sinh-thai", "Hệ sinh thái"), ("hop-tac", "Hợp tác"), ("hop-tac#lien-he", "Liên hệ")]
SUB = {"gioi-thieu": [("tong-quan", "Tổng quan"), ("hanh-trinh", "Hành trình"), ("tam-nhin", "Tầm nhìn & Giá trị"), ("co-cau", "Cơ cấu & Lãnh đạo"), ("nang-luc", "Năng lực"), ("chien-luoc", "Chiến lược"), ("ben-vung", "Bền vững"), ("doi-tac", "Đối tác")],
       "hop-tac": [("co-hoi", "Cơ hội hợp tác"), ("lien-he", "Thông tin liên hệ")]}
CONTACT = dict(S["5.4"]["items"])
MAIL, TEL = CONTACT["Email"], CONTACT["Điện thoại"]
TELH = "tel:" + TEL.replace(" ", "")
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'

def url(slug):
    s, _, h = slug.partition("#"); return f"{s}.html" + (f"#{h}" if h else "")
def img(n, alt="", sizes="(max-width:760px) 100vw, 50vw", eager=False):
    return f'<img src="{IMG}{n}-1920.webp" srcset="{IMG}{n}-900.webp 900w, {IMG}{n}-1920.webp 1920w" sizes="{sizes}" alt="{e(alt)}"' + (' fetchpriority="high"' if eager else ' loading="lazy"') + '>'
def paras(ps, cls=""): return "".join(f'<p{" class=" + chr(34) + cls + chr(34) if cls else ""}>{e(x)}</p>' for x in ps)
def stats(ss, cls=""): return f'<dl class="stats {cls}">' + "".join(f"<div><dd>{e(a)}</dd><dt>{e(b)}</dt></div>" for a, b in ss) + "</dl>"
def rows(items): return '<dl class="rows">' + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in items) + "</dl>"
def btn(href, t, cls=""): return f'<a class="btn {cls}" href="{href}">{t}{ARROW}</a>'
def offset(n, alt="", color="var(--blue)"): return f'<div class="offset" style="--c:{color}">{img(n, alt)}</div>'
def head(t, lead=""): return f'<div class="head"><h2>{e(t)}</h2>' + (f"<p>{e(lead)}</p>" if lead else "") + "</div>"

def draft(t, d): return f'<div class="draft"><strong>{e(t)}</strong><p>{e(d)}</p><span>Đang chờ nội dung</span></div>'
def org():
    return '<figure class="org"><div class="box">Hội đồng Quản trị</div><div class="box">Tổng Giám đốc</div><div class="kids">' + "".join(f'<a class="box" href="{u[1]}.html">{u[2]}</a>' for u in UNITS) + '</div><figcaption>Sơ đồ minh họa, chờ Tập đoàn xác nhận.</figcaption></figure>'

def layout(slug, title, desc, body, cls=""):
    cur = slug.split("#")[0]; unit = any(cur == u[1] for u in UNITS)
    def a(s, t):
        on = s == cur or (s == "he-sinh-thai" and unit)
        return f'<a href="{url(s)}"{" aria-current=" + chr(34) + "page" + chr(34) if on else ""}>{t}</a>'
    def item(s, t):
        kids = [(u[1], u[2]) for u in UNITS] if s == "he-sinh-thai" else [(f"{s}#{h}", x) for h, x in SUB.get(s, [])]
        return f'<div>{a(s, t)}' + ("<ul>" + "".join(f'<li><a href="{url(k)}">{x}</a></li>' for k, x in kids) + "</ul>" if kids else "") + "</div>"
    drawer = ""
    for s, t in NAV[:3]:
        kids = [(u[1], u[2]) for u in UNITS] if s == "he-sinh-thai" else [(f"{s}#{h}", x) for h, x in SUB[s]]
        drawer += f'<div>{a(s, t)}<ul>' + "".join(f'<li><a href="{url(k)}">{x}</a></li>' for k, x in kids) + "</ul></div>"
    offices = "".join(f"<p><strong>{e(k)}</strong><br>{e(v)}</p>" for k, v in S["5.4"]["items"][:5])
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(desc)}">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<link rel="icon" href="{IMG}favicon.png">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body class="{cls}">
<a class="skip" href="#noi-dung">Đến nội dung chính</a>
<header class="top"><div class="wrap">
<nav class="nav" aria-label="Menu chính">{"".join(item(s, t) for s, t in NAV[:2])}</nav>
<a class="logo" href="index.html"><img src="{IMG}logo-vhg.png" alt="VHG Group, về trang chủ" width="96" height="33"></a>
<div class="right"><nav class="nav" aria-label="Hợp tác và liên hệ">{"".join(item(s, t) for s, t in NAV[2:])}</nav>
<button class="burger" aria-expanded="false" aria-controls="menu" aria-label="Mở menu"><span></span><span></span><span></span></button></div>
</div></header>
<div class="drawer" id="menu" hidden><nav class="wrap" aria-label="Tất cả các trang">{drawer}</nav></div>
<main id="noi-dung">
{body}
</main>
<footer><div class="wrap foot">
<div class="foot-brand"><img src="{IMG}logo-vhg-trang.png" alt="VHG" width="120" height="41"><p>{e(S["1.1"]["p"][1])}</p>
<p><a href="{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a><br>LinkedIn: {e(CONTACT["LinkedIn"])}</p></div>
<div class="foot-off">{offices}</div>
<div class="foot-links">{"".join(f'<a href="{url(s)}">{t}</a>' for s, t in NAV)}{"".join(f'<a href="{u[1]}.html">{u[2]}</a>' for u in UNITS)}</div>
</div><div class="wrap legal"><span>© 2027 VHG Group</span><span>Một số hình ảnh trên website mang tính minh họa.</span></div></footer>
<div class="callbar"><a href="{TELH}">Gọi điện</a><a href="mailto:{MAIL}">Gửi email</a></div>
<script src="assets/js/main.js"></script>
</body>
</html>
'''
def banner(title, lead, photo, crumb="", color="", logo=""):
    st = f' style="--c:{color}"' if color else ""
    return f'<section class="banner"{st}>{img(photo, "", "100vw", True)}<div class="wrap"><div class="plate">{crumb}{logo}<h1>{e(title)}</h1><p>{e(lead)}</p></div></div></section>'

# ---------- Trang chủ ----------
slides = [("tau-container", S["1.1"]["p"][1], S["1.1"]["p"][2], "gioi-thieu", "Tìm hiểu về VHG"),
          ("phong-an", S["1.4"]["p"][0], S["1.4"]["p"][1], "he-sinh-thai", "Xem hệ sinh thái"),
          ("kho-hang", S["3.3"]["p"][0], S["3.3"]["p"][1], "gioi-thieu#chuoi-cung-ung", "Xem giải pháp chuỗi cung ứng"),
          ("dien-mat-troi", S["4.4"]["p"][0], S["4.4"]["p"][1], "gioi-thieu#ben-vung", "Xem định hướng bền vững")]
hero = '<section class="hero" aria-roledescription="băng chuyền" aria-label="Giới thiệu nhanh"><div class="track" tabindex="0">'
for i, (ph, t, d, l, b) in enumerate(slides):
    tag = "h1" if i == 0 else "h2"
    hero += f'<div class="slide" id="slide-{i+1}">{img(ph, "", "100vw", i == 0)}<div class="wrap"><div class="cap"><{tag}>{e(t.rstrip("."))}</{tag}><p>{e(d)}</p>{btn(url(l), b, "light")}</div></div></div>'
hero += '</div><div class="ctrl wrap"><div class="dots">' + "".join(f'<button aria-label="Đến ảnh {i+1}"{" aria-current=true" if i == 0 else ""}></button>' for i in range(4)) + '</div><button class="pause">Tạm dừng</button></div></section>'
def sector(u):
    s = S[u[0]]
    return f'<article class="sector" style="--c:{u[3]}"><a href="{u[1]}.html"><div class="offset">{img(u[4], "", "(max-width:760px) 100vw, 33vw")}</div><h3>{e(cap(s["p"][0]))}</h3><p class="unit">{u[2]}</p><p>{e(dict(S["2.2"]["items"])[u[2]])}</p><span class="go">{ARROW}</span></a></article>'
sectors = '<div class="sectors">' + "".join(map(sector, UNITS)) + "</div>"
def steps(): return '<ol class="steps">' + "".join(f'<li><h3>{e(a.split(". ",1)[1])}</h3><p>{e(b)}</p></li>' for a, b in S["3.3"]["items"]) + "</ol>"
ST = [("phong-khach", "vhg-living-furniture", "Xem VHG Living Furniture"), ("may-anh-nikon", "vhg-ex-import", "Xem VHG Ex-Import"), ("dien-mat-troi", "vhg-energy", "Xem VHG Energy")]
def stories():
    o = '<div class="stories">'
    for (t, b), (ph, l, bt), u in zip(S["4.3"]["subs"], ST, (UNITS[0], UNITS[2], UNITS[4])):
        o += f'<article>{img(ph)}<div><h3>{e(t)}</h3>{paras(b)}{btn(l + ".html", bt)}</div></article>'
    return o + "</div>"
def tiles():
    role = dict(S["2.2"]["items"])
    return '<div class="tiles">' + "".join(f'<a href="{u[1]}.html"><span class="mark"><img src="{IMG}{u[6]}" alt="" loading="lazy"></span><strong>{u[2]}</strong><span>{e(role[u[2]])}</span></a>' for u in UNITS) + "</div>"
cta = f'<section class="cta"><div class="wrap"><h2>{e(S["5.4"]["p"][0].rstrip("."))}</h2><div>{btn("hop-tac.html", "Xem cơ hội hợp tác", "light")}{btn("hop-tac.html#lien-he", "Liên hệ VHG", "light")}</div></div></section>'
home = hero + f'''<section class="tint" id="gioi-thieu"><div class="wrap sec split"><div><h2>Hơn ba thập kỷ kết nối thị trường</h2>{paras(S["1.4"]["p"][2:4])}{btn("gioi-thieu.html", "Đọc giới thiệu tập đoàn")}</div>{stats(S["1.3"]["stats"], "six")}</div></section>
<section class="wrap sec" id="linh-vuc">{head("Lĩnh vực hoạt động", S["3.1"]["p"][0])}{sectors}</section>
<section class="tint" id="giai-phap"><div class="wrap sec">{head(S["3.3"]["title"], S["3.3"]["p"][0])}{steps()}</div></section>
<section class="wrap sec" id="du-an">{head(S["4.3"]["title"])}{stories()}</section>
<section class="tint" id="thanh-vien"><div class="wrap sec">{head("Đơn vị thành viên")}{tiles()}</div></section>{cta}'''

# ---------- Giới thiệu ----------
# Biểu tượng: Lucide (giấy phép ISC)
ICONS = ['<path d="M16 7h6v6"/><path d="m22 7-8.5 8.5-5-5L2 17"/>',
         '<path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526"/><circle cx="12" cy="8" r="6"/>',
         '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>']
def values(items):
    return '<div class="values">' + "".join(f'<div><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg><h3>{e(a)}</h3><p>{e(b)}</p></div>' for (a, b), ic in zip(items, ICONS)) + "</div>"
LOGO = {"Nikon": "nikon", "Kodak": "kodak", "TJX": "tjx", "El Corte Inglés": "el-corte-ingles", "Big Lots": "big-lots", "The Home Depot": "home-depot", "Amazon": "amazon", "Wayfair": "wayfair", "Houzz": "houzz", "Overstock": "overstock",
        "Oman Investment Authority": "oman", "ThomasLloyd": "thomaslloyd", "Sermsang": "sermsang", "Huawei": "huawei", "LONGi": "longi", "JA Solar": "jasolar", "Sungrow": "sungrow", "SMA": "sma", "VietinBank": "vietinbank", "BIDV": "bidv"}
def logos():
    g = dict(S["4.2"]["items"]); o = '<div class="logos">'
    for row in (["Khách hàng nội thất"], ["Kênh bán lẻ và phân phối"], ["Đối tác công nghệ năng lượng"], ["Thương hiệu quốc tế", "Đối tác năng lượng chiến lược", "Đối tác tài chính"]):
        o += f'<div class="lrow{" multi" if len(row) > 1 else ""}">'
        for t in row:
            names = g[t].rstrip(".").split(", ")
            o += f'<div style="--n:{len(names)}"><h3>{e(t)}</h3><ul>' + "".join(f'<li><img src="{IMG}doi-tac/{LOGO[n]}.webp" alt="{e(n)}" loading="lazy"></li>' if n in LOGO else f"<li><span>{e(n)}</span></li>" for n in names) + "</ul></div>"
        o += "</div>"
    return o + "</div>"
INPAGE = '<nav class="inpage" aria-label="Trong trang này"><div class="wrap">' + "".join(f'<a href="#{h}">{t}</a>' for h, t in SUB["gioi-thieu"]) + "</div></nav>"
v = S["1.5"]["subs"]; msg = S["1.2"]["p"]
def milestone(t, d):
    y, n = t.split(": ", 1); return f"<li><span>{e(y)}</span><div><h3>{e(n)}</h3><p>{e(d)}</p></div></li>"
AN = {"Đặng Phi Hùng"}  # tạm ẩn khỏi trang; xóa tên ở đây để hiện lại
PHOTO = {"Bùi Huy Quỳnh Anh": "bui-huy-quynh-anh", "Bùi Lê Huy": "bui-le-huy", "Bùi Thu Hương": "bui-thu-huong", "Đinh Thanh Giang": "dinh-thanh-giang", "Trần Trà My": "tran-tra-my"}
def leader(n, b):
    pic = f'<img src="{IMG}{PHOTO[n]}.webp" alt="{e(n)}" loading="lazy">' if n in PHOTO else f'<div class="nophoto"><img src="{IMG}logo-vhg-trang.png" alt=""></div>'
    role, _, more = b[0].partition(". ")
    return f'<li>{pic}<div><h3>{e(n)}</h3><p class="role">{e(role.rstrip("."))}</p>' + (f"<p>{e(more)}</p>" if more else "") + "</div></li>"
about = banner("Giới thiệu VHG Group", cap(S["1.1"]["p"][0]), "ha-noi") + INPAGE + f'''
<section class="wrap sec split" id="tong-quan"><div><h2>{e(S["1.7"]["p"][0])}</h2>{paras(S["1.7"]["p"][1:])}</div>{stats(S["1.3"]["stats"], "six")}</section>
<section class="tint" id="thong-diep"><div class="wrap sec letter"><figure><img src="{IMG}bui-le-huy.webp" alt="Bùi Lê Huy" loading="lazy"></figure><div><h2>{e(S["1.2"]["title"])}</h2>{paras(msg[:-2])}<p>{e(msg[-2])}<br><strong>Bùi Lê Huy</strong><br>{e(msg[-1])}</p></div></div></section>
<section class="wrap sec" id="hanh-trinh">{head(S["2.1"]["title"], S["2.1"]["p"][0])}<ol class="time">{"".join(milestone(a, b) for a, b in S["2.1"]["items"])}</ol></section>
<section class="tint" id="tam-nhin"><div class="wrap sec">{head("Tầm nhìn và sứ mệnh")}<div class="duo"><div><h3>{v[0][0]}</h3>{paras(v[0][1])}</div><div><h3>{v[1][0]}</h3>{paras(v[1][1])}</div></div>
<div class="head after"><h2>{v[2][0]}</h2></div>{values(v[2][1])}</div></section>
<section class="wrap sec" id="co-cau">{head("Cơ cấu tập đoàn", "Các lĩnh vực bổ trợ. Một định hướng chung.")}<p class="note top0">{e(S["2.2"]["p"][0])}</p>{org()}<h3 class="sub">Đơn vị thành viên</h3>{tiles()}</section>
<section class="tint" id="lanh-dao"><div class="wrap sec">{head(S["5.2"]["title"])}<ul class="leaders">{"".join(leader(n, b) for n, b in S["5.2"]["subs"] if n not in AN)}</ul></div></section>
<section class="wrap sec" id="nang-luc">{head("Năng lực cốt lõi", S["3.4"]["p"][0])}<div class="trio six6">{"".join(f"<div><h4>{e(a)}</h4><p>{e(b)}</p></div>" for a, b in S["3.4"]["items"])}</div><p class="note">{e(S["3.4"]["p"][1])}</p></section>
<section class="tint" id="chuoi-cung-ung"><div class="wrap sec">{head("Năng lực chuỗi cung ứng", S["3.3"]["p"][0])}{steps()}</div></section>
<section class="wrap sec" id="mang-luoi">{head(S["4.1"]["title"], S["4.1"]["p"][0])}<div class="split start"><div>{offset("tau-container")}<p class="lead gap">{e(S["4.1"]["p"][1])}</p>{stats(S["4.1"]["stats"], "two")}</div>{rows(S["4.1"]["items"])}</div></section>
<section class="tint" id="du-an"><div class="wrap sec">{head(S["4.3"]["title"])}{stories()}</div></section>
<section class="wrap sec" id="chien-luoc">{head(S["2.3"]["title"], S["2.3"]["p"][0])}<p class="note top0">{e(S["2.3"]["p"][1])}</p><div class="trio six6">{"".join(f"<div><h4>{e(a)}</h4>{paras(b)}</div>" for a, b in S["2.3"]["subs"])}</div>{draft("Mục tiêu trọng tâm", "Mục tiêu theo năm và theo từng thị trường.")}</section>
<section class="tint" id="ben-vung"><div class="wrap sec">{head(S["4.4"]["title"], S["4.4"]["p"][0])}<div class="split">{offset("mai-nha")}<div><p class="lead">{e(S["4.4"]["p"][1])}</p>{rows(S["4.4"]["items"])}</div></div><div class="drafts">{draft("Cam kết môi trường", "Cam kết và chỉ tiêu cụ thể.")}{draft("Hoạt động xã hội", "Chương trình, hình ảnh và kết quả.")}{draft("Số liệu thực tế", "Số liệu về năng lượng, nguồn lực và con người.")}</div></div></section>
<section class="wrap partners" id="doi-tac"><h2>{e(S["4.2"]["title"])}</h2><p>{e(S["4.2"]["p"][0])}</p>{logos()}{draft("Giá trị hợp tác", "VHG hợp tác gì và mang lại gì cho từng nhóm đối tác.")}</section>{cta}'''

# ---------- Hệ sinh thái ----------
eco = banner(S["3.1"]["title"], S["3.1"]["p"][0], "ho-chi-minh") + f'''
<section class="wrap sec"><div class="duo text">{paras(S["3.1"]["p"][1:])}</div>{sectors}</section>
{cta}'''

LF = "https://thangnguyenvan110200-lab.github.io/lflivingfurniture/"  # website riêng của LF; đổi ở đây khi có tên miền chính thức
LF_MAIL = "sales.lf@vhg.vn"
LF_SP = [  # nội dung lấy từ website LF, mục Sản phẩm
    ("plywood", "Ván ép", "Sản xuất tại VHG Plywood Cambodia, cung ứng theo quy cách kỹ thuật cho nhà sản xuất nội thất, chương trình tủ bếp và đơn hàng số lượng lớn.", "Ván ép, cấu kiện thân tủ; phối hợp nguồn cung MDF và ván dăm"),
    ("kitchen", "Tủ bếp", "Sản phẩm hoàn chỉnh hoặc cấu kiện, phát triển theo yêu cầu hoặc nhãn riêng, từ kỹ thuật và mẫu đến đóng gói xuất khẩu.", "Hệ tủ, cánh tủ, mặt ngăn kéo, thân tủ, khung"),
    ("vanity", "Tủ lavabo", "Tùy chỉnh kích thước, vật liệu, hoàn thiện và phương án đóng gói phục vụ từng thị trường.", "Tủ độc lập, tủ đôi, sản phẩm tháo lắp"),
    ("casegoods", "Nội thất tủ kệ", "Nội thất lưu trữ và sản phẩm điểm nhấn cho danh mục bán lẻ.", "Tủ đầu giường, tủ thấp, kệ TV, bàn console, tủ lưu trữ"),
    ("bedliving", "Phòng ngủ và phòng khách", "Bộ sưu tập phát triển theo quy cách, phối hợp vật liệu, phụ kiện và nguồn cung.", "Giường, sofa, ghế thư giãn, ghế điểm nhấn"),
]
def lf_products():
    li = "".join(f'<li><a href="{LF}#sp-{k}"><img src="{IMG}lf-{k}.webp" alt="" loading="lazy"><h3>{t}</h3><p>{d}</p><p class="range">{r}</p><span class="more">Xem trên website LF{ARROW}</span></a></li>' for k, t, d, r in LF_SP)
    quick = "".join(f'<a href="{LF}#{h}">{t}</a>' for h, t in [("giai-phap", "Giải pháp kinh doanh"), ("quy-trinh", "Quy trình hợp tác"), ("nang-luc", "Năng lực sản xuất"), ("chat-luong", "Quản trị chất lượng"), ("lien-he", "Yêu cầu báo giá")])
    return f'<section class="wrap sec" id="san-pham">{head("Năm nhóm sản phẩm")}<ul class="products">{li}</ul></section>', f'<section class="lfsite"><div class="wrap"><div><h2>Website VHG Living Furniture</h2><nav aria-label="Các mục trên website LF">{quick}</nav></div>{btn(LF, "Mở website LF", "light")}</div></section>'

def unit_page(i):
    k, slug, name, col, ph, extra, logo = UNITS[i]; s = S[k]; n = UNITS[(i + 1) % 5]
    crumb = '<a class="crumb" href="he-sinh-thai.html">Hệ sinh thái</a>'
    mail = {"mega-cargo": CONTACT["Logistics"], "vhg-living-furniture": LF_MAIL}.get(slug, MAIL)
    act = {"vhg-living-furniture": btn(LF, "Mở website LF") + btn("mailto:" + mail, "Gửi email " + mail),
           "mega-cargo": btn(f"mailto:{mail}?subject=Y%C3%AAu%20c%E1%BA%A7u%20b%C3%A1o%20gi%C3%A1", "Yêu cầu báo giá") + btn("#chi-tiet", "Xem dịch vụ")}.get(slug, btn("hop-tac.html#lien-he", "Liên hệ VHG"))
    lf = slug == "vhg-living-furniture"; sp, site = lf_products() if lf else ("", "")
    return banner(name, cap(s["p"][0]), ph, crumb, col) + f'''<div style="--c:{col}" class="unitpage">
<section class="wrap sec split"><div><h2>{e(TITLE[slug])}</h2><p class="lead">{e(s["p"][1])}</p>{act}</div>{offset(extra[0], "", col)}</section>
<section class="band"><div class="wrap">{stats(s["stats"])}</div></section>
{sp}<section class="wrap sec split rev" id="chi-tiet">{offset(extra[1], "", col)}{rows(s["items"])}</section>{site}</div>
<nav class="next" style="--c:{n[3]}" aria-label="Đơn vị tiếp theo"><a class="wrap" href="{n[1]}.html"><span>Đơn vị tiếp theo</span><strong>{n[2]}</strong>{ARROW}</a></nav>'''

# ---------- Hợp tác ----------
from urllib.parse import quote
def coop(a, b): return f'<div><h3>{e(a)}</h3><p>{e(b)}</p>{btn(f"mailto:{MAIL}?subject=" + quote("Hợp tác: " + a), "Gửi email trao đổi")}</div>'
off = S["5.4"]["items"][:5]; ch = S["5.4"]["items"][5:]
def link(k, v):
    if k == "Điện thoại": return f'<a href="{TELH}">{v}</a>'
    if "@" in v: return f'<a href="mailto:{v}">{v}</a>'
    if k == "Website": return f'<a href="https://{v}">{v}</a>'
    return e(v)
coop_page = banner(S["5.3"]["title"], S["5.3"]["p"][0], "ha-noi") + f'''
<section class="wrap sec" id="co-hoi"><p class="lead center">{e(S["5.3"]["p"][1])}</p><div class="coop">{"".join(coop(a, b) for a, b in S["5.3"]["items"])}</div></section>
<section class="tint" id="lien-he"><div class="wrap sec">{head(S["5.4"]["title"], S["5.4"]["p"][0])}<div class="contact"><dl class="direct">{"".join(f"<div><dt>{e(k)}</dt><dd>{link(k, v)}</dd></div>" for k, v in ch)}</dl>{rows(off)}</div></div></section>'''

D = "Website VHG Group, tập đoàn Việt Nam trong năm lĩnh vực: sản xuất, chuỗi cung ứng tích hợp, logistics quốc tế, thương mại và phân phối, năng lượng tái tạo."
pages = {"index": layout("index", "VHG Group – Kết nối Việt Nam với thế giới", D, home, "home"),
         "gioi-thieu": layout("gioi-thieu", "Giới thiệu – VHG Group", S["1.4"]["p"][1], about),
         "he-sinh-thai": layout("he-sinh-thai", "Hệ sinh thái kinh doanh – VHG Group", S["3.1"]["p"][1], eco),
         "hop-tac": layout("hop-tac", "Hợp tác và liên hệ – VHG Group", S["5.3"]["p"][1], coop_page)}
for i, u in enumerate(UNITS): pages[u[1]] = layout(u[1], f"{u[2]} – VHG Group", S[u[0]]["p"][1], unit_page(i))
def keep(m):  # không ngắt dòng giữa các từ ghép trong tiêu đề
    t = m[0]
    for w in ("Việt Nam", "cơ hội", "thế giới", "bền vững", "nội thất"): t = t.replace(w, w.replace(" ", "\u00a0"))
    return t
pages = {k: re.sub(r"<h[123]>.*?</h[123]>", keep, h) for k, h in pages.items()}
for k, h in pages.items(): (ROOT / f"{k}.html").write_text(h, encoding="utf-8")
print("Đã tạo", len(pages), "trang")
