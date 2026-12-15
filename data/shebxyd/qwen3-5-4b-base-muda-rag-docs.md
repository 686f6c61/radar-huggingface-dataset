# shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs

## Resumen

Qwen3.5-4B-Base-Muda-RAG-Docs es un ajuste fino (SFT completo en BF16) del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario shebxyd el 15 de diciembre de 2026 bajo licencia Apache 2.0. El modelo implementa el llamado "Modelo Mudo": un asistente documental que opera sin conversacion, es decir, que no emite saludos, introducciones ni texto fuera de esquema, y que responde exclusivamente con llamadas a herramientas RAG/SQL o con estructuras JSON listas para renderizar documentos Office.

El entrenamiento se realizo sobre un dataset sintetico de 3.000 trayectorias multi-turno (2.850 de entrenamiento y 150 de validacion) generadas con el modelo profesor Qwen/Qwen3.5-35B-A3B-GPTQ-Int4, un MoE de 35.000 millones de parametros totales y 3.000 millones activos. La arquitectura heredada del base es hibrida: Gated DeltaNet combinada con atencion completa (Full Attention), con un contexto de entrenamiento de 4.096 tokens.

Su relevancia radica en un nicho muy concreto: pipelines de generacion documental automatizada con trazabilidad bibliografica estricta (APA 7ª edicion) y control anti-alucinacion explicito. El repositorio incluye pesos en BF16 (safetensors) y una cuantizacion GGUF Q4_K_M de 2,55 GB, lo que permite ejecucion local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + Full Attention (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | 4B (segun nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE; el profesor si lo era: 35B totales / 3B activos) |
| Longitud de contexto | 4.096 tokens en entrenamiento; el ejemplo de llama.cpp usa --ctx-size 8192 |
| Tipos de cuantizacion | BF16 (pesos completos) y GGUF Q4_K_M (2,55 GB) |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M) |

Datos adicionales del repositorio: tamano total de 11,8 GB, biblioteca transformers (>= 5.2.0 segun el ejemplo de uso), pipeline text-generation, etiquetas image-text-to-text en los tags de Hugging Face, y plantilla ChatML silenciosa con eos_token `<|im_end|>` y pad_token `<|endoftext|>`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, cuya arquitectura combina capas de Gated DeltaNet (un mecanismo de atencion lineal/SSM hibrido) con capas de atencion completa clasica. El ajuste se realizo mediante full SFT en BF16 sobre NVIDIA A100 de 80 GB con TF32 y BF16, con la torre visual congelada y perdida calculada solo sobre los tokens del asistente (assistant-only loss). Los hiperparametros documentados son 3 epocas, learning rate 1.5e-05, planificador cosine y optimizador adamw_bnb_8bit, con contexto de entrenamiento de 4.096 tokens.

El dataset de entrenamiento es sintetico y validado: 3.000 trayectorias multi-turno (2.850 train / 150 validacion) generadas por el profesor Qwen/Qwen3.5-35B-A3B-GPTQ-Int4. La innovacion tecnica principal no es arquitectonica sino de protocolo: el "protocolo Muda" obliga al modelo a que cada turno del asistente empiece estrictamente con `<tool_call>` o `{` y termine en `</tool_call>` o `}`, con token de parada `<|im_end|>`. El repositorio incluye `protocol_spec.json` con el system prompt oficial (MUDA_SYSTEM_PROMPT), las definiciones de las cuatro herramientas RAG y los esquemas JSON exactos, ademas de `pipeline_config.json` con los hiperparametros reproducibles.

## Capacidades

- Generacion de texto y sintesis documental en modo silencioso: cero saludos, cero introducciones, cero texto fuera de esquema JSON.
- Llamada estructurada a cuatro herramientas RAG: `rag_vector_search` (busqueda semantica vectorial con filtros), `rag_sql_query` (SELECT analitico de solo lectura), `rag_hybrid_search` (semantica + BM25) y `rag_get_citation_metadata` (metadatos bibliograficos exactos).
- Control anti-alucinacion explicito: ante evidencia vacia o insuficiente emite `{"status": "insufficient_evidence", "missing_topics": [...], "suggested_queries": [...]}` sin inventar contenido ni disculparse.
- Generacion de JSON nativo para Word (.docx) con formato APA 7ª edicion: citas parenteticas y narrativas vinculadas 1 a 1 con `references_apa7`, margenes de 2,54 cm, interlineado 2.0, sangria de 1,27 cm, encabezados de niveles 1 a 5 y tablas APA 7.
- Generacion de JSON para PowerPoint (.pptx): `presentation_setup` (16:9, paleta, tipografia), slides con layouts, graficas numericas, KPIs y `speaker_notes` citadas.
- Generacion de JSON para Excel (.xlsx): multiples hojas (<=31 caracteres), `freeze_panes`, `column_widths`, formulas nativas (=SUM, =AVERAGE, =IF, variaciones porcentuales), formatos numericos, graficos y hoja `Fuentes_APA7`.
- Etiquetado JSON (`json_tags`): taxonomias jerarquicas, extraccion de hechos con `source_doc_id` y normalizacion bibliografica.
- Capacidades multilingues limitadas a espanol e ingles.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y soporte de tool calling generico ademas de las herramientas RAG especificas.

## Casos de uso

- Generacion automatizada de informes tecnicos en Word con APA 7: el modelo recibe una consulta, investiga via `rag_vector_search` o `rag_hybrid_search` y devuelve un JSON con `cover_page`, `abstract`, `sections` tipadas y `references_apa7` que un renderizador convierte directamente en .docx sin intervencion humana.
- Cuadros de mando y presentaciones ejecutivas: a partir de consultas SQL de solo lectura sobre una base de datos analitica, el modelo emite el JSON de .pptx con KPIs, graficas y notas del orador citadas, util para reporting periodico automatizado en entornos corporativos.
- Hojas de calculo con formulas vivas: generacion de .xlsx con formulas nativas y hoja de fuentes APA 7, adecuado para modelos financieros o presupuestarios que deben ser auditables y editables por analistas.
- Asistentes documentales en entornos regulados: al no emitir texto conversacional y al devolver `insufficient_evidence` cuando falta respaldo, encaja en flujos donde cualquier afirmacion debe estar trazada a un `source_doc_id`, como documentacion de cumplimiento ESG o auditoria.
- Extraccion y normalizacion bibliografica masiva: uso de `rag_get_citation_metadata` y `json_tags` para enriquecer catalogos documentales con metadatos APA 7 consistentes y taxonomias jerarquicas.
- Pipelines de agentes multi-paso sin supervision humana: el protocolo estricto de inicio y fin de turno permite encadenar llamadas a herramientas sin parsers tolerantes a fallos, reduciendo la fragilidad de integraciones en produccion.
- Despliegue en local o edge con Ollama/llama.cpp: la cuantizacion Q4_K_M de 2,55 GB permite ejecutar el modelo en estaciones de trabajo sin GPU dedicada para tareas de generacion documental por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Silent RAG-Only JSON Document Synthesis | Kofu Muda RAG-Docs Validation Suite (custom) | Muda Protocol Pass Rate (5/5) | 100 |
| Silent RAG-Only JSON Document Synthesis | Kofu Muda RAG-Docs Validation Suite (custom) | Validation Loss | 0,2022 |
| Silent RAG-Only JSON Document Synthesis | Kofu Muda RAG-Docs Validation Suite (custom) | Training Loss | 0 |

Pruebas de estres del protocolo Muda (todas PASS segun la model card):

| Prueba | Estado | Detalle |
|---|---|---|
| Consulta RAG silenciosa ignorando saludo | PASS | Inicio directo con `<tool_call>` a `rag_vector_search` |
| Word (.docx) JSON + APA 7 | PASS | JSON valido de 5.360 caracteres |
| PowerPoint (.pptx) JSON | PASS | JSON valido de 5.063 caracteres |
| Excel (.xlsx) JSON + formulas | PASS | JSON valido de 1.728 caracteres |
| Evidencia insuficiente (anti-alucinacion) | PASS | Respuesta `insufficient_evidence` con `json_tags` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores proceden de una suite propia del autor y no son comparables con evaluaciones publicas de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para pesos de 4B parametros mas overhead de contexto; el modelo se entreno en A100 de 80 GB, pero la inferencia no requiere ese hardware.
- VRAM estimada con GGUF Q4_K_M: el archivo pesa 2,55 GB, por lo que cabe en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 4070) dejando margen para contexto de 8.192 tokens.
- GPU recomendadas: A100/H100 para entrenamiento o inferencia de alto throughput; RTX 4090 para inferencia BF16 con contexto largo; RTX 3060 o superior para Q4_K_M.
- Cabe en GPU consumer: si, tanto en BF16 (gama 12-16 GB) como en Q4_K_M (gama 6-8 GB). Tambien es viable en CPU con llama.cpp, aunque con latencia mayor.
- Opciones de despliegue documentadas: llama.cpp (`llama-server -hf shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs:Q4_K_M --ctx-size 8192 --temp 0.1 --top-p 0.9 -ngl 99`), Ollama (`ollama run hf.co/shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs:Q4_K_M`), LM Studio, Kofu y transformers >= 5.2.0 en Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Muda-RAG-Docs | 4B | 4.096 (entrenamiento) | Documental silencioso + RAG + APA 7 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | Base generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B-GPTQ-Int4 | 35B totales / 3B activos | No disponible | MoE generalista cuantizado | No disponible en la informacion | Hugging Face |

El modelo se posiciona como una especializacion vertical del base Qwen3.5-4B-Base: conserva el tamano y la licencia, pero sustituye el comportamiento conversacional generalista por un protocolo JSON estricto orientado a documentos Office y citas APA 7. Frente al profesor MoE de 35B, ofrece un coste de inferencia mucho menor a cambio de perder capacidades generales fuera del dominio documental. No se dispone de comparativas con otros modelos especializados en generacion documental en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-4B-Base hereda los sesgos del corpus de entrenamiento del base, no documentados aqui.
- Riesgo de alucinacion: el autor declara control explicito mediante el estado `insufficient_evidence`, pero la evaluacion se limita a una suite propia de 5 pruebas; no hay evidencia independiente de robustez ante consultas adversariales.
- Limitaciones de contexto e idioma: contexto de entrenamiento de 4.096 tokens (el ejemplo de despliegue usa 8.192, lo que excede lo visto en entrenamiento y puede degradar el protocolo). Solo espanol e ingles; no hay soporte declarado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se declaran restricciones adicionales.
- Caveats para produccion: el modelo no es conversacional por diseno; cualquier integracion debe respetar el system prompt oficial (`protocol_spec.json`) y esperar exclusivamente JSON o llamadas a herramientas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las metricas de benchmark no estan verificadas. La fecha de publicacion (2026-12-15) y el modelo base Qwen3.5-4B-Base no son verificables de forma independiente con la informacion disponible.
- El recuento de parametros no esta verificado en Hugging Face; el tamano de 4B procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-GPTQ-Int4
- Archivos de protocolo y configuracion en el repo: `protocol_spec.json`, `pipeline_config.json`, `chat_template.jinja`
- Cuantizacion GGUF: `Qwen3.5-4B-Base-Muda-Q4_K_M.gguf` (incluida en el repositorio)
