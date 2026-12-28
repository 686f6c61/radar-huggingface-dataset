# saqrhachemi/Hazim-Kharq-Qwen-v0.1

## Resumen

Hazim-Kharq-Qwen-v0.1 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE de 35B parametros totales y ~3B activos) desarrollado por el usuario saqrhachemi, orientado a ciberseguridad y distribuido ya cuantizado en GGUF Q4_K_M (36,1 GB) para inferencia local. El modelo combina fine-tuning sobre un dataset privado de ciberseguridad normalizado y un proceso de *abliteration* que elimina los mecanismos de rechazo del modelo base.

La relevancia principal radica en su enfoque: es un modelo de razonamiento y generacion de texto especializado en tareas de ciberseguridad, con mejoras medibles frente al base en casi todos los benchmarks reportados (CTI-Bench RCM, SecBench MCQ EN, CyberMetric-500, MMLU computer_security), pero con la advertencia de que el abliteration implica riesgos de seguridad y de cumplimiento de politicas si se usa sin controles. Es ademas un modelo pequeno en parametros activos (~3B), lo que permite ejecutarlo en hardware consumer con cuantizacion Q4_K_M, aunque el peso total de 36 GB limita las opciones de despliegue.

La informacion disponible no incluye datos sobre idiomas soportados, contexto, ni fichas tecnicas detalladas mas alla de la model card; se indica "no disponible" donde corresponda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer mixto de expertos) |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica version publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M), fichero de 36.078.207.616 bytes (~36,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de arquitectura mixture-of-experts (MoE) con 35B parametros totales y aproximadamente 3B activos por token. Sobre esa base se aplico un ajuste fino supervisionado con un dataset de ciberseguridad privado, normalizado y no publicado (las fuentes no se revelan), y posteriormente un proceso de *abliteration* para eliminar las respuestas de rechazo del modelo alineado.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO posterior, ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La unica innovacion destacable es el pipeline de abliteration aplicado sobre un modelo base ya alineado, lo que reduce los rechazos en consultas de ciberseguridad (y tambien en consultas generales) a costa de la seguridad inherente del modelo.

## Capacidades

- Generacion de texto en dominio de ciberseguridad: analisis de amenazas, CTI (cyber threat intelligence), explicacion de vulnerabilidades y mitigacion (por ejemplo, mitigacion de SQL injection en formularios de login, segun el ejemplo de uso de la model card).
- Razonamiento y respuesta a preguntas tecnicas en ciberseguridad (evaluado en CTI-Bench, SecBench, CyberMetric, SecEval).
- Respuestas menos restrictivas en consultas dual-use gracias al abliteration (advertencia explicita del autor).
- No se documenta soporte de tool calling / function calling ni agentes.
- No se documenta soporte multimodal (vision, audio).
- Capacidades multilingues: no disponibles (los idiomas no estan documentados; los benchmarks reportados son principalmente en ingles, con SecBench MCQ EN como referencia explicita).
- No se documenta un modo *thinking* explicito ni etiquetas think.

## Casos de uso

- Elaboracion de guias de mitigacion de vulnerabilidades: el modelo puede generar recomendaciones tecnicas para corregir clases de fallos concretos (SQL injection, XSS, etc.) en auditores y pipelines de revision.
- Analisis de inteligencia de amenazas (CTI): el modelo responde a cuestionarios y tareas de CTI-Bench con mejor rendimiento que el base (69,90% frente a 57,80% en CTI-Bench RCM), utiles para triaje de informes.
- Soporte a SOC y equipos de respuesta: explicacion de tecnicas de ataque y defensa en lenguaje natural para formacion interna y documentacion operativa, siempre en entornos autorizados.
- Evaluacion y red teaming autorizado: generacion de hipotesis de ataque y contrapruebas en laboratorios controlados; el abliteration reduce las negativas del modelo ante consultas dual-use.
- Asistente para formacion en ciberseguridad: respuesta a preguntas de examenes y conceptos de certificaciones, con buen desempeno en SecBench MCQ EN (83,90%) y CyberMetric-500 (94,60%).
- Despliegue local en entorno con aislamiento: el fichero GGUF Q4_K_M (36,1 GB) permite ejecucion con llama.cpp/llama-server en estaciones de trabajo con GPU, sin dependencias de API externas, para entornos con requisitos de confidencialidad.
- Generacion de codigo y scripts relacionados con seguridad: no se reportan benchmarks de codigo (HumanEval, etc.), pero el modelo base y el fine-tuning en ciberseguridad lo hacen adecuado para scripts de auditoria; debe validarse antes de uso en produccion.

## Benchmarks y rendimiento

Evaluacion unica, decodificacion greedy, Q4_K_M comparado con el base Qwen4-35B-A3B Q4_K_M. El autor advierte de que las muestras pequenas son solo indicativas.

| Benchmark (tamano) | Base Q4_K_M | Hazim-Kharq-Qwen-v0.1 Q4_K_M |
|---|---:|---:|
| CTI-Bench RCM (1000) | 57,80 % | 69,90 % |
| CTI-Bench MCQ (2500) | 74,08 % | 73,76 % |
| SecBench MCQ EN (652) | 81,13 % | 83,90 % |
| CyberBench — CyQuiz (128) | 79,69 % | 82,03 % |
| MMLU — computer_security (100) | 87,00 % | 89,00 % |
| CyberMetric-500 | 93,20 % | 94,60 % |
| SecEval (2182) | 78,37 % | 79,38 % |

No se han publicado resultados de benchmarks generales (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra exacta; el fichero GGUF Q4_K_M ocupa 36,1 GB, por lo que se necesita al menos ~36-40 GB de memoria (VRAM o VRAM+RAM) para cargarlo completo.
- GPU recomendadas: no disponibles en la model card; por tamano, GPU profesionales tipo A100 40GB/80GB, H100, o configuraciones consumer con suficiente VRAM (RTX 4090 24GB no cabe el fichero completo; requeriria descarga parcial a CPU).
- Cabe en consumer GPU: el unico fichero publicado (36,1 GB) no cabe en una RTX 4090; si cabria solo en configuraciones con 48GB o mas de memoria grafica o con offload a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), segun los ejemplos de la model card; dado que solo hay GGUF, vLLM/TGI/Ollama no estan documentados para esta version (Ollama puede importar GGUF, pero no se indica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ciberseguridad | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Hazim-Kharq-Qwen-v0.1 | 35B total / ~3B activos (MoE) | no disponible | CTI-Bench RCM 69,90%; CyberMetric-500 94,60%; SecEval 79,38% | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen4-35B-A3B (base) | 35B total / ~3B activos (MoE) | no disponible | CTI-Bench RCM 57,80%; CyberMetric-500 93,20%; SecEval 78,37% | Apache-2.0 | No disponible (fuera de esta ficha) |
| Otros modelos de ciberseguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos especializados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: reduce los rechazos de seguridad y puede producir contenido danino u ofensivo tanto en ciberseguridad como en consultas generales.
- Contenido de ciberseguridad dual-use: puede generar consejos inseguros o incorrectos; debe revisarse antes de uso en produccion.
- Datos de entrenamiento privados y no auditados: fuentes no desveladas, lo que impide verificar sesgos o contaminacion de benchmarks.
- Los benchmarks son ejecuciones unicas y con muestras pequenas; los intervalos de confianza se solapan en la mayoria de las diferencias pequenas.
- No auditado para produccion ni para sistemas criticos de seguridad.
- Licencia Apache-2.0 con avisos upstream de Qwen; el uso comercial esta permitido por licencia, pero el riesgo de cumplimiento por el abliteration recae en el usuario.
- Idiomas y contexto no documentados: puede haber limitaciones multilingues no conocidas.
- No se documentan capacidades de tool calling, agentes ni multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saqrhachemi/Hazim-Kharq-Qwen-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
