# timo893131/bge-small-en-v1.5-paperrag

## Resumen

`timo893131/bge-small-en-v1.5-paperrag` es un modelo de embeddings de frases obtenido mediante fine-tuning de `BAAI/bge-small-en-v1.5` sobre preguntas sinteticas generadas a partir de 120 articulos de arXiv de las categorias cs.CL y cs.IR. Lo desarrolla el usuario timo893131 como componente de recuperacion densa del sistema RAG paper-agent, y su objetivo es mejorar la recuperacion de pasajes relevantes en corpus de literatura cientifica.

El modelo parte de la arquitectura BERT de BAAI, con 33,36 millones de parametros y una dimension de embedding de 384 (heredada de bge-small-en-v1.5). El entrenamiento se realizo con 1.898 tripletas (pregunta, pasaje positivo, negativo duro) durante 3 epocas y 176 segundos en una GPU T4 de Kaggle, lo que lo convierte en un ajuste ligero y reproducible.

Su relevancia es sobre todo metodologica: el autor publica resultados honestos que muestran que la mejora en MRR@10 sobre el conjunto de test (0,362 a 0,398 en recuperacion densa) no es estadisticamente significativa, y que con un reranker cross-encoder los resultados son identicos. Por ello, el sistema paper-agent mantiene por defecto el modelo base. Es un ejemplo util de evaluacion rigurosa con intervalos de confianza en el fine-tuning de recuperadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base de BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de bge-small-en-v1.5; la model card no la explicita) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension de embedding | no disponible en la model card (heredada de bge-small-en-v1.5) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder BERT pequeno (33,36 M de parametros) inicializado desde `BAAI/bge-small-en-v1.5` y afinado con `CachedMultipleNegativesRankingLoss`, batch de 64, learning rate 2e-5 y 3 epocas. Los datos consisten en 1.898 tripletas de pregunta, pasaje y negativo duro. Las preguntas se generaron con Qwen2.5-1.5B-Instruct en modo greedy a partir de fragmentos de secciones de articulos, y se filtraron despues. Los negativos duros se extrajeron de otros articulos con una similitud inferior al 95% de la del positivo (estrategia TopK-PercPos).

La particion se hizo por articulo para evitar fuga de informacion: 120 articulos para entrenamiento, 15 para validacion y 25 para test, sin solapamiento. La mejor epoca se selecciono por MRR@10 en validacion. Las consultas deben ir precedidas del prefijo de instruccion de bge: `Represent this sentence for searching relevant passages: `. No se documenta el numero total de tokens de entrenamiento, la composicion completa del corpus mas alla de las categorias cs.CL y cs.IR, ni si hubo etapas adicionales de RLHF o DPO (no aplicables en un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases y pasajes para recuperacion densa (dense retrieval).
- Similitud semantica entre consultas y fragmentos de articulos cientificos en ingles.
- Busqueda dentro de corpus de literatura cientifica (arXiv, cs.CL y cs.IR en el entrenamiento).
- Integracion en pipelines RAG como recuperador de primera etapa, combinable con BM25 en esquemas hibridos.
- Compatibilidad con `text-embeddings-inference` y endpoints, segun los tags del repositorio.
- Soporte de normalizacion de embeddings (`normalize_embeddings=True`) para similitud coseno.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento explicito: es exclusivamente un encoder de recuperacion.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Recuperacion de pasajes en asistentes de revision bibliografica: indexar secciones de articulos de arXiv y recuperar los fragmentos mas relevantes para una pregunta del investigador, usando el prefijo de instruccion de bge y similitud coseno sobre embeddings normalizados.
- Primera etapa de un pipeline RAG hibrido: combinar las puntuaciones densas del modelo con BM25 y aplicar despues un reranker cross-encoder, esquema en el que el autor midio MRR@10 de 0,493 (hibrido) y 0,531 (hibrido con reranker).
- Busqueda semantica en repositorios internos de documentacion tecnica en ingles: el modelo cabe en 0,1 GB y puede desplegarse en CPU para indexar y consultar miles de fragmentos con baja latencia.
- Clasificacion y deduplicacion de fragmentos por similitud: usar los embeddings para agrupar pasajes casi identicos o detectar duplicados en corpus cientificos.
- Filtrado de candidatos antes de un LLM: reducir el numero de pasajes que se envian al modelo generador, disminuyendo coste y latencia en sistemas de preguntas y respuestas sobre papers.
- Evaluacion comparativa de estrategias de recuperacion: al estar publicado el codigo y los resultados del fine-tuning, sirve como referencia reproducible para medir el impacto de negativos duros y del prefijo de instruccion en dominios cientificos.
- Prototipado en entornos con recursos limitados: al entrenarse en una T4 en 176 segundos y ocupar 0,1 GB, es adecuado para experimentar con fine-tuning de recuperadores en hardware de consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test: 82 preguntas respondibles sobre 25 articulos no vistos, con fragmentos por secciones. Fuente: `results/finetune` del repositorio paper-agent.

| Recuperacion | MRR@10 base | MRR@10 fine-tuned | IC 95% pareado de la diferencia |
|---|---|---|---|
| Densa | 0,362 | 0,398 | −0,032 a +0,101 |
| Hibrida (BM25 + densa) | 0,469 | 0,493 | −0,015 a +0,063 |
| Hibrida + reranker cross-encoder | 0,531 | 0,531 | identicos |

En validacion, el MRR@10 paso de 0,577 a 0,615. El autor indica explicitamente que la mejora en test no es estadisticamente significativa y que con reranker los resultados son identicos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion, ya que el modelo no genera texto.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (33,36 M de parametros, aproximadamente 0,13 GB de pesos) y menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el propio autor entreno en una NVIDIA T4. Funciona tambien en CPU para cargas moderadas.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en Raspberry Pi para indexacion por lotes pequena.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag del repositorio), integracion en pipelines con FAISS, Chroma, Qdrant o pgvector. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR@10 en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timo893131/bge-small-en-v1.5-paperrag | 33,36 M | no disponible | 0,398 (densa) / 0,493 (hibrida) | MIT | Hugging Face (0 descargas) |
| BAAI/bge-small-en-v1.5 (base) | 33,36 M | no disponible | 0,362 (densa) / 0,469 (hibrida) | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | no disponible en la informacion | no disponible | no evaluado en el test del autor | MIT | Hugging Face |
| Modelos tipo e5-small o gte-small | no disponible en la informacion | no disponible | no evaluado en el test del autor | variable | Hugging Face |

La comparativa directa solo es posible con el modelo base, que es el unico con el que el autor reporta resultados en el mismo conjunto de test. Para el resto de alternativas no hay datos en la informacion disponible.

## Limitaciones y advertencias

- La mejora de rendimiento no es estadisticamente significativa: el intervalo de confianza del 95% de la diferencia en MRR@10 densa incluye el cero (−0,032 a +0,101).
- Con reranker cross-encoder, el fine-tuning no aporta ninguna mejora (0,531 en ambos casos), por lo que el sistema original mantiene el modelo base por defecto.
- Entrenado exclusivamente en ingles y en el dominio de articulos de arXiv (cs.CL y cs.IR); el rendimiento fuera de ese dominio o en otros idiomas no esta evaluado.
- Corpus de entrenamiento pequeno (1.898 tripletas, 120 articulos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste al estilo de pregunta generado por Qwen2.5-1.5B-Instruct.
- Las preguntas sinteticas pueden no reflejar la distribucion real de consultas de usuarios.
- Riesgo de alucinacion no aplicable directamente (no genera texto), pero si de recuperar pasajes irrelevantes cuando la consulta cae fuera del dominio.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-small-en-v1.5, tambien MIT.
- Modelo con 0 descargas y 0 likes en Hugging Face; no hay validacion externa de la comunidad.
- No se documentan sesgos especificos ni evaluaciones de robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timo893131/bge-small-en-v1.5-paperrag
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio del sistema paper-agent: https://github.com/timo893131/paper-agent
- Resultados del fine-tuning: https://github.com/timo893131/paper-agent/tree/main/results/finetune
