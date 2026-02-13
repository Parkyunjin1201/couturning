# Conturning





## 🛠 Tech Stack

### **Core**

* **Language:** Python 3.12
* **Backend:** FastAPI
* **Frontend:** React19 + vite
* **Database:** MySQL & Elasticsearch

### **AI & Search**

* **Search Engine:** Elasticsearch (Nori Analyzer 적용)
* **Legacy Vector DB:** FAISS (Migration Source)
* **Models:** Whisper (STT), Embedding Models (BERT score evaluation)

---

## ⚠️ Legacy Version Notice

**React 16 및 MUI(Material UI)** 환경이 필요한 경우 아래 브랜치를 이용하시기 바랍니다.

* **Branch:** `feature/legacy-migration`
* **Pull Method:** `git pull origin feature/legacy-migration`
* **Setup:** 설정 방법은 아래의 기본 가이드와 동일합니다.

---


## ⚙️ Prerequisites (Must Read)

### **1. Elasticsearch Nori 플러그인 설치**

본 프로젝트는 한국어 형태소 분석을 위해 `nori` 분석기를 사용합니다. **반드시** 아래 명령어를 통해 플러그인을 설치한 후 서버를 재시작해야 합니다.

```bash
# Elasticsearch 설치 경로의 bin 폴더에서 실행
./elasticsearch-plugin install analysis-nori
```

### **2. Poetry (Backend)**

```bash
# Poetry 설치
powershell -Command "iwr https://install.python-poetry.org -OutFile install-poetry.py; python install-poetry.py"

# 가상환경 설정 및 라이브러리 설치
cd backend
poetry config virtualenvs.create false
poetry install --no-root

# 주의: 라이브러리 추가 시 반드시 poetry add를 사용하세요. (pip 사용 금지)
```

### **3. Frontend Setup (NPM)**

```bash
cd frontend
npm install
```

---

## Data Migration (FAISS to ES)

현재 시스템은 로컬 기반의 FAISS 인덱스를 Elasticsearch로 통합하여 검색 효율성을 높였습니다.

1. **Source:** `legal_search_assets/*.index` (FAISS) 및 `*_metadata.json`
2. **Process:** 벡터 데이터와 텍스트 데이터를 결합하여 ES 인덱스 생성
3. **Target:** Elasticsearch `dense_vector` 및 `text` (Nori 적용) 필드

### **마이그레이션 실행**

ES 서버를 실행한 상태에서 아래 스크립트를 1회 실행하여 데이터를 삽입합니다.

```bash
cd backend
python gen_es_index.py
```

---

## 🏃 Execution

### **Backend Server**

```bash
cd backend
python manage.py
```

### **Frontend Server**

```bash
cd frontend
npm install
npm run dev
```