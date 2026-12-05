# stratosphere/qwen2.5-1.5b-slips-immune-summarization

## Resumen

El modelo `stratosphere/qwen2.5-1.5b-slips-immune-summarization` es un ajuste fino (fine-tuning) de Qwen2.5-1.5B-Instruct desarrollado por el grupo Stratosphere, especializado en transformar los logs técnicos de alertas del sistema de detección de intrusiones (IDS) Slips en resúmenes legibles para analistas de seguridad. Slips genera registros estructurados en forma de DAG (grafos acíclicos dirigidos) que encadenan eventos de seguridad por IP de origen y ventana temporal; esa salida es muy técnica y difícil de interpretar rápidamente, y este modelo la traduce a resúmenes concisos agrupados por tipo de evento con etiquetas de severidad (CRITICAL / HIGH / MEDIUM / LOW / INFO) y un desglose global de severidad.

El modelo parte de la arquitectura transformer de Qwen2.5 con 1.543.714.304 parámetros totales y se ha entrenado mediante SFT (Supervised Fine-Tuning) con selección best-of-N: para cada incidente de entrenamiento se eligió como referencia la respuesta mejor puntuada por un juez LLM entre las generadas por GPT-4o, GPT-4o-mini, Qwen2.5 3B y Qwen2.5 1.5B. El resultado es un modelo pequeño y desplegable en local, orientado a entornos con recursos limitados (incluida ejecución en CPU en dispositivos como Raspberry Pi 5).

Su relevancia actual radica en que reduce la carga cognitiva del analista de SOC al automatizar la triage de alertas de red, y en que su tamaño (1.5B) permite inferencia en hardware modesto con cuantizaciones GGUF, manteniendo una calidad que el autor sitúa a la par de una variante de 0.8B del mismo linaje. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino SFT sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de evaluación (Ollama `num_ctx`); contexto nativo de Qwen2.5 no especificado en la información disponible |
| Tipos de cuantizacion | GGUF (Q8_0 como build `latest`, Q5_K_M, Q8_0 documentados); safetensors en fp16 |
| Idiomas soportados | inglés (en); hereda capacidades multilingües de Qwen2.5 pero solo se declara inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (Ollama / llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1.543.714.304 parámetros, obtenido por ajuste fino supervisado del checkpoint `unsloth/Qwen2.5-1.5B-Instruct`. El entrenamiento se realizó con SFT usando la librería TRL y Unsloth (adaptadores LoRA fusionados en el checkpoint final), sobre el dataset `stratosphere/immune-summary-sft-dataset`. La innovación metodológica principal es la selección best-of-N de respuestas: para cada incidente Slips se generaron candidatas con GPT-4o, GPT-4o-mini, Qwen2.5 3B y Qwen2.5 1.5B, y un juez LLM eligió la mejor como objetivo de entrenamiento, lo que eleva la calidad de las etiquetas por encima de una única fuente.

El formato de prompt es "merged": las instrucciones y el DAG de Slips se combinan en un único mensaje de usuario, con los metadatos del incidente (ID, IP origen, ventana temporal, nivel de amenaza, rango horario, número de eventos) repetidos tanto en el bloque de metadatos como en la cabecera del formato de salida. La plantilla de chat añade el system prompt por defecto de Qwen (`You are Qwen, created by Alibaba Cloud. You are a helpful assistant.`), tal como durante el entrenamiento y la evaluación. La configuración de referencia usa temperatura 0, contexto de 8.192 tokens y límite de salida de 1.024 tokens.

## Capacidades

- Generación de resúmenes estructurados de incidentes de seguridad de red a partir de logs DAG de Slips.
- Agrupación de eventos idénticos o muy similares en una sola línea con rangos horarios (HH:MM-HH:MM).
- Asignación de severidad por evento (CRITICAL, HIGH, MEDIUM, LOW, INFO) y cálculo del desglose global de severidad.
- Traducción de descripciones técnicas de red (puertos, protocolos, direcciones, escaneos) a lenguaje llano.
- Cumplimiento estricto de un formato de salida fijo definido en el prompt.
- Generación de texto conversacional general (heredada del modelo base Qwen2.5-1.5B-Instruct).
- Soporte de tool calling / function calling: no documentado específicamente para este ajuste; disponible en el modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Multilingüe: solo se declara inglés; el modelo base soporta más idiomas pero no se garantiza tras el ajuste.
- Capacidades especiales: no se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Triage automatizado en un SOC: el modelo recibe el DAG de Slips de cada ventana temporal y devuelve un resumen priorizado por severidad, permitiendo al analista centrarse primero en los incidentes CRITICAL y HIGH sin leer logs crudos.
- Enriquecimiento de alertas en pipelines SIEM/SOAR: la salida estructurada (cabecera de incidente, líneas agrupadas y desglose de severidad) puede parsearse e inyectarse como campo de descripción en tickets o alertas de plataformas como TheHive o Splunk.
- Despliegue en dispositivos de borde: con cuantización GGUF Q5_K_M o Q8_0 y llama.cpp, el modelo corre en Raspberry Pi 5 o equipos sin GPU, lo que permite resumir incidentes en la propia red monitorizada sin enviar datos a la nube.
- Informes periódicos de seguridad: generar resúmenes legibles de las alertas acumuladas por IP y ventana para informes diarios o semanales dirigidos a equipos no técnicos.
- Reducción de falsos positivos: la asignación de severidad LOW o INFO a eventos benignos (multicast IGMP, conexiones directas a CDN) ayuda a filtrar ruido antes de escalar incidentes.
- Formación y concienciación: usar los resúmenes generados como ejemplos didácticos de interpretación de tráfico malicioso y benigno en programas de formación de analistas.
- Prototipado rápido de asistentes de ciberseguridad: al ser Apache 2.0 y de 1.5B, sirve como componente base para experimentar con asistentes de análisis de red antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica de forma cualitativa que la variante `stratosphere/qwen3.5-0.8b-slips-immune-summarization`, entrenada con los mismos datos, obtiene puntuaciones a la par de este modelo con aproximadamente la mitad de tamaño y mayor velocidad en CPU.

Datos de velocidad aportados por el autor (Raspberry Pi 5, solo CPU):

| Entorno | Rendimiento relativo |
|---|---|
| llama.cpp (`llama-server -c 8192 --temp 0 -fa off`) | 1,5–2,5× más rápido que Ollama |
| Ollama (build Q8_0 por defecto) | referencia |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3 GB solo para pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y caché KV para 8.192 tokens; presupuesto práctico de 4–6 GB.
- Cuantización Q8_0 (GGUF): aproximadamente 1,6 GB de pesos; Q5_K_M: en torno a 1,1 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) para fp16; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4–6 GB o más; también en CPU.
- Despliegue: Ollama (recomendado por el autor, con `num_ctx` 8.192 y `num_predict` 1.024 preconfigurados), llama.cpp (`llama-server`), transformers con `device_map="auto"` y text-generation-inference (el repositorio declara compatibilidad con endpoints).
- Latencia y throughput: no se publican cifras absolutas; solo la comparativa relativa llama.cpp vs Ollama en Raspberry Pi 5 (1,5–2,5× a favor de llama.cpp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-slips-immune-summarization (este) | 1,54B | 8.192 (config. eval.) | Resumen de alertas Slips IDS | Apache 2.0 | Hugging Face, Ollama |
| stratosphere/qwen3.5-0.8b-slips-immune-summarization | ~0,8B | no disponible | Resumen de alertas Slips IDS | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | contexto nativo Qwen2.5 | Asistente general | Apache 2.0 | Hugging Face |
| Qwen2.5-3B (usado en best-of-N) | 3B | contexto nativo Qwen2.5 | Asistente general | Apache 2.0 | Hugging Face |

El autor afirma que la variante de 0,8B rinde a la par en la tarea específica y es más rápida en CPU, por lo que la elección entre ambas depende del hardware disponible más que de la calidad. Frente al Qwen2.5-1.5B-Instruct base, este ajuste gana en adherencia al formato de salida y en conocimiento del dominio Slips, pero puede degradar capacidades generales fuera de la tarea.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para el formato DAG de Slips y el esquema de salida exacto; usarlo con otros formatos de log o fuera de la plantilla documentada degradará la calidad.
- Idioma: solo se declara inglés; las respuestas en castellano no están garantizadas.
- Riesgo de alucinación: puede inventar eventos, IPs o severidades no presentes en el DAG, especialmente si el log de entrada está truncado o mal formado; la salida debe validarse en producción.
- Sesgos: hereda los sesgos del modelo base Qwen2.5 y de las respuestas sintéticas generadas por GPT-4o y Qwen usadas como referencia de entrenamiento (best-of-N), incluida la posible sobrerrepresentación de ciertos patrones de ataque.
- Dependencia de la plantilla: la temperatura 0, el contexto de 8.192 tokens y el límite de 1.024 tokens de salida forman parte de la configuración de evaluación; desviarse de ellos puede alterar el formato.
- Contexto limitado a 8.192 tokens en la configuración recomendada: incidentes con DAG muy extensos pueden truncarse.
- Etiquetas de Ollama: las versiones descargadas antes de noviembre de 2026 carecen de los ajustes por defecto (`num_ctx`, `num_predict`, system prompt); es necesario volver a descargar.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre la exactitud de las evaluaciones de severidad en entornos de seguridad reales.
- No sustituye a un analista humano: las severidades asignadas son heurísticas generadas por el modelo y no constituyen una evaluación de riesgo validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stratosphere/qwen2.5-1.5b-slips-immune-summarization
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Qwen2.5-1.5B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante de 0,8B: https://huggingface.co/stratosphere/qwen3.5-0.8b-slips-immune-summarization
- Dataset de entrenamiento: https://huggingface.co/datasets/stratosphere/immune-summary-sft-dataset
- Repositorio de Slips IDS: https://github.com/stratosphereips/StratosphereLinuxIPS
