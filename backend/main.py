import os
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv

# sys.path에 프로젝트 루트 추가하여 backend 패키지 임포트 안정성 확보
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# 환경 변수 로드 (.env)
load_dotenv(dotenv_path=os.path.join(project_root, ".env"))
load_dotenv(dotenv_path=os.path.join(current_dir, ".env"))

from backend.routers import convert

app = FastAPI(title="BizTalk Tone Converter API")

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(convert.router, prefix="/api")

# Health Check 엔드포인트
@app.get("/health")
def health_check():
    return {"status": "ok"}

# 프론트엔드 정적 파일 서빙
frontend_dir = os.path.join(project_root, "frontend")

# 정적 파일 마운트 (우선순위를 뒤로 미루고, index.html은 루트경로에서 서빙)
if os.path.exists(frontend_dir):
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

    # 루트 경로 / 접속 시 index.html 반환
    @app.get("/")
    def read_root():
        index_path = os.path.join(frontend_dir, "index.html")
        if os.path.exists(index_path):
            return FileResponse(index_path)
        return {"message": "Frontend index.html not found"}
