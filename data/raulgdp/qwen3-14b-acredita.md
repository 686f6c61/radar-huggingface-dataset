# raulgdp/qwen3-14b-acredita

## Resumen

ChatAcredita es un ajuste fino de Qwen3-14B-Instruct especializado en acreditación universitaria colombiana bajo el marco del Consejo Nacional de Acreditación (CNA). Lo desarrolla Raul Ernesto Gutierrez de Piñerez Reyes en la Escuela de Ingeniería de Sistemas y Computación (EISC) de la Universidad del Valle (Cali, Colombia). El modelo parte de los 14.768.307.200 parámetros del Qwen3-14B-Instruct original y se entrena mediante QLoRA NF4 sobre un corpus documental institucional de 233 documentos del CNA de la Universidad del Valle.

El problema que aborda es la consulta y síntesis de documentación de acreditación (autoevaluación, RAAC, resoluciones del MEN, reglamentos y lineamientos CNA), una tarea con vocabulario técnico muy específico y donde los modelos generalistas suelen responder de forma genérica o sin trazabilidad de fuente. El ajuste se realiza con un pipeline RAFT (Retrieval-Augmented Fine-Tuning) de segunda generación que genera 1.437 pares pregunta-respuesta sintéticos usando DeepSeek-R1-0528 como modelo teacher, con respuestas de 403 a 1.157 caracteres (media de 714) y marcas de trazabilidad del tipo `[Fuente: archivo.pdf]`.

Es relevante ahora porque demuestra un patrón reproducible de especialización de un modelo abierto de 14B en un dominio institucional concreto mediante QLoRA sobre una única A100 de 40 GB, y porque se publica con licencia Apache 2.0 y un ecosistema asociado (ChatAcredita PRO, con búsqueda híbrida BM25 + Qdrant y reranking) que lo sitúa como backbone de un sistema RAG multi-agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino QLoRA NF4 sobre Qwen/Qwen3-14B-Instruct |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en NF4 4-bit con doble cuantizacion (QLoRA); pesos publicados en safetensors (BF16); no se documentan GGUF ni otras variantes |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 59,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 14.768.307.200 parametros, inicializado desde Qwen/Qwen3-14B-Instruct. El ajuste se realiza con QLoRA en cuantizacion NF4 de 4 bits con doble cuantizacion, rango LoRA 16 y alpha 32, aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se entrenan 3 epocas con learning rate 2e-4, batch size 4 y acumulacion de gradiente 4 (batch efectivo 16), optimizador paged_adamw_8bit y precision BF16 sobre una NVIDIA A100 de 40 GB.

El pipeline RAFT v2 consta de tres fases. Primero, un corpus de 233 documentos del CNA de la Universidad del Valle (autoevaluacion, RAAC, resoluciones del MEN, reglamentos academicos, programaciones academicas y lineamientos CNA) con chunking semantico y deteccion de terminos tecnicos. Segundo, generacion sintetica de 1.437 pares QA con DeepSeek-R1-0528 como teacher via OpenRouter, con respuestas de 403 a 1.157 caracteres y trazabilidad de fuente; la distribucion tematica es 46 % acreditacion y factores CNA, 32 % otros documentos institucionales, 8 % programas academicos de Tecnologia, 8 % RAAC, 4 % resoluciones MEN y 2 % reglamentos. Tercero, filtrado RAG-VSD con tres umbrales (solapamiento lexico, similitud semantica en Qdrant y densidad de terminos CNA). Respecto al pipeline v1, que usaba un teacher propio de 350M preentrenado durante 38 horas en una RTX 4090, la v2 sustituye ese teacher por un modelo frontier y pasa de respuestas de unos 200 caracteres a una media de 714, ademas de incorporar trazabilidad de fuente.

## Capacidades

- Generacion de texto conversacional en espanol con formato de chat (apply_chat_template) y rol de sistema configurable.
- Consulta y sintesis de documentacion de acreditacion universitaria colombiana: factores CNA, autoevaluacion, RAAC, resoluciones del MEN, reglamentos y programaciones academicas.
- Respuestas con trazabilidad de fuente en el formato `[Fuente: archivo.pdf]`, aprendida durante el ajuste RAFT.
- Uso como backbone de LLM en sistemas RAG: el modelo esta disenado para operar con contexto recuperado (busqueda hibrida BM25 + embeddings densos y reranking en ChatAcredita PRO).
- Capacidad multilingue limitada al espanol segun los metadatos del modelo.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito, aunque el modelo base Qwen3-14B-Instruct pueda disponer de algunas de ellas.

## Casos de uso

- Atencion a equipos de autoevaluacion: responder consultas sobre los factores y caracteristicas del modelo de acreditacion del CNA citando los documentos institucionales correspondientes, lo que reduce el tiempo de busqueda manual en el corpus de 233 documentos.
- Preparacion de informes de renovacion de acreditacion (RAAC): generar borradores de secciones a partir de la documentacion existente, con marcas de fuente que permiten verificar cada afirmacion contra el PDF original.
- Asistente RAG interno para oficinas de calidad academica: integrar el modelo como agente de sintesis en un pipeline con recuperacion hibrida y reranking, de modo que las respuestas se fundamenten en fragmentos recuperados del corpus CNA.
- Formacion de personal nuevo: explicar conceptos del marco CNA (factores, caracteristicas, evidencias) en lenguaje claro a partir de los lineamientos oficiales, con un registro linguistico alto heredado del teacher frontier.
- Consulta de normativa interna: resolver preguntas sobre reglamentos academicos, resoluciones del MEN y programaciones academicas de la Universidad del Valle, un ambito donde un modelo generalista suele responder con informacion generica.
- Apoyo a la revision documental de programas academicos de Tecnologia: contrastar y resumir la documentacion de programas especificos, dado que el corpus de entrenamiento incluye un 8 % de pares QA de este tipo.
- Prototipado de asistentes institucionales en otras IES: servir como punto de partida para un reajuste con QLoRA sobre el corpus propio de otra universidad, aprovechando la receta RAFT v2 publicada y la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas del dominio CNA.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB solo para pesos (14.768.307.200 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere del orden de 32-40 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 15 GB para pesos; en 4 bits (GPTQ/AWQ, no publicados oficialmente para este modelo): unos 8-9 GB.
- GPU recomendadas: A100 40 GB o H100 para BF16; el entrenamiento se realizo en una unica A100 de 40 GB.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090, RTX 3090) sin cuantizacion; con cuantizacion de 4 bits podria caber en 24 GB, aunque no se distribuyen pesos GGUF oficiales.
- Opciones de despliegue: transformers con `device_map="auto"` segun la model card; vLLM, TGI o llama.cpp/Ollama requeririan conversion de pesos no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatAcredita (qwen3-14b-acredita) | 14,77 B | No disponible | Acreditacion CNA, Universidad del Valle, espanol | Apache 2.0 | Hugging Face, 342 descargas |
| Qwen/Qwen3-14B-Instruct (base) | 14,77 B | No disponible en la informacion | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| GPT-acredita-350M (RAFT v1, mismo autor) | 350 M | No disponible | Acreditacion CNA, registro linguistico muy in-domain | No disponible | No disponible en la informacion |

La comparacion con otros ajustes especializados en acreditacion universitaria colombiana no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre documentos de la Universidad del Valle; puede no generalizar a otras instituciones de educacion superior colombianas sin un ajuste adicional.
- El corpus cubre principalmente el periodo 2019-2026; documentos anteriores del CNA pueden no estar representados.
- No es un modelo de proposito general: su rendimiento fuera del dominio de acreditacion universitaria colombiana no ha sido evaluado.
- Las respuestas deben contrastarse con los documentos oficiales del CNA antes de tomar decisiones institucionales.
- Riesgo de alucinacion: aunque el entrenamiento RAFT fomenta la trazabilidad de fuente, las citas `[Fuente: archivo.pdf]` pueden ser incorrectas o inventadas y deben verificarse.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; el corpus institucional de una sola universidad puede introducir sesgos de perspectiva institucional.
- Limitacion idiomatica: los metadatos declaran solo espanol; el rendimiento en otros idiomas no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la condicion de modelo derivado de Qwen3-14B-Instruct obliga a revisar los terminos del modelo base.
- El modelo se distribuye en safetensors BF16 sin variantes GGUF, lo que complica el despliegue en hardware de consumo.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raulgdp/qwen3-14b-acredita
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/raulgdp/dataset-raft-cna-v2
- Repositorio ChatAcredita PRO: https://github.com/raulgdp/chatacredita-pro
- Consejo Nacional de Acreditacion (CNA): https://www.cna.gov.co/
