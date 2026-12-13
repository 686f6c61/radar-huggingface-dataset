# thrilokkotapati/movie-recommender-100k

## Resumen

Movie Recommender 100K es un sistema de recomendación de películas basado en búsqueda vectorial sobre ChromaDB, publicado por el usuario thrilokkotapati en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal entrenada: es un artefacto que empaqueta la configuración y el pipeline para construir una base de datos vectorial persistente a partir de los títulos y géneros del conjunto de datos MovieLens 100K. Un vectorizador TF-IDF convierte tanto las consultas en lenguaje natural como los registros de películas en vectores, y ChromaDB recupera los vecinos más cercanos mediante distancia coseno.

El sistema resuelve un problema acotado: permitir consultas en lenguaje natural del tipo "recomienda una película tensa de ciencia ficción con misterio" y devolver títulos con evidencia de similitud y valoraciones. La relevancia se apoya exclusivamente en metadatos de título y género, no en sinopsis ni argumentos, lo que limita intrínsecamente la calidad de las recomendaciones temáticas.

Es relevante como ejemplo didáctico de pipeline RAG ligero (TF-IDF más base de datos vectorial más interfaz Streamlit) y como referencia para quien quiera montar un recomendador reproducible sin infraestructura de GPU. No debe confundirse con un modelo generativo: no produce texto nuevo, no razona y no tiene parámetros entrenables en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de recuperación vectorial: vectorizador TF-IDF + índice ChromaDB con distancia coseno + reordenación secundaria por valoraciones de MovieLens |
| Parametros totales | no disponible (no es una red neuronal; el "modelo" es un índice vectorial y un vectorizador TF-IDF) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica; las consultas son cadenas cortas en lenguaje natural) |
| Tipos de cuantizacion | no aplica (no hay pesos de red neuronal que cuantizar) |
| Idiomas soportados | no disponible (los títulos y géneros de MovieLens 100K están mayoritariamente en inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible; el artefacto es una base de datos ChromaDB persistente generada localmente, no se sube como artefacto grande por defecto |

## Arquitectura y entrenamiento

El sistema no entrena una red neuronal. El script `train.py` descarga MovieLens 100K, extrae los títulos y géneros de las películas, ajusta un vectorizador TF-IDF sobre esos registros y construye un índice persistente en ChromaDB. En tiempo de consulta, la petición en lenguaje natural se transforma con el mismo vectorizador y se buscan los vecinos más próximos por distancia coseno; posteriormente, las valoraciones de MovieLens actúan como señal secundaria de ordenación.

La innovación técnica es mínima y deliberada: separación entre recuperación (similitud vectorial sobre metadatos) y reordenación (evidencia de ratings), más una interfaz Streamlit que muestra títulos, géneros, similitud y valoraciones. No hay RLHF, DPO ni ajuste fino; tampoco decodificación especulativa ni mecanismos de atención. El propio autor advierte que MovieLens 100K carece de sinopsis, por lo que la búsqueda no puede inferir temas argumentales ausentes del conjunto de datos y no se fabrican detalles de películas.

## Capacidades

- Recuperación de películas por consulta en lenguaje natural a partir de título y géneros.
- Búsqueda por similitud vectorial con distancia coseno sobre un índice ChromaDB persistente.
- Reordenación secundaria de resultados usando las valoraciones de usuarios de MovieLens 100K.
- Visualización de evidencia: título, géneros, puntuación de similitud y valoración asociada.
- Despliegue local reproducible mediante `pip install -r requirements.txt`, `python train.py` y `streamlit run app.py`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- No genera texto, no resume, no responde preguntas fuera del catálogo de películas indexado.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Prototipo educativo de recomendación semántica: sirve para demostrar en un curso o tutorial cómo combinar TF-IDF, una base de datos vectorial y una interfaz web sin necesidad de GPU ni de modelos generativos.
- Exploración de catálogo por género y título: un usuario puede escribir "comedia romántica de los noventa" y obtener títulos cuyo género y nombre se aproximan léxicamente a la consulta, con la valoración como criterio de desempate.
- Base para un recomendador híbrido: el índice ChromaDB puede alimentar una capa posterior de filtrado colaborativo o de un LLM que redacte explicaciones, usando las valoraciones ya integradas como señal.
- Evaluación de pipelines RAG ligeros: permite medir latencia de recuperación, calidad del ranking y comportamiento de la distancia coseno sobre metadatos escasos en un entorno controlado y reproducible.
- Demostración de despliegue local con Streamlit: útil para equipos que quieran validar el flujo completo (descarga de datos, indexación, consulta, visualización) antes de invertir en infraestructura mayor.
- Referencia de buenas prácticas sobre limitaciones de datos: el aviso explícito del autor sobre la ausencia de sinopsis en MovieLens 100K ejemplifica cómo documentar las fronteras de un sistema de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el sistema no ejecuta ningún modelo de red neuronal en GPU.
- GPU recomendadas: ninguna; funciona íntegramente en CPU.
- Cabe en cualquier equipo de consumo: el índice se construye sobre MovieLens 100K (aproximadamente 100.000 valoraciones y unos 1.700 títulos), un volumen manejable en memoria y disco convencionales.
- Opciones de despliegue: Streamlit para la interfaz, ChromaDB en modo persistente local; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del pipeline (TF-IDF más búsqueda de vecinos en un índice pequeño) se espera una latencia baja en CPU, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Sistema | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Movie Recommender 100K | TF-IDF + ChromaDB + ratings MovieLens | no aplica | no aplica | MIT | Hugging Face, índice generado localmente |
| Recomendadores neuronales sobre MovieLens (p. ej. NCF, LightGCN) | Redes neuronales de filtrado colaborativo | variable, típicamente millones | no aplica | habitualmente MIT o Apache-2.0 | Repositorios académicos y frameworks como RecBole |
| Recuperación densa con sentence-transformers + FAISS | Embeddings de frase + índice ANN | decenas de millones | 256-512 tokens | Apache-2.0 (modelos típicos) | Hugging Face, ampliamente desplegado |
| Búsqueda léxica BM25 (Elasticsearch, rank_bm25) | Recuperación por términos | no aplica | no aplica | Apache-2.0 / MIT | Bibliotecas y servicios maduros |

La comparación es orientativa: Movie Recommender 100K se sitúa en el extremo más simple del espectro (léxico y metadatos) frente a alternativas densas o neuronales que capturan semántica y patrones de usuario, a cambio de mayor complejidad y requisitos de cómputo.

## Limitaciones y advertencias

- Relevancia limitada por los datos: MovieLens 100K solo aporta títulos, géneros y valoraciones; no hay sinopsis, por lo que las consultas sobre temas argumentales no pueden resolverse con fiabilidad.
- TF-IDF es una representación léxica: no captura sinónimos ni paráfrasis que no compartan términos con los metadatos indexados.
- Sesgo del conjunto de datos: MovieLens 100K refleja los gustos y la demografía de sus usuarios originales, con posible infrarrepresentación de cine no anglófono y de estrenos recientes.
- Riesgo de resultados espurios: la similitud coseno sobre títulos y géneros puede devolver coincidencias superficiales que no satisfagan la intención de la consulta.
- Idiomas: no se declaran capacidades multilingües; los metadatos están en inglés, por lo que consultas en castellano pueden degradar la recuperación.
- Licencia MIT: permite uso comercial y modificación, pero el conjunto de datos MovieLens tiene sus propias condiciones de uso que deben respetarse por separado.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados; no es adecuado como componente crítico de producción sin validación propia.
- No es un modelo generativo: no debe presentarse como sustituto de un LLM para tareas de redacción, razonamiento o diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/thrilokkotapati/movie-recommender-100k
- ChromaDB: https://www.trychroma.com/
- MovieLens 100K (GroupLens): https://grouplens.org/datasets/movielens/100k/
- Streamlit: https://streamlit.io/
- scikit-learn (TF-IDF): https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction
