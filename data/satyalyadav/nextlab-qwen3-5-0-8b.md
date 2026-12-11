# satyalyadav/nextlab-qwen3.5-0.8b

## Resumen

Next Lab Qwen3.5-0.8B es un ajuste fino completo en BF16 del modelo base Qwen/Qwen3.5-0.8B, desarrollado por satyalyadav en el marco del ASU Next Lab. Está diseñado específicamente para respuesta a preguntas fundamentada (grounded question answering) y RAG conversacional local sobre el corpus interno del Next Lab. El modelo parte de una arquitectura transformer de 752 millones de parámetros (0,8B) y hereda la ventana de contexto del modelo base Qwen3.5.

El problema que resuelve es concreto: cuando se le proporcionan pasajes de contexto recuperados mediante búsqueda híbrida (BM25 + densa), el modelo responde con hechos verificables, cita correctamente las fuentes y se niega de forma honesta cuando la información no está en el contexto. Sobre el modelo base sin RAG, la mejora en precisión estricta pasa del 4,3% al 72,9% en un conjunto de evaluación de 70 preguntas con recuperación fija. Es relevante ahora porque demuestra que un modelo de menos de 1B de parámetros, cuantizado en 8 bits y ejecutable en una GPU de portátil con 4 GB de VRAM, puede ofrecer un rendimiento de RAG fundamentado competitivo frente a baselines LoRA.

El repositorio incluye tanto los pesos BF16 en safetensors como un GGUF cuantizado Q8_0 de 775 MB para inferencia local con llama.cpp. La licencia es Apache 2.0. El corpus de entrenamiento es privado por restricciones de derechos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3.5-0.8B) |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q8_0 (8 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) en BF16 sobre Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), una arquitectura transformer decoder-only de 752 millones de parametros. El entrenamiento se realizo en el cluster Sol de ASU Research Computing e incorpora varias innovaciones tecnicas: funcion de perdida de media de tokens por ventana de acumulacion, ponderacion calibrada del primer token, ejemplos de rechazo con negativos duros no conflictivos, ejemplos de atribucion con dos entidades y fusion en espacio de pesos (weight-space merging) lineal de tres checkpoints de la misma wave.

La receta multi-semilla (`ftok=3.0` mas negativos duros no conflictivos, 3 semillas) alcanzo una media de 48,7/70 (69,5%) con reproducibilidad exacta a nivel de bit (resultados 50, 49, 47 y una media de 10,0/11 rechazos honestos). El modelo esta calibrado intencionadamente para declinar preguntas factuales que no puede sustentar con el contexto suministrado, lo que se confirma con una puntuacion closed-book de 2/70 (0/59 en preguntas respondibles).

## Capacidades

- Generacion de texto y respuesta a preguntas fundamentada en contexto recuperado (grounded QA).
- RAG conversacional multi-turno sobre un corpus documental.
- Citacion valida de fuentes: 54/54 citas validas en el conjunto de evaluacion.
- Rechazo honesto calibrado: 9/11 rechazos correctos ante preguntas no respondibles con el contexto.
- Atribucion de entidades (ejemplos de dos entidades en el entrenamiento).
- Integracion con pipelines de recuperacion hibrida (BM25 + densa).
- Inferencia local en llama.cpp mediante GGUF Q8_0.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No dispone de capacidades multimodales, de audio ni de vision segun la informacion disponible.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente de documentacion interna: el modelo responde preguntas sobre un corpus privado de notas y articulos, citando los pasajes recuperados y rechazando preguntas fuera de alcance, lo que lo hace adecuado para bases de conocimiento corporativas donde la honestidad es critica.
- RAG local en portatil: con el GGUF Q8_0 (775 MB, ~1 GB de VRAM) se puede desplegar un asistente conversacional completo en una GPU de 4 GB, sin conexion a servicios en la nube, ideal para entornos con requisitos de privacidad.
- Atencion al cliente con base de conocimiento: integrado en un pipeline de busqueda hibrida, gestiona conversaciones multi-turno respondiendo solo con informacion verificada del corpus y escalando cuando no puede responder.
- Verificacion de hechos con citas: su tasa de citas validas del 100% en evaluacion lo hace util para flujos donde cada afirmacion debe ir respaldada por una fuente concreta.
- Investigacion academica sobre RAG: sirve como referencia reproducible (receta multi-semilla con resultados bit-exactos) para estudiar el efecto del ajuste fino frente a RAG puro en modelos pequenos.
- Filtrado y triaje de consultas: su calibracion para rechazar preguntas no sustentadas permite usarlo como primera capa que decide si una consulta puede responderse con el corpus disponible antes de derivarla a un humano o a un modelo mayor.
- Prototipado rapido de asistentes conversacionales: al ser Apache 2.0 y caber en hardware de consumo, permite iterar sobre pipelines RAG sin costes de infraestructura.

## Benchmarks y rendimiento

Evaluacion de desarrollo de 70 preguntas con recuperacion fija (busqueda hibrida BM25 + densa, top 5 notas, decodificacion greedy, grading de hecho requerido + cita valida + rechazo honesto):

| Modelo | Precision estricta dev | Respondibles | Rechazos honestos | Citas validas | Closed-book respondibles |
|---|---:|---:|---:|---:|---:|
| Base Qwen3.5-0.8B (sin RAG) | 3/70 (4,3%) | 1/59 | 2/11 | — | 1/59 |
| Base Qwen3.5-0.8B + RAG | 38/70 (54,3%) | 30/59 | 8/11 | 54/54 (100%) | 1/59 |
| Baseline LoRA inicial (media) | 42,1/70 (60,2%) | 35,0/59 | 7,1/11 | 100% | 0-2/59 |
| **Este modelo** | **51/70 (72,9%)** | **42/59** | **9/11** | **54/54 (100%)** | **0/59** |

Intervalo de confianza bootstrap pareado al 95% frente a Base + RAG: [+8,6, +28,6] puntos porcentuales (+18,6 puntos). La receta multi-semilla promedia 48,7/70 (69,5%) con resultados 50, 49, 47 y una media de 10,0/11 rechazos honestos. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 1,5 GB para los pesos (752M parametros x 2 bytes) mas overhead de activaciones y cache KV; se recomienda al menos 4-6 GB.
- VRAM para GGUF Q8_0: aproximadamente 1 GB, segun el autor, en una GPU de portatil con 4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas para Q8_0 (portatiles con GPU dedicada); para BF16 se recomienda al menos 6-8 GB (RTX 3060, RTX 4060 o superiores). En A100/H100 el modelo es sobredimensionado para su tamano.
- Cabe en GPU consumer: si, tanto en Q8_0 como en BF16 en GPUs de gama media.
- Opciones de despliegue: llama.cpp (llama-server) para GGUF; transformers con `device_map="auto"` para BF16; compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision dev (RAG fijo) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Next Lab Qwen3.5-0.8B (este) | 752M | no disponible | 51/70 (72,9%) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-0.8B base + RAG | 752M | no disponible | 38/70 (54,3%) | Apache 2.0 (base) | Hugging Face |
| Baseline LoRA inicial (media) | 752M | no disponible | 42,1/70 (60,2%) | no disponible | no disponible |

La comparativa se limita a los baselines reportados por el autor en la misma evaluacion. No se dispone de datos de benchmarks estandar que permitan comparar con otros modelos de 0,8B de la competencia (Llama 3.2 1B, Gemma 3 1B, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado exclusivamente para ingles; no se documenta soporte multilingue.
- Requiere contexto recuperado: sin RAG, el modelo esta calibrado para rechazar preguntas factuales (closed-book 0/59), por lo que no es adecuado como modelo de conocimiento general.
- El corpus de entrenamiento es privado por derechos de terceros no resueltos, lo que limita la reproducibilidad completa del ajuste.
- Riesgo de alucinacion: aunque el grading exige hechos y citas validas, un modelo de 0,8B puede generar atribuciones incorrectas fuera del conjunto de evaluacion; no se han publicado tasas de alucinacion en dominios abiertos.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen3.5-0.8B, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el corpus subyacente no es redistribuible, lo que puede afectar a la defensa legal si el modelo reproduce fragmentos del corpus.
- Evaluacion limitada a 70 preguntas de un unico dominio; el rendimiento en otros corpus o idiomas no esta validado.
- No se documenta soporte de tool calling, agentes multi-paso ni modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satyalyadav/nextlab-qwen3.5-0.8b
- Repositorio de codigo, pipeline RAG y asistente local: https://github.com/asu-nextlab/nextlab-rag
- Documentacion del asistente local: https://github.com/asu-nextlab/nextlab-rag/blob/main/docs/local-assistant.md
- Dataset del corpus (acceso restringido): https://huggingface.co/datasets/satyalyadav/nextlab-corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
