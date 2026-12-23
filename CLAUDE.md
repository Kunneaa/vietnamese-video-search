# vietnamese-video-search — hướng dẫn cho AI

Tìm khung hình video bằng câu tiếng Việt và tìm phụ đề ngoại tuyến giữ nguyên mốc thời gian. Ba phần chạy tách nhau: API FastAPI (`backend/`), giao diện React (`frontend/`), CLI tìm phụ đề (`shared/`).

- Chuẩn: **DevVault 2.0** (`.devvault.toml`: gate + `coverage_floor`; `AGENTS.md` là symlink tới file này) · Profile: **Data Science & AI** · Chuẩn chung: vault `~/Documents/DevVault/10-Standards/` (Coding Rules, Project Structure, Profile - Data Science & AI)
- Ghi chú dự án: vault `~/Documents/DevVault/20-Projects/vietnamese-video-search/` — đọc `vietnamese-video-search — MOC.md` trước khi làm
- Code graph (tạo khi cần, chạy từ gốc repo): `graphify extract . --code-only --out ~/.cache/devgraph/vietnamese-video-search`, rồi `graphify query|affected "…" --graph ~/.cache/devgraph/vietnamese-video-search/graphify-out/graph.json`

## Cấu trúc
```
shared/                               # cues.py (tìm câu phụ đề), search_subtitles.py (CLI), utils/ (mốc thời gian, chuẩn hoá tiếng Việt)
tests/                                # pytest cho shared/
backend/app/main.py                   # FastAPI: /api/v1/search, /api/v1/health, /static
backend/app/api/search.py             # tìm khung hình, hỏi đáp trên một khung, xuất CSV
backend/app/services/                 # đang dùng: llm_service (OpenAI, tuỳ chọn), rag_service, blip_service
backend/app/db/vector_db.py           # VideoEmbeddingIndex: dựng, nạp, tìm trên chỉ mục FAISS
backend/scripts/search_text_frame.py  # luồng tìm khung hình; API nạp file này theo đường dẫn
backend/embedding_model_2.py          # tạo embedding CLIP cho khung hình và vật thể
frontend/src/SimpleApp.tsx            # giao diện đang gắn ở main.tsx; App.tsx, pages/, components/, store/ chưa gắn
docker/                               # docker-compose.yml, hai Dockerfile giữ chỗ
```

## Lệnh
```bash
npm ci --ignore-scripts --prefix frontend      # cài frontend đúng lockfile, Node.js 24
npm --prefix frontend run dev                  # giao diện cổng 3000, chuyển /api sang cổng 8000
cd backend && uvicorn app.main:app --reload    # API cổng 8000; tìm khung hình cần chỉ mục, mô hình, dữ liệu cục bộ
python3 -m shared.search_subtitles "Hội An" < captions.jsonl
```
**Gate** = danh sách `gate` trong `.devvault.toml`: pytest của `tests/` kèm coverage `shared` (ngưỡng 80), build frontend (`tsc` rồi `vite build`). Phải xanh trước khi commit; CI `ci.yml` chạy đúng danh sách đó. Gate không kiểm `backend/`: sửa ở đó phải nêu cách đã kiểm. Không thêm `noqa`, `eslint-disable`, `@ts-ignore` mới để qua kiểm tra (R-54).

## Luật riêng
- Repo công khai: chỉ mục, mô hình, media, `.env`, khoá API và đường dẫn máy cá nhân không vào commit.
- Chạy backend từ thư mục `backend/`: đường dẫn `data/…` tính theo thư mục hiện tại.
- Chuẩn hoá tiếng Việt phải giữ dấu (`shared/utils/vn_text.py`); mốc thời gian phụ đề đổi qua `shared/utils/timecode.py`.
- `shared/` không import backend hay frontend; frontend chỉ gọi backend qua HTTP.
- Nạp video đang tắt trong `backend/app/main.py`; chưa bật lại được vì thiếu `app/db/database.py`, `app/db/repository.py`, `app/models/embedding_model.py`.
- `llm_service.py` gọi `openai.ChatCompletion.create`, hàm đã bỏ từ openai 1.0, còn `backend/requirements.txt` ghim `openai==1.107.1`: có `OPENAI_API_KEY` thì lời gọi vẫn lỗi trước khi gửi (đọc từ mã, chưa chạy), nên tách câu hỏi và sửa OCR theo luật dự phòng, hỏi đáp trên khung hình trả lỗi 500 như khi không có khoá. Sửa lời gọi này là bắt đầu gửi câu hỏi và ngữ cảnh ra ngoài.

## Khi viết code
1. Xác định code thuộc thư mục nào ở trên; không tạo thư mục cấp cao mới khi chưa hỏi.
2. Bậc thang tối giản (R-33): có cần không → repo đã có chưa → thư viện chuẩn → thư viện đã cài → mới viết bản ngắn nhất. Không trừu tượng hoá sớm (R-34).
3. Đúng phạm vi yêu cầu; việc khác thấy được → mục Tồn đọng của MOC.
4. Xong: chạy Gate, coverage không dưới `coverage_floor`; đổi hướng phụ thuộc giữa các thư mục → sửa `vietnamese-video-search — Architecture.md`.

## Skill và đường của việc
- Câu gọi → skill: **Bảng định tuyến** trong `~/Documents/DevVault/10-Standards/Project Lifecycle.md`. Không dùng `/simplify`, `/code-review`, `/init` thay cho skill `project-*`.
- Cỡ và rủi ro → đường S, M, L, H: bảng **Bốn đường** cùng note; đường M trở lên có vai `reviewer` soát diff trước khi commit. Vòng đời, quy ước chung: cùng note. Một phiên một việc.
- Dữ liệu riêng: `private_paths` trong `.devvault.toml` (`backend/data`, `uploads`, `media`).
- Việc phải có người duyệt: luật lõi toàn cục (`~/.claude/CLAUDE.md`).
