# sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1

## Resumen

Domyn-Edge-4B-Turkish-Legal-QA-v1 es un ajuste fino (fine-tuning) supervisado del modelo base `domyn/Domyn-Edge-Teacher-IF-delooped` (3.930 millones de parametros, licencia Apache-2.0), especializado en dominio juridico turco. Lo publica el usuario sinanelms y resuelve el problema de adaptar un modelo pequeno de proposito general a preguntas y respuestas legales en turco, con enfasis en la legislacion turca vigente (codigo penal, civil, de procedimiento, etc.).

El modelo se ha entrenado mediante LoRA de segunda etapa (r=64, lora_alpha=128) sobre un subconjunto equilibrado y sin fuga de datos de 24.000 registros del dataset `sinanelms/hukukisorularV2`, compuesto por 21.500 ejemplos de 10 leyes turcas fundamentales, 1.570 pares de QA limpios y 930 ejemplos de razonamiento y prevencion de alucinaciones. Los pesos LoRA se han fusionado en BF16, dando un checkpoint de 3.93B parametros con licencia Apache-2.0.

Su relevancia actual radica en que demuestra que un modelo de menos de 4B parametros, especializado con datos de calidad y tecnicas de anti-alucinacion, puede superar en tareas juridicas turcas a alternativas de mayor tamano en benchmarks especificos (TRLawBench, arena de modelos pequenos), con velocidades de inferencia superiores a 100 tok/s en cuantizacion Q5_K_M. Se distribuye tambien en versiones GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con codigo custom `domynedge` (atencion con `torch.nn.attention.varlen`) |
| Parametros totales | 3.928.787.968 (3.93B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `max_seq_len=1536`) |
| Tipos de cuantizacion | BF16 (original), GGUF Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (original), GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `domynedge` del modelo base `Domyn-Edge-Teacher-IF-delooped`, un transformer decoder-only con atencion variable-length (`torch.nn.attention.varlen`), lo que requiere PyTorch >= 2.10 y `trust_remote_code=True` para cargarlo con transformers. El ajuste fino se realizo con LoRA de rango 64 y alpha 128 sobre 252 capas lineales (66,06M parametros entrenables), con dropout 0.05, durante 750 pasos con batch efectivo de 32 y longitud maxima de secuencia de 1536 tokens, tasa de aprendizaje 1e-4.

El entrenamiento se ejecuto en una NVIDIA A100-SXM4 de 40 GB durante 3621,18 segundos (aproximadamente una hora), con un pico de VRAM de 33,86 GB. El dataset de entrenamiento (`stage2_train_24k`) se construyo con muestreo estratificado y sin fuga de datos a partir de 10 leyes turcas fundamentales, e incluye ejemplos especificos de razonamiento juridico y de prevencion de alucinaciones. Los pesos LoRA se fusionaron en BF16 para producir el checkpoint final. No se menciona en la informacion disponible el uso de RLHF o DPO en esta version.

## Capacidades

- Generacion de texto en turco con registro juridico formal y estructura argumentativa (hechos, fundamentos, conclusion).
- Respuesta a preguntas sobre legislacion turca: codigo penal (TCK), codigo civil, procedimiento civil (HMK), entre otras materias.
- Razonamiento juridico multi-paso: aplicacion de articulos, concurso de delitos, condiciones de aplicacion de normas.
- Prevencion de alucinaciones mediante ejemplos especificos de entrenamiento orientados a reducir invenciones normativas.
- Formato conversacional con plantilla de chat (`apply_chat_template`) y soporte de modo sin razonamiento explicito (`enable_thinking=False`).
- Capacidad de integracion en pipelines RAG (se han publicado resultados con `bge-reranker-v2-m3-turkish-legal` y una base de articulos legales).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistencia juridica a profesionales: el modelo responde consultas sobre articulos concretos del TCK, HMK u otros codigos, con estructura de respuesta razonada, adecuado para despachos que necesitan un primer borrador rapido en turco.
- Atencion al ciudadano en portales legales: integrado en un chatbot que responde preguntas frecuentes sobre derechos y procedimientos, con la ventaja de que el modelo cabe en una GPU consumer y responde a mas de 100 tok/s en Q5_K_M.
- Generacion de borradores de escritos y dictamenes: el modelo produce texto juridico estructurado en turco que un abogado puede revisar y adaptar, gracias a su entrenamiento sobre 21.500 ejemplos de 10 leyes.
- Sistemas RAG sobre bases de legislacion: los resultados publicados muestran que al combinarlo con recuperacion de articulos (`kanun_maddeleri.db`) y un reranker turco, la tasa de parseo sube a 72/72 y reduce la tasa de alucinacion del 85,37% al 94,28% (segun la metrica reportada).
- Investigacion academica en NLP juridico turco: sirve como baseline pequeno y reproducible (Apache-2.0) para comparar tecnicas de fine-tuning, LoRA y anti-alucinacion en dominio legal.
- Despliegue en entornos con recursos limitados: las versiones GGUF Q4_K_M y Q5_K_M permiten ejecucion en CPU o GPU de gama media mediante llama.cpp u Ollama, util para prototipos y demos locales.
- Filtrado y clasificacion de consultas legales: el modelo puede etiquetar o reformular preguntas de usuarios antes de enviarlas a un sistema mayor, aprovechando su velocidad de inferencia (100,06 tok/s en Q5_K_M).

## Benchmarks y rendimiento

Resultados publicados en la model card (Small-Model Arena Stage 2, 120 tareas y 500 ejemplos de validacion):

| Modelo | Val BPB (antes -> despues) | Val PPL (FT) | MCQ (26) | Si/No (24) | QA Exact Art F1 | RAFT Art F1 | CJK / Repeticion |
|---|---:|---:|---:|---:|---:|---:|---:|
| Domyn-Edge-4B-v1 (este modelo) | 0.91077 -> 0.56728 | 2.7812 | 23/26 (88,46%) | 18/24 (75,00%) | 0.5542 | 0.6329 | 1 |
| Gemma4-E2B-v4 | 1.38309 -> 0.54775 | 3.7438 | 21/26 (80,77%) | 19/24 (79,17%) | 0.5116 | 0.6265 | 2 |
| Qwen3-4B-2507-v4 | 1.20076 -> 0.60115 | 3.4647 | 22/26 (84,62%) | 17/24 (70,83%) | 0.5116 | 0.6133 | 2 |

TRLawBench (97 preguntas OSYM, sin RAG):

| Version | Aciertos | Porcentaje |
|---|---:|---:|
| Base sin ajuste (Not-Think) | 25/97 | 25,77% |
| Stage 2 GGUF Q5_K_M / Q4_K_M | 34/97 | 35,05% (+9,28 puntos) |
| Stage 2 GGUF Q8_0 | 32/97 | 32,99% (+7,22 puntos) |

Benchmark juridico turco de 649 casos (sin OSYM, Q5_K_M):

| Modelo | LawChatAI (No-RAG) | Enes Bilgi (100) | Enes Vaka (100) | Legal-NLI (150) | MMLU Derecho (227) | Puntuacion general | Velocidad (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base sin ajuste | 0,00% (parse 0/72) | 39,00% | 45,00% | 12,00% | 33,04% | 25,81% | 24,31 |
| Domyn-Edge-4B v1 (Q5_K_M) | 7,48% | 82,00% | 88,00% | 33,33% | 59,47% | 54,06% | 100,06 |
| Qwen3-4B-2507 v4 (Q5_K_M) | 6,48% | 80,00% | 92,00% | 58,67% | 66,96% | 60,82% | 53,94 |
| Qwen3-4B-2507 v5 (Q5_K_M) | 3,89% | 76,00% | 94,00% | 56,67% | 63,00% | 58,71% | 122,92 |

Resultados RAG (LawChatAI HMK, 72 casos, con `bge-reranker-v2-m3-turkish-legal`): recall de articulo obligatorio del 5,88% (sin RAG, parse 68/72) al 6,71% (con RAG, parse 72/72, 159,38 tok/s); la tasa de alucinacion pasa del 85,37% al 94,28% (metrica tal como se reporta en la model card).

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 7,9 GB de pesos, por lo que requiere del orden de 10-12 GB de VRAM con overhead de activaciones y cache KV.
- Cuantizacion Q8_0: en torno a 4,2 GB; Q5_K_M: en torno a 2,8 GB; Q4_K_M: en torno a 2,4 GB (estimaciones segun el tamano del repositorio y los formatos GGUF habituales).
- GPU recomendadas: A100 40GB o H100 para entrenamiento y evaluacion completa; RTX 4090 (24 GB) para BF16; RTX 3090, 4080 o 4070 Ti para cuantizaciones GGUF.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q5_K_M o Q4_K_M; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: transformers (>= 2.10 de PyTorch y `trust_remote_code=True`) para BF16; llama.cpp y Ollama para GGUF; vLLM y TGI no estan documentados para esta arquitectura custom en la informacion disponible.
- Rendimiento medido: 100,06 tok/s en Q5_K_M (frente a 24,31 tok/s del modelo base) y 159,38 tok/s en configuracion RAG segun la model card.
- Entrenamiento de referencia: A100-SXM4 40GB, pico de 33,86 GB de VRAM, 3621,18 segundos para 750 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion general (649 casos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | 3,93B | no disponible | 54,06% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | ~4B | no disponible | 60,82% | no disponible en la informacion | Hugging Face (GGUF) |
| Qwen3-4B-2507-Turkish-Legal-QA-v5 | ~4B | no disponible | 58,71% | no disponible en la informacion | Hugging Face (GGUF) |
| Gemma4-E2B-v4 | no disponible | no disponible | no disponible en la tabla de 649 casos | no disponible | Hugging Face |

El modelo destaca en la categoria "Enes Bilgi" (82,00%, primer puesto entre los modelos comparados) y en velocidad (100,06 tok/s), mientras que las variantes Qwen3-4B obtienen mejor puntuacion global y mejor rendimiento en Legal-NLI y MMLU Derecho.

## Limitaciones y advertencias

- Entrenado exclusivamente en turco; no se garantiza un comportamiento correcto en otros idiomas.
- Especializado en derecho turco; no debe usarse para asesoramiento juridico en otras jurisdicciones.
- Riesgo de alucinacion persistente: la propia model card reporta tasas elevadas de alucinacion en configuracion sin RAG (85,37%) y solo mejora parcial con RAG.
- El rendimiento en LawChatAI sin RAG es bajo (7,48% de parseo correcto), lo que sugiere fragilidad en formatos de respuesta muy estructurados.
- Requiere `trust_remote_code=True` y una version reciente de PyTorch (>= 2.10) por la arquitectura custom `domynedge`; esto limita la compatibilidad con algunos frameworks de inferencia.
- El contexto maximo no esta documentado; el entrenamiento uso `max_seq_len=1536`, por lo que secuencias mas largas pueden degradar la calidad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no sustituye la supervision de un profesional del derecho; conviene incluir avisos legales y validacion humana en produccion.
- El dataset de entrenamiento tiene 24.000 registros, un volumen moderado que puede limitar la cobertura de materias legales menos representadas.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para flujos que las requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1
- Version GGUF: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped
- Modelo comparable Qwen3-4B-2507 v4: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Modelo comparable Qwen3-4B-2507 v5: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
