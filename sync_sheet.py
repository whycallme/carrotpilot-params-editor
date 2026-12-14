"""구글 시트(전체 파라미터 + 기술상세) → index.html 의 SHEETDESC 로 내장한다. 몇 번 돌려도 결과가 같다.

사용: python sync_sheet.py [시트.xlsx 경로]   (없으면 공개 시트를 xlsx 로 내려받음)
- 시트가 우선: 설정 페이지 맨 위에 '시트 상세' 패널을 그리고, 당근웹 설명은 접어서 참고로 남긴다.
- 시트 기본값/범위가 carrot_settings.json(WEBDESC)과 다르면 목록만 출력한다(자동 덮어쓰기 없음).
- 의존: openpyxl
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import io, json, re, urllib.request
from pathlib import Path
import openpyxl

SHEET_ID = "1e3CKI6X6aSWZZOcMILmUWEQ0moDI_mcC"
URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=xlsx"
page = Path(__file__).with_name("index.html")
s = page.read_text(encoding="utf-8")
raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else urllib.request.urlopen(URL).read()
wb = openpyxl.load_workbook(io.BytesIO(raw), data_only=True)


def sheet(prefix):
    return next(wb[n] for n in wb.sheetnames if n.startswith(prefix))


def t(v):
    v = "" if v is None else str(v).strip()
    return "" if v == "-" else v


data = {}
for r in sheet("(기본)").iter_rows(min_row=2, values_only=True):
    if not r[1]:
        continue  # 섹션 제목 행
    data[t(r[1])] = {k: v for k, v in zip(
        ("s", "n", "r", "u", "d", "m"), (t(r[0]), t(r[2]), t(r[3]), t(r[4]), t(r[5]), t(r[6]))) if v}

for r in sheet("(부분)").iter_rows(min_row=2, values_only=True):
    if not r[0] or not r[1]:
        continue  # 그룹 제목 행
    tech = {k: v for k, v in zip(
        ("src", "conv", "f", "dep", "chain", "df", "rng"), (t(c) for c in r[1:8])) if v}
    data.setdefault(t(r[0]), {})["x"] = tech

# 당근웹 값과 비교(출력만)
m = re.search(r"^const WEBDESC=(\{.*\});$", s, re.M)
web = json.loads(m.group(1))
for p, d in sorted(data.items()):
    x, w = d.get("x", {}), web.get(p)
    if not w:
        continue
    if "df" in x and "df" in w and str(w["df"]) != x["df"]:
        print(f"기본값 불일치 {p}: 시트 {x['df']} / 당근웹 {w['df']}")
    if "rng" in x and "min" in w and "max" in w:
        mm = re.fullmatch(r"(-?[\d.]+)\s*[~～-]\s*(-?[\d.]+)", x["rng"])
        if mm and (float(mm[1]), float(mm[2])) != (float(w["min"]), float(w["max"])):
            print(f"범위 불일치 {p}: 시트 {x['rng']} / 당근웹 {w['min']}~{w['max']}")

line = "const SHEETDESC=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";"
if re.search(r"^const SHEETDESC=.*;$", s, re.M):
    s = re.sub(r"^const SHEETDESC=.*;$", lambda _: line, s, flags=re.M)
else:
    s = s.replace(m.group(0), m.group(0) + "\n" + line, 1)
page.write_text(s, encoding="utf-8")
print(f"SHEETDESC {len(data)}개 (기술상세 {sum('x' in d for d in data.values())}개)")
