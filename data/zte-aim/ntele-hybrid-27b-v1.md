# ZTE-AIM/NTele-Hybrid-27B-v1

## Resumen

NTele-Hybrid-27B-v1 es un modelo de lenguaje de 27.356 millones de parámetros desarrollado por ZTE-AIM mediante ajuste fino supervisado sobre Qwen/Qwen3.8-27B. Su propuesta diferencial es combinar en una sola instancia dos capacidades: generación de texto libre y toma de decisiones estructuradas (clasificación en opciones, puntuación por niveles y respuestas sí/no) expuestas a través de endpoints separados de una API compatible con OpenAI.

El modelo se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones de atribución más allá de las habituales de dicha licencia, y emplea la arquitectura del modelo base Qwen (tag `qwen3_5` en el repositorio), presumiblemente un transformer denso con atención estándar, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

Su relevancia actual radica en que unifica tareas que habitualmente requieren dos modelos distintos (uno generativo y otro clasificador o enrutador), reduciendo el coste de despliegue e infraestructura. Los datos publicados por el autor muestran mejoras sobre el modelo base tanto en benchmarks de generación (GPQA Diamond, MATH500, AIME2025) como en el índice propietario Decision Index 0.3, donde supera a la referencia oficial Jev API 1.14.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8-27B; tag de repositorio `qwen3_5`) |
| Parámetros totales | 27.356.728.560 (27,36 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card (pesos publicados en safetensors, probablemente BF16/FP16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only denso de aproximadamente 27.000 millones de parámetros. No se especifica en la información disponible si el ajuste fino empleó RLHF, DPO u otra técnica de alineación; la model card únicamente indica que se trata de un fine-tune del modelo base. Tampoco se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se congelaron capas durante el ajuste.

La innovación principal no es arquitectónica sino de producto: el modelo incorpora una "cabeza" de decisión calibrada que se invoca mediante el endpoint `/v1/decisions` con una temperatura específica de 1,26964. Este endpoint acepta preguntas tipadas (`choice`, `score`, `yes_no`) con opciones o niveles definidos por el usuario y devuelve decisiones estructuradas, además de permitir recuperar los token IDs del prompt (`return_prompt_token_ids`) y versionar el formato (`prompt_format_version`). El despliegue recomendado es SGLang ≥ 0.5.20, lo que sugiere que el modelo se sirve con un runtime optimizado para decodificación especulativa y gestión de caché KV.

## Capacidades

- Generación de texto libre en formato conversacional mediante `/v1/chat/completions` (compatible con la API de OpenAI).
- Toma de decisiones estructuradas mediante `/v1/decisions`, con tres tipos de pregunta: elección entre opciones con nombre y descripción, puntuación en niveles ordenados y respuesta booleana sí/no.
- Razonamiento de conocimiento y comprensión del lenguaje, según las puntuaciones del Decision Index (45,62 en Knowledge & Reasoning y 70,49 en Language Understanding).
- Clasificación y recuperación (Retrieval & Classification: 64,34 en el índice).
- Automatización de herramientas y flujos (Tools & Automation: 79,69), lo que sugiere capacidad para enrutamiento y tool calling.
- Razonamiento matemático y científico (MATH500: 93,20; GPQA Diamond: 68,18; AIME2025: 40,00).
- Generación de código (LiveCodeBench-V6: 59,50).
- Seguimiento de instrucciones (IFEval: 87,34).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el endpoint de decisión permite clasificar cada mensaje entrante en equipos (billing, technical, sales) con una sola llamada, usando preguntas de tipo `choice` con descripciones de cada opción. La temperatura calibrada de 1,26964 está pensada para este escenario y evita tener que mantener un clasificador separado.
- Triaje con priorización: combinando preguntas `score` (nivel de frustración del cliente) y `yes_no` (¿necesita respuesta hoy?), el modelo devuelve en una única inferencia los metadatos necesarios para ordenar la cola de atención.
- Moderación y etiquetado de contenido: las preguntas de tipo `score` con niveles ordenados permiten graduar la severidad de un texto (por ejemplo, toxicidad de calmado a muy agresivo) sin entrenar un modelo específico.
- Asistentes conversacionales multi-turno: el endpoint de chat ofrece generación de texto con el rendimiento del modelo base, adecuado para atención al cliente o asistentes internos, siempre que la ventana de contexto real se confirme (no publicada).
- Generación de código asistida: con LiveCodeBench-V6 de 59,50 y soporte de tool calling implícito en la puntuación de Tools & Automation, puede integrarse en pipelines de CI/CD para generar parches, tests o explicaciones de errores.
- Resolución de problemas matemáticos y científicos: MATH500 de 93,20 y GPQA Diamond de 68,18 lo hacen apto para tutores automáticos o asistentes de investigación que requieran razonamiento paso a paso.
- Extracción de decisiones en formularios y encuestas: el endpoint de decisión puede mapear respuestas abiertas a categorías predefinidas (por ejemplo, motivos de baja de un servicio) con salida estructurada y reproducible.
- Evaluación automática de respuestas: usar preguntas `yes_no` o `score` para puntuar la calidad de respuestas generadas por otro modelo en un pipeline de RLHF o de control de calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card.

Decision Index 0.3 Public suite:

| Modelo | Índice público | Knowledge & Reasoning | Language Understanding | Retrieval & Classification | Tools & Automation | Arts & Human Taste |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 50,26 | 32,31 | 53,25 | 55,22 | 73,24 | 36,95 |
| Jev API 1.14 (referencia oficial) | 60,70 | 57,12 | 61,18 | 63,53 | 73,78 | 39,16 |
| NTele-Hybrid-27B-v1 | 63,25 | 45,62 | 70,49 | 64,34 | 79,69 | 57,89 |

Tareas de generación:

| Modelo | LiveCodeBench-V6 | GPQA Diamond | MATH500 | IFEval | AIME2025 |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 59,14 | 65,15 | 92,40 | 85,71 | 36,67 |
| NTele-Hybrid-27B-v1 | 59,50 | 68,18 | 93,20 | 87,34 | 40,00 |

Nota: el modelo supera al base en las cinco evaluaciones de generación y en el índice global, pero queda por debajo de Jev API 1.14 en Knowledge & Reasoning (45,62 frente a 57,12).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 55 GB solo para pesos, más caché KV y overhead del runtime; se recomienda un mínimo de 80 GB para contexto moderado.
- En cuantización de 8 bits: entorno a 28-30 GB de VRAM, viable en una RTX 6000 Ada (48 GB) o A6000.
- En cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados oficialmente): aproximadamente 15-16 GB, lo que permitiría ejecución en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: H100 80 GB, A100 80 GB o H200 para despliegue en BF16; A6000/RTX 6000 Ada para 8 bits; RTX 4090 para cuantizaciones de 4 bits.
- Opciones de despliegue: SGLang ≥ 0.5.20 es la opción recomendada por el autor; vLLM y TGI son alternativas plausibles al ser un transformer estándar, aunque no están documentadas en la model card. llama.cpp/Ollama requerirían conversión a GGUF, no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| NTele-Hybrid-27B-v1 | 27,36 B | No disponible | 63,25 | 68,18 | MIT | Hugging Face |
| Qwen3.8-27B (base) | ~27 B | No disponible | 50,26 | 65,15 | No disponible en la información | Hugging Face |
| Jev API 1.14 | No disponible | No disponible | 60,70 | No disponible | API propietaria | API pública |

La comparación con modelos de la misma categoría (por ejemplo, otros fine-tunes de Qwen de 27B o clasificadores dedicados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card contiene una nota interna del autor que advierte de una posible inconsistencia en la nomenclatura del modelo base ("Qwen3.8-27B" frente a "Qwen3.5-27B"); conviene verificar la revisión exacta antes de desplegar en producción.
- El endpoint de decisión requiere una temperatura calibrada concreta (1,26964); usar otros valores puede degradar la calidad de las decisiones.
- El rendimiento en Knowledge & Reasoning (45,62) es inferior al de la referencia Jev API 1.14 (57,12), por lo que no es la mejor opción para tareas que dependan de conocimiento factual profundo.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles; el riesgo de alucinación es el habitual en modelos de 27B sin RLHF documentado.
- La longitud de contexto no está especificada, lo que impide garantizar conversaciones multi-turno largas o procesamiento de documentos extensos.
- Aunque la licencia MIT permite uso comercial, el modelo base Qwen puede tener sus propias condiciones; conviene revisar la licencia de Qwen/Qwen3.8-27B antes de redistribuir.
- El modelo tiene muy poca tracción (159 descargas, 1 like) y fue creado en octubre de 2026, por lo que la validación comunitaria es escasa.
- No se publican pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/ZTE-AIM/NTele-Hybrid-27B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Snapshot oficial de Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/d9962113a1acc95c2d7522c2babfb989afbeb034/data/v03.json
- SGLang (runtime recomendado): https://github.com/sgl-project/sglang
