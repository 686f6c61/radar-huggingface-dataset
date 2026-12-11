# NYSgpt/44b-reranker-mini

## Resumen

44b-reranker-mini es un modelo de reordenamiento (reranker) de tipo cross-encoder desarrollado por NYSgpt, afinado a partir de `cross-encoder/ms-marco-MiniLM-L-6-v2`. Su funcion es puntuar pares consulta-documento para reordenar resultados de recuperacion de informacion, con un enfoque declarado hacia documentos cientificos y literatura revisada por pares. Con 22,7 millones de parametros, es un modelo muy ligero pensado para la segunda etapa de pipelines RAG y motores de busqueda.

El modelo se distribuye en formato safetensors, es compatible con la libreria sentence-transformers y con Text Embeddings Inference (TEI), y esta marcado como compatible con endpoints de Hugging Face. Su licencia es CC BY-NC 4.0, lo que restringe el uso comercial, y el acceso al repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Por su tamano y arquitectura, no es un modelo generativo ni un LLM: no produce texto, sino una puntuacion de relevancia por par. Resulta relevante para equipos que necesiten un reranker barato y rapido en dominios academicos, aunque la informacion publicada sobre su entrenamiento y evaluacion es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (MiniLM-L6, 6 capas) |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre `cross-encoder/ms-marco-MiniLM-L6-v2`, un transformer BERT MiniLM de 6 capas y 384 dimensiones ocultas. En un cross-encoder, la consulta y el documento se concatenan en una unica entrada y el modelo emite una puntuacion de relevancia, lo que permite capturar interacciones token a token entre ambos, a costa de requerir una pasada por par candidato.

La model card no documenta el volumen de tokens de entrenamiento, la composicion del dataset de afinamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en un reranker). Tampoco se especifican hiperparametros, funcion de perdida ni metodologia de minado de negativos. La unica informacion disponible es el modelo base y el dominio declarado (documentos cientificos y peer review). Todo lo demas debe considerarse no disponible.

## Capacidades

- Puntuacion de relevancia consulta-documento para reordenamiento en dos etapas (retrieval + rerank).
- Afinado declarado para documentos cientificos y literatura revisada por pares.
- Integracion con sentence-transformers mediante la clase CrossEncoder.
- Compatibilidad con Text Embeddings Inference (TEI) para despliegue en servidor.
- Compatibilidad declarada con endpoints de Hugging Face.
- No genera texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- RAG sobre repositorios academicos: recuperar candidatos con un retriever denso o BM25 y reordenarlos con este cross-encoder para mejorar la precision de los pasajes que se envian al LLM generador.
- Busqueda bibliografica interna: reordenar resultados de un corpus de papers y preprints priorizando los mas relevantes para una consulta tecnica concreta.
- Filtrado de citas y referencias: puntuar pares de fragmentos para detectar si una referencia respalda una afirmacion en un proceso de verificacion.
- Asistencia a revision por pares: clasificar y ordenar fragmentos candidatos de literatura relacionada para ayudar al revisor a localizar trabajos previos.
- Reordenamiento en motores de documentacion tecnica: mejorar el orden de resultados en buscadores internos de documentacion cientifica o normativa.
- Evaluacion de pipelines de retrieval: usar las puntuaciones del modelo como referencia para comparar retrievers y estrategias de chunking en experimentos.
- Segunda etapa en sistemas de preguntas y respuestas: descartar pasajes irrelevantes antes de la generacion, reduciendo coste y alucinaciones del modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (22,7 M de parametros, aproximadamente 91 MB de pesos); en FP16 alrededor de 45 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, e incluso en CPU para cargas moderadas.
- GPU recomendadas: no requiere GPU de datacenter; A100 o H100 solo tendrian sentido para servir muchas peticiones concurrentes.
- Opciones de despliegue: sentence-transformers (CrossEncoder), Text Embeddings Inference (TEI), endpoints de Hugging Face; no hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un coste por par muy bajo en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NYSgpt/44b-reranker-mini | 22,7 M | no disponible | Cientifico / peer review | CC BY-NC 4.0 | Gated |
| cross-encoder/ms-marco-MiniLM-L6-v2 | aprox. 22,7 M | 512 tokens (segun model card del original) | Web / MS MARCO | Apache 2.0 | Abierto |
| BAAI/bge-reranker-base | aprox. 278 M | 512 tokens | General | MIT | Abierto |
| cross-encoder/ms-marco-MiniLM-L12-v2 | aprox. 33 M | 512 tokens | Web / MS MARCO | Apache 2.0 | Abierto |

La comparativa se limita a parametros y licencia; no hay datos de rendimiento publicados para 44b-reranker-mini que permitan contrastar metricas como nDCG o MRR frente a estas alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que complica la automatizacion de descargas en CI/CD.
- Ausencia total de documentacion sobre datos de entrenamiento, idiomas y evaluacion; no es posible verificar la calidad del afinamiento.
- Al derivar de MS MARCO, el modelo puede arrastrar sesgos del corpus original y un dominio limitado fuera del ambito cientifico.
- Riesgo de puntuaciones poco calibradas fuera de distribucion; conviene validar con un conjunto propio antes de produccion.
- Longitud de contexto no declarada; el modelo base original suele limitarse a 512 tokens, por lo que documentos largos deben trocearse.
- Sin datos de benchmarks, no hay evidencia publica de mejora frente al modelo base.
- No apto para generacion de texto ni para tareas fuera del ranking de pares.

## Enlaces

- Hugging Face: https://huggingface.co/NYSgpt/44b-reranker-mini
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Libreria sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
