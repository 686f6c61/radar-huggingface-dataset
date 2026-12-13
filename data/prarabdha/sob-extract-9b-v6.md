# Prarabdha/sob-extract-9b-v6

## Resumen

sob-extract-9b-v6 es un ajuste fino de Qwen/Qwen3.5-9B (8.953.803.264 parametros, BF16) especializado en extraccion de informacion estructurada: recibe un documento, una pregunta y un esquema JSON, y devuelve exclusivamente JSON minificado en una sola pasada. Lo desarrolla el usuario Prarabdha y se publica bajo licencia Apache 2.0. Es la sexta iteracion de la familia sob-extract, y su novedad principal es la incorporacion de supervision procedente de transcripciones reales de reuniones de investigacion (ICSI Meeting Corpus, CC BY 4.0, via QMSum), generadas con un profesor de pesos abiertos (DeepSeek-V3.2) y verificadas a ciegas por un segundo modelo (Qwen3-235B-A22B-Instruct).

El modelo resuelve el problema de convertir documentos no estructurados en registros JSON conformes a un contrato de esquema, un paso critico en pipelines de extraccion de datos empresariales. Frente a v5, mejora 7,2 puntos porcentuales en el conjunto retenido de transcripciones reales de reunion (VA de 0,540 a 0,612), aunque cede 0,6 puntos en el Overall de la suite de practica oficial (0,762 frente a 0,768).

Arquitectura transformer densa (clase `Qwen3_5ForCausalLM`, texto unicamente), 8.953.803.264 parametros, contexto de 262.144 tokens y plantilla de chat sin modo pensamiento por defecto. El repositorio ocupa 17,9 GB en safetensors. En el momento de redactar esta ficha el modelo no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `Qwen3_5ForCausalLM` (texto unicamente) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 8.953.803.264 parametros con contexto de 262.144 tokens y plantilla de chat sin modo pensamiento por defecto. Sobre esa base se aplica un ajuste fino con LoRA (checkpoint intermedio) que continua el entrenamiento de sob-extract-9b-v5 (J6). El objetivo de la tarea es la extraccion en una sola pasada: la entrada es un documento, una pregunta y un esquema JSON, y la salida es JSON minificado sin texto adicional.

El corpus de entrenamiento de esta iteracion consta de 1.100 tareas de extraccion derivadas de transcripciones reales de reuniones de investigacion del ICSI Meeting Corpus (CC BY 4.0, via QMSum "Academic", MIT). La supervision se construyo con un enfoque evidence-first: un profesor de pesos abiertos (DeepSeek-V3.2) genera las extracciones y un segundo modelo de pesos abiertos (Qwen3-235B-A22B-Instruct) las verifica respondiendo a ciegas. A ese conjunto se anaden datos de repeticion de negocios, contratos de esquema, SOB-train y LiquidAI. El autor declara que no se usaron filas de validacion/test de SOB, filas de evaluacion de imagen/audio, filas de practica ni filas del leaderboard privado para entrenar; los conjuntos de practica y evaluacion de SOB se emplearon solo para evaluar.

## Capacidades

- Extraccion de informacion estructurada: dado un documento, una pregunta y un esquema JSON, devuelve JSON minificado conforme al contrato en una sola pasada.
- Cumplimiento de esquema: la metrica de schema alcanza 0,932 en OCR de SOB y 0,895 en transcripciones AMI segun la evaluacion del autor.
- Procesamiento de documentos de negocio: entrenado con datos de negocios, contratos de esquema y disenos (layouts) no vistos.
- Extraccion sobre transcripciones de reunion: supervision especifica con el ICSI Meeting Corpus, con VA de 0,612 en el conjunto retenido de 157 tareas de 9 reuniones no vistas.
- Procesamiento de entradas multimodales en la evaluacion: la suite de practica mide VA por modalidad texto/imagen/audio (88,7 / 71,0 / 45,3), aunque el modelo es solo texto y esas modalidades llegan como texto derivado.
- Conversacional y text-generation: pipeline declarado `text-generation`, con plantilla de chat estandar.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo pensamiento (etiquetas think): no disponible; la plantilla por defecto es sin modo pensamiento.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de campos de contratos y facturas: se envia el texto del documento junto con el esquema JSON del registro objetivo y el modelo devuelve el JSON minificado listo para insertar en una base de datos, con una tasa de conformidad de esquema del 0,932 medida en OCR de SOB.
- Procesamiento de actas y transcripciones de reunion: extraccion de acuerdos, responsables y decisiones a partir de transcripciones largas, aprovechando el contexto de 262.144 tokens y la supervision especifica con el ICSI Meeting Corpus (VA de 0,612 en reuniones no vistas).
- Enriquecimiento de tickets de soporte: dado un ticket y un esquema de clasificacion (categoria, severidad, producto, entidad afectada), el modelo genera el JSON de enriquecimiento en una sola llamada, sin necesidad de postprocesado de texto libre.
- Pipelines de ingestion de datos: integracion como paso de extraccion en ETL, con salida JSON que valida directamente contra el esquema y sin necesidad de flags especiales en vLLM (>= 0.35, decodificacion greedy).
- Normalizacion de documentos heterogeneos: extraccion sobre disenos (layouts) no vistos en el entrenamiento, con wVA de 0,874 en el conjunto de desarrollo de negocios del autor, adecuado para digitalizar formularios con formatos variables.
- Generacion de registros para auditoria y compliance: extraccion repetible y determinista (decodificacion greedy) de campos clave de documentos regulatorios, con salida estrictamente JSON que facilita el registro y la trazabilidad.
- Anonimizacion o seudonimizacion asistida: extraccion de entidades identificativas segun un esquema definido para su posterior tratamiento en un pipeline de proteccion de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor con el scorer oficial de SOB, decodificacion greedy y sin modo pensamiento, comparados con v5 (J6):

| Suite | v5 (J6) | v6 (este) |
|---|---|---|
| Transcripciones reales de reunion retenidas (157 tareas, 9 reuniones ICSI no vistas), VA | 0,540 | 0,612 (+7,2 pp) |
| Conjunto de practica oficial (130), VA ponderado | 0,680 | 0,685 |
| Conjunto de practica oficial, Overall de 7 metricas | 0,768 | 0,762 |
| Practica por modalidad, VA (texto / imagen / audio) | 88,8 / 70,6 / 44,1 | 88,7 / 71,0 / 45,3 |
| Desarrollo de negocios nuevo, layouts retenidos, wVA | 0,876 | 0,874 |
| SOB OCR-imagen (209), VA / schema | 0,593 / 0,932 | 0,574 / 0,912 |
| SOB transcripciones AMI (115), VA / schema | 0,193 / 0,895 | 0,196 / 0,869 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 suman aproximadamente 17,9 GB, por lo que se necesitan al menos 20 GB de VRAM solo para pesos, mas margen para KV cache.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para BF16 con contexto largo; en consumer, RTX 4090 (24 GB) permite BF16 ajustado o cuantizacion de 8 bits.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizacion de 8 bits o en GPUs de 24 GB o mas; en GPUs de 16 GB requerira cuantizacion de 4 bits (no se documentan pesos GGUF en la informacion disponible).
- Opciones de despliegue: vLLM >= 0.35 segun el autor, con decodificacion greedy y sin flags especiales. No se documentan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sob-extract-9b-v6 | 8.953.803.264 | 262.144 | Extraccion JSON con esquema | Apache 2.0 | Hugging Face (0 descargas) |
| sob-extract-9b-v5 (J6) | 8.953.803.264 | 262.144 | Extraccion JSON con esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 8.953.803.264 | 262.144 | Modelo generalista de texto | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion cuantitativa disponible es la de v6 frente a v5 en la seccion de benchmarks.

## Limitaciones y advertencias

- Compromiso de rendimiento: mejora en transcripciones de reunion (VA 0,612) pero empeora ligeramente en el Overall de practica (0,762 frente a 0,768), en schema de OCR (0,912 frente a 0,932) y en schema de AMI (0,869 frente a 0,895).
- Claves extra ocasionales: el autor advierte de claves adicionales esporadicas en esquemas de reunion, lo que puede romper validaciones estrictas de contrato.
- Bajo rendimiento en transcripciones AMI: VA de 0,196, muy inferior al de las transcripciones ICSI, lo que sugiere sensibilidad al dominio y al formato de la transcripcion.
- Rendimiento limitado en audio: VA de 45,3 en la modalidad de audio de la suite de practica, aunque el modelo es solo texto.
- Idiomas: no se documenta soporte multilingue; el entrenamiento se apoya en corpus en ingles (ICSI, AMI, QMSum).
- Riesgo de alucinacion: no se documentan tasas de alucinacion; en tareas de extraccion, un valor inventado puede propagarse a sistemas posteriores sin validacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B y de los corpus ICSI (CC BY 4.0) y QMSum empleados en el entrenamiento.
- Madurez: 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente; los resultados proceden unicamente del autor.
- Contexto: aunque la ventana es de 262.144 tokens, no se documenta el rendimiento real en contextos proximos al limite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prarabdha/sob-extract-9b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version anterior: https://huggingface.co/Prarabdha/sob-extract-9b-v5
- ICSI Meeting Corpus: https://www1.icsi.berkeley.edu/Speech/mr/
- QMSum (MIT): https://github.com/abenureau/qmsum
