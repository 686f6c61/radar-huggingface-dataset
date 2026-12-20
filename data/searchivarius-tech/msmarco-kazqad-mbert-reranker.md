# searchivarius-tech/msmarco-kazqad-mbert-reranker

## Resumen

El modelo `searchivarius-tech/msmarco-kazqad-mbert-reranker` es un cross-encoder de recuperación de información (reranker) desarrollado por searchivarius-tech, construido sobre el backbone multilingüe `google-bert/bert-base-multilingual-cased` (mBERT). Su función es puntuar pares consulta-pasaje para reordenar resultados de búsqueda en kazajo, un idioma con recursos limitados en el ecosistema de recuperación de información.

El modelo se entrenó en dos fases: primero con datos de ranking en inglés de MS MARCO, y después con datos del corpus KazQAD (Kazakh Open-Domain Question Answering Dataset), combinando juicios de relevancia originales con juicios derivados de respuestas anotadas (etiquetas positivas débiles). La arquitectura es un transformer encoder de tipo cross-encoder con 177,85 millones de parámetros, que procesa conjuntamente consulta y pasaje para emitir una puntuación escalar.

Su relevancia radica en que cubre un nicho poco atendido: el reranking de pasajes en kazajo dentro de pipelines de búsqueda y QA de dominio abierto. Se distribuye en formato safetensors con un wrapper de FlexNeuCORE que requiere `trust_remote_code=True` para su carga en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (cross-encoder, BERT-base multilingüe) |
| Parametros totales | 177.854.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por el backbone mBERT; típicamente 512 tokens, dato no confirmado en la información disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-classification |
| Modelo base | google-bert/bert-base-multilingual-cased |
| Tamano del repo | 0,7 GB |
| Requiere trust_remote_code | si (wrapper FlexNeuCORE) |
| Dependencia adicional | flexneucore==0.1.0 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en mBERT: toma la consulta y el pasaje como una secuencia conjunta y produce una única puntuación de relevancia (logit en la primera posición). A mayor puntuación, mayor relevancia en el ranking. El entrenamiento se realizó con FlexNeuART y la exportación con FlexNeuCORE.

El proceso de entrenamiento partió del backbone mBERT preentrenado, seguido de fine-tuning con datos de ranking de MS MARCO en inglés. Posteriormente se aplicó fine-tuning con datos de KazQAD. La ejecución final se inicializó desde un modelo archivado de 2023 que ya había pasado por un fine-tuning con KazQAD usando juicios basados en respuestas. El conjunto final de entrenamiento de KazQAD combina dos exportaciones generadas a partir de la misma ejecución de candidatos BM25-mix + Model 1: por un lado, los juicios de relevancia originales (QRELs) a nivel de pasaje distribuidos con KazQAD; por otro, juicios derivados de respuestas, donde FlexNeuART marca un pasaje como relevante si contiene alguna de las respuestas cortas anotadas para la pregunta, mediante búsqueda de subcadena insensible a mayúsculas. Estas coincidencias aportan etiquetas positivas débiles.

## Capacidades

- Reranking de pasajes para consultas en kazajo mediante puntuación de pares consulta-pasaje.
- Clasificación de pares de texto (pipeline `text-classification`), devolviendo una puntuación escalar por par.
- Integración en pipelines de recuperación de dos etapas (recuperación inicial con BM25 u otro retriever + reranking con este cross-encoder).
- Soporte multilingüe potencial heredado del backbone mBERT, aunque el modelo está entrenado y orientado específicamente al kazajo.
- Compatibilidad con FlexNeuART y FlexNeuCORE para servidores de ranking.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda web en kazajo: reordenar los resultados de una primera etapa de recuperación (por ejemplo, BM25) para mejorar la precisión en las primeras posiciones del ranking, usando el cross-encoder sobre los candidatos recuperados.
- Sistemas de pregunta-respuesta de dominio abierto en kazajo: seleccionar los pasajes más relevantes de un corpus antes de extraer o generar la respuesta, aprovechando el entrenamiento con KazQAD y sus juicios basados en respuestas.
- Asistentes de atención al ciudadano en Kazajistán: localizar pasajes relevantes en bases de conocimiento oficiales para responder consultas sobre servicios, normativa o trámites.
- Búsqueda documental interna: reordenar fragmentos de documentos de una organización en kazajo para facilitar la localización de información en herramientas de búsqueda corporativa.
- Evaluación de sistemas de recuperación: usar las puntuaciones del modelo como componente de un baseline de IR en kazajo dentro de experimentos reproducibles (el dataset de entrenamiento está publicado como `kazqad-ir-baselines-data`).
- Integración en servidores de ranking con FlexNeuART/FlexNeuCORE: desplegar el modelo como etapa de reranking dentro de la infraestructura de recuperación del proyecto, con la dependencia `flexneucore==0.1.0`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 177,85 millones de parámetros en precisión completa (fp32), el peso ocupa aproximadamente 0,7 GB; en fp16/bf16 rondaría 0,35 GB, más el sobrecoste de activaciones y memoria del runtime (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo es apto para GPUs de consumo y de datacenter (por ejemplo, RTX 3090/4090, A100, H100), aunque no hay datos oficiales de rendimiento.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (estimación, sin datos oficiales).
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `flexneucore==0.1.0`; servidor de ranking de FlexNeuART 1.3.0. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| searchivarius-tech/msmarco-kazqad-mbert-reranker | 177,85 M | no disponible | Reranking cross-encoder en kazajo | no disponible | Hugging Face |
| google-bert/bert-base-multilingual-cased | 177,85 M | no disponible | Backbone multilingüe (encoder) | no disponible | Hugging Face |
| Otros rerankers multilingües basados en mBERT | no disponible | no disponible | Reranking | no disponible | no disponible |

La comparativa se limita al backbone del que deriva y a la categoría genérica de rerankers multilingües; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite el uso comercial; conviene consultar al autor antes de usarlo en producción.
- Riesgo de alucinación: al ser un cross-encoder que solo puntúa pares, no genera texto, pero sus puntuaciones pueden ser poco fiables fuera del dominio de entrenamiento (KazQAD/MS MARCO).
- Etiquetas positivas débiles: parte del entrenamiento usa coincidencia de subcadenas con respuestas anotadas, lo que puede introducir ruido en las etiquetas y sesgar el modelo hacia pasajes que contienen literalmente las respuestas.
- Cobertura de idioma: entrenado específicamente para kazajo; el rendimiento en otros idiomas no está documentado.
- Dependencia de código remoto: requiere `trust_remote_code=True` y el paquete `flexneucore==0.1.0`, lo que añade superficie de confianza y una dependencia externa en el entorno de inferencia.
- Longitud de contexto no documentada: no se confirma el límite exacto de tokens por par consulta-pasaje.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria observable.
- Fecha de creación/actualización en metadatos (2026-12-20): dato tal cual aparece en el Hub, sin verificación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/searchivarius-tech/msmarco-kazqad-mbert-reranker
- Dataset de entrenamiento: https://huggingface.co/datasets/searchivarius-tech/kazqad-ir-baselines-data
- Repositorio FlexNeuART: https://github.com/searchivarius-tech/FlexNeuART
- Repositorio FlexNeuCORE: https://github.com/searchivarius-tech/FlexNeuCORE
- Paper KazQAD (LREC-COLING 2024): https://aclanthology.org/2024.lrec-main.843/
- Paper FlexNeuART (NLP-OSS 2020): https://aclanthology.org/2020.nlposs-1.6/
- Paper TREC 2019 Deep Learning Track: https://arxiv.org/abs/2003.07820
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
