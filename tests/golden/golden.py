"""Chụp kết quả lọc phụ đề của `shared` trên một luồng câu cố định. Đổi mã mà mốc lệch là cách tìm câu đã đổi."""

import json
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from shared.search_subtitles import run
from shared.utils.timecode import to_seconds
from shared.utils.vn_text import normalize_vn


def decomposed(text):
    """Cùng chữ nhưng mỗi dấu là một ký tự riêng (NFD)."""
    return unicodedata.normalize("NFD", text)


TIMECODES = [
    "00:00",
    "3:04.5",
    "00:59.999",
    "00:01,020",
    "59:59,9",
    "1:02:03.004",
    "00:00:07,25",
    "123456:00:01",
    " 01:30\n",
    "",
    "7",
    "00:60",
    "60:00",
    "1:60:00",
    "02:02.0001",
    "00:01;5",
    "-1:00",
    "1234567:00:00",
]
TEXTS = ["ĐÀ NẴNG", decomposed("ĐÀ NẴNG"), "Đà\t Nẵng\n", "MÁ, mà, ma", "Straße", "Tập １", "  "]
# Câu thứ tư cố ý ở dạng NFD: mã phải in lại nguyên văn, nên golden.txt cũng giữ đúng các byte đó.
CUES = [
    ("00:01,020", "00:03", "Chào mừng bạn đến Hà Nội"),
    ("00:03", "00:05.5", "HÀ NỘI mùa thu"),
    ("00:05.5", "00:08", "ha noi khong dau"),
    ("00:08", "00:11", decomposed("Rời Hà Nội vào Đà Nẵng")),
    ("01:00:00", "01:00:02,5", "Cầu Rồng,  Đà   Nẵng"),
    ("01:00:02,5", "01:00:04", "Phố cổ Hội An"),
]
LINES = [json.dumps({"start_ts": start, "end_ts": end, "text": text}) for start, end, text in CUES]
QUERIES = ["Hà Nội", "hà  nội", "ha noi", decomposed("đà nẵng"), "Nẵng", "cổ hội", "Huế", "   "]
BROKEN = {
    "không phải JSON": "00:03 mùa thu",
    "thiếu trường": '{"text": "mùa thu", "start_ts": "00:03"}',
    "sai kiểu": '{"text": "mùa thu", "start_ts": 3, "end_ts": "00:05"}',
    "sai mốc thời gian": '{"text": "mùa thu", "start_ts": "00:03", "end_ts": "00:75"}',
    "kết thúc khi chưa bắt đầu": '{"text": "mùa thu", "start_ts": "00:03", "end_ts": "00:03"}',
}


def described(text):
    return f"{text!r} ({len(text)} ký tự)"


def seconds(timecode):
    try:
        return round(to_seconds(timecode), 6)
    except ValueError:
        return "không hợp lệ"


def search(title, query, lines):
    print(f"{title}, tìm {described(query)}:")
    try:
        run(query, lines, sys.stdout)
    except ValueError as error:
        print(f"lỗi: {error}")


for timecode in TIMECODES:
    print(f"mốc {timecode!r} = {seconds(timecode)}")
for text in TEXTS:
    print(f"chuẩn hoá {described(text)} = {described(normalize_vn(text))}")
for query in QUERIES:
    search("cả luồng", query, LINES)
search("luồng hỏng ở dòng 3", "Hà Nội", [*LINES[:2], "{"])
for title, line in BROKEN.items():
    search(f"dòng 2 {title}", "mùa thu", [LINES[0], line])
