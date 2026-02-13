from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Conturning Project"
    DATABASE_URL: str = ""
    OPENAI_API_KEY: str = ""

    SEARCH_TOP_K: int = 100
    SEARCH_SCORE_THRESHOLD: float = 115

    GROK_API_URL: str = ""
    DEBUG: bool = False

    ES_HOST: str = "http://localhost:9200"
    EMBEDDING_MODEL_NAME: str = "nlpai-lab/KURE-v1"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()