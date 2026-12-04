# tcjszy/PatentSQL-Qwen2.5-Coder-7B-GGUF

## Resumen

PatentSQL-Qwen2.5-Coder-7B es un modelo especializado en text-to-SQL y generación de Query DSL para Elasticsearch, orientado al dominio de datos de patentes chinas. Lo desarrolla el usuario de Hugging Face tcjszy y parte del modelo base Qwen/Qwen2.5-Coder-7B-Instruct, sobre el que se aplica un ajuste fino supervisado con Unsloth, QLoRA de 4 bits y enmascaramiento de pérdida solo en la respuesta. Su propósito es resolver la traducción de preguntas de negocio en chino a consultas ejecutables sobre dos motores: MySQL 8.0 (con JOINs, funciones de ventana y cálculos de tasas) y Elasticsearch 8.x (con `multi_match`, `bool`, `terms` y `date_histogram`).

El modelo tiene 7.615.616.512 parámetros y se distribuye tanto en formato original (safetensors) como en GGUF cuantizado Q4_K_M de 4,68 GB, lo que permite ejecución en CPU sin GPU. Está pensado para despliegue privado en entornos empresariales con datos sensibles de patentes, y declara soporte para chino e inglés.

Su relevancia actual radica en que demuestra que un ajuste fino pequeño y dirigido sobre un modelo de 7B puede elevar drásticamente la tasa de ejecución correcta en tareas de text-to-SQL de dominio específico, según los datos de evaluación del propio autor, y en que ofrece una alternativa ligera y desplegable en local frente a soluciones propietarias de generación de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB); pesos originales en safetensors (bfloat16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct, sin modificaciones estructurales. El ajuste se realizó mediante SFT con Unsloth, QLoRA de 4 bits y Response-Only Loss Masking, de modo que la pérdida se calcula únicamente sobre la respuesta generada y no sobre el prompt. El entrenamiento se apoya en el dataset publicado por el mismo autor, `tcjszy/cn-patent-text2sql-es-dataset`, construido a partir de 100.000 registros de patentes chinas públicas y desidentificadas.

La innovación principal no es arquitectónica sino de formato de salida: el modelo produce primero una cadena de razonamiento en chino (etiquetas think) donde descompone el criterio de negocio y localiza los campos, y después emite un bloque de código SQL o JSON ejecutable. Además, se documenta su integración con componentes de agente externos: enrutado de intención entre MySQL y Elasticsearch, barreras de seguridad antiinyección (prohibición de escrituras, bloqueo de inyección multi-sentencia, `LIMIT` automático y lista blanca de 42 campos en ES) y un pipeline de autorreparación de errores con try-catch.

## Capacidades

- Generación de SQL para MySQL 8.0: consultas multi-tabla con JOIN, decodificación de enums y jerga de negocio, cálculo de tasas de concesión y validez, y funciones de ventana.
- Generación de Query DSL para Elasticsearch 8.x: búsquedas `multi_match` con pesos, exclusiones booleanas con `bool`, agregaciones de facetado con `terms` y `date_histogram`.
- Razonamiento explícito previo a la respuesta mediante etiquetas think, con descomposición del criterio de negocio en chino.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Coder-Instruct.
- Capacidad de operar como componente de un agente multi-paso, con enrutado de intención y reparación de errores.
- Capacidades multilingües limitadas a chino e inglés.
- Generación de texto y código general, además de la especialización en consultas.

## Casos de uso

- Asistencia a analistas de patentes: el modelo traduce preguntas en lenguaje natural ("cuántas invenciones válidas hay en Guangdong") a SQL ejecutable sobre el repositorio interno de patentes, reduciendo la dependencia de conocimiento SQL.
- Búsqueda semántica sobre Elasticsearch: genera el DSL necesario para búsquedas ponderadas por título, resumen y campos de clasificación IPC, con agregaciones por fecha y por categoría para paneles de análisis.
- Agente conversacional de datos internos: integrado con enrutado MySQL/ES y barreras de seguridad, permite a usuarios no técnicos consultar datos de patentes en producción sin riesgo de escrituras accidentales.
- Enriquecimiento de pipelines ETL: el modelo puede generar consultas de extracción y agregación reutilizables para procesos batch de informes periódicos de propiedad industrial.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local (incluso en CPU con GGUF Q4_K_M), permite procesar datos de patentes sensibles sin enviarlos a servicios externos.
- Generación de informes automatizados: combinado con un orquestador, produce consultas y resultados para informes de vigilancia tecnológica o estudios de libertad de operación.
- Formación y prototipado: sirve como base para equipos que quieran construir su propio text-to-SQL de dominio con un modelo pequeño y ajustable.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un conjunto de evaluación independiente (120 preguntas de SQL sobre patentes y 40 de DSL de Elasticsearch, ejecutadas contra una base real de 20.000 patentes chinas públicas):

| Evaluacion | Base Qwen2.5-Coder-7B | PatentSQL-7B (SFT) | PatentSQL-7B + Agent |
|---|---|---|---|
| Tasa de SQL valido | 70,83% | 96,67% | 96,67% |
| Exactitud de ejecucion SQL (EX) | 17,5% | 87,5% | 87,5% |
| Cumplimiento de lista blanca ES | 67,5% | 100,0% | 100,0% |
| Consistencia de ejecucion ES | 2,5% | 77,5% | 77,5% |
| Latencia media (ms) | 2269,2 | 2041,7 | 2197,4 |

El autor atribuye la mayor parte de los errores restantes a comparación estricta de columnas (más del 50% de los fallos SQL), diferencias en alias de agregaciones ES y ambigüedad en límites temporales en chino. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 15-16 GB de VRAM para los 7.615 millones de parámetros.
- Cuantización Q4_K_M (GGUF): alrededor de 4,7 GB de memoria, ejecutable en CPU sin GPU.
- GPU recomendadas: A100, H100 o RTX 4090 para la versión sin cuantizar; RTX 3090/4090 o incluso GPUs de 8-12 GB con cuantizaciones más agresivas.
- Cabe en GPU de consumo: sí, especialmente en formato GGUF Q4_K_M.
- Opciones de despliegue: Ollama (comando documentado `ollama run hf.co/tcjszy/PatentSQL-Qwen2.5-Coder-7B-GGUF:Q4_K_M`), llama.cpp, Transformers, vLLM y TGI (estos dos últimos no documentados explícitamente por el autor pero compatibles con el formato).
- Latencia: el autor reporta una media de 2041,7 ms para la versión SFT y 2197,4 ms con agente en su entorno de evaluación; no se especifica el hardware utilizado ni el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatentSQL-Qwen2.5-Coder-7B | 7,6B | no disponible | Text-to-SQL MySQL + ES DSL (patentes) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens (modelo base estándar) | Código general | Apache 2.0 | Hugging Face |
| SQLCoder-7B / variantes | ~7B | variable | Text-to-SQL genérico | variable | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Código general | Llama 2 | Hugging Face |

La comparación directa con alternativas especializadas en text-to-SQL de dominio patent es limitada porque no se dispone de datos públicos de modelos equivalentes en la información proporcionada. El modelo base Qwen2.5-Coder-7B-Instruct sirve como referencia directa: el ajuste fino eleva la exactitud de ejecución SQL del 17,5% al 87,5% según el autor.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado sobre patentes chinas públicas, por lo que puede reproducir sesgos de ese corpus y generalizar mal a otros dominios o jurisdicciones.
- Alucinación: puede generar columnas, tablas o campos ES inexistentes; se recomienda validación contra el esquema real y uso de barreras de seguridad.
- Contexto e idioma: solo chino e inglés; el rendimiento en otros idiomas no está evaluado.
- Ambigüedad temporal: el autor documenta errores en interpretación de rangos de fechas en chino (por ejemplo, "después de 2019").
- Errores de comparación estricta: parte de los fallos en evaluación se deben a diferencias de columnas auxiliares o alias de agregaciones, no a lógica incorrecta.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder tiene sus propios términos que conviene revisar.
- Producción: no se han publicado datos de robustez frente a inyección SQL más allá de las barreras descritas por el autor; se recomienda ejecutar siempre en modo solo lectura y con límites de filas.
- Madurez: el repositorio tiene pocas descargas (397) y un solo like en el momento de la consulta, lo que indica adopción limitada y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tcjszy/PatentSQL-Qwen2.5-Coder-7B-GGUF
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/tcjszy/cn-patent-text2sql-es-dataset
- Demo interactiva en Spaces: https://huggingface.co/spaces/tcjszy/patent-data-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
