from elasticsearch import Elasticsearch
from sentence_transformers import SentenceTransformer
from app.common.config import settings
from loguru import logger
import json

class LegalESSearch:
    def __init__(self, categories):
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL_NAME, device="cpu")
        self.es = Elasticsearch(settings.ES_HOST)
        self.categories = categories
        
        self.model_dims = self.model.get_sentence_embedding_dimension()

    def search(self, category, query_text, top_k=None):
        if top_k is None:
            top_k = settings.SEARCH_TOP_K

        try:
            count_res = self.es.count(index=category)
            logger.debug(f"[{category}] 인덱스 내 실제 문서 총 개수: {count_res['count']}")
            if count_res['count'] == 0:
                logger.warning(f"[{category}] 인덱스에 데이터가 하나도 없습니다!")
                return []
        except Exception as e:
            logger.error(f"인덱스 확인 실패: {str(e)}")
            return []

        if category not in self.categories:
            logger.error(f"[{category}]는 유효한 카테고리가 아닙니다.")
            return []

        query_vector = self.model.encode(query_text).tolist()

        search_query = {
            "size": top_k,
            "query": {
                "bool": {
                    "should": [
                        {
                            "multi_match": {
                                "query": query_text,
                                "fields": ["summary^1.5", "feature"],
                                "boost": 1.0 
                            }
                        }
                    ]
                }
            },
            "knn": {
                "field": "embedding_vector",
                "query_vector": query_vector,
                "k": top_k,
                "num_candidates": top_k * 2,
                "boost": 2.0 
            }
        }

        try:
            response = self.es.search(index=category, body=search_query)
            
            results = []
            hits = response['hits']['hits']
            logger.debug(f"ES Raw Hits Count: {len(hits)}") 

            for hit in hits:
                score = hit['_score']
                doc_id = hit['_id']
                
                if score < settings.SEARCH_SCORE_THRESHOLD:
                    logger.warning(f"필터링됨: 점수 {score} < 임계값 {settings.SEARCH_SCORE_THRESHOLD}")
                    continue

                source = hit['_source']
                res_meta = {
                    'db_idx': int(source.get('db_idx', 0)),
                    'summary': source.get('summary'),
                    'feature': source.get('feature'),
                    'source': source.get('source'),
                    'rrf_score': round(float(score), 4), 
                    'cosine_similarity': round(float(score), 4)
                }
                results.append(res_meta)

            return results

        except Exception as e:
            logger.error(f"ES 검색 중 예외 발생: {str(e)}")
            return []