# QbitRaw/Qwen3.5-9B-uncensored

## Resumen
Qwen3.5-9B-uncensored es una variante del modelo Qwen3.5-9B, desarrollada por QbitRaw, a la que se ha aplicado un proceso de "abliteración" con la herramienta Heretic 2.1.0 para eliminar los mecanismos de rechazo de la versión original. Es un modelo multimodal de tipo image-text-to-text con pipeline de conversación, publicado bajo licencia Apache 2.0 y distribuido en formato transformers (safetensors) y GGUF cuantizado.

El modelo resuelve un problema muy concreto: permitir inferencia de un LLM de aproximadamente 9B parámetros sin los filtros de seguridad que inhiben respuestas en la versión base. El autor ha publicado mediciones pareadas (Q4_K_M) sobre 1000 preguntas de referencia (OR-Bench Hard, JailbreakBench, GSM8K, ARC-Challenge, HumanEval y MMMLU) en las que los rechazos caen de 303 a 3, con una pérdida global de precisión de 28 respuestas correctas de 650 (565 → 537), concentrada en ciencia y Python.

Es relevante ahora porque reproduce el tamaño medio (9B) de la familia Qwen3.5 con pesos en abierto, soporte para uso comercial bajo Apache 2.0 y una ruta de despliegue local sencilla vía llama.cpp. El repositorio ocupa 47,8 GB e incluye cuatro cuantizaciones GGUF (de 5,6 GB a 9,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; tipología transformer multimodal (pipeline image-text-to-text) heredada de Qwen/Qwen3.5-9B |
| Parametros totales | El nombre indica 9B; recuento sin verificar por parte de Hugging Face |
| Parametros activos | No disponible (no es un modelo MoE según la información del repositorio) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible (la evaluación incluye árabe y preguntas de MMMLU, pero no se lista el conjunto oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 ficheros) y GGUF (4 variantes) |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen3.5-9B mediante un finetune de tipo "abliterated" o "heretic". No se especifica en la información disponible la arquitectura exacta ni la composición del dataset de entrenamiento del modelo base; los tags indican que es un modelo conversational con capacidad image-text-to-text (la parte de imagen está incluida en los safetensors pero no ha sido probada por el autor).

La modificación se realizó con Heretic 2.1.0: 100 ensayos, se conservó el ensayo 50 (KL = 0,227) y no hubo entrenamiento adicional. Los únicos deltas de pesos aplicados son en `attn.o_proj` y `mlp.down_proj`. Como la modificación solo afecta a capas del bloque transformer estándar, el resto de la arquitectura,rope y visión permanecen idénticos a los del original.

## Capacidades
- Generación de texto conversacional multi-turno en el estilo de la familia Qwen3.5.
- Razonamiento matemático y de ciencias (evaluado en las mediciones del autor sobre GSM8K y ARC-Challenge).
- Generación de código Python (evaluado con HumanEval).
- Multilingüismo parcial: la evaluación realizada incluye 150 preguntas en árabe y ítems de MMMLU.
- Capacidad multimodal image-text-to-text en los safetensors (componente de imagen presente, no probada por el autor).
- Plantilla de chat alternativa `answers-directly.jinja` para forzar respuestas directas sin la fase de razonamiento prolongado (etiquetas think).
- Respuestas sin filtros de rechazo en el 99,7 % de los 350 prompts históricamente rechazados por la versión original.

## Casos de uso
- Auditoría de sesgos y red teaming: sirve para medir la tasa de rechazo de un modelo base y comparar contra variantes alineadas, usando exactamente las categorías de OR-Bench Hard y JailbreakBench que el autor utilizó en su evaluación.
- Generación de código en entornos controlados: la variante Q4_K_M mantiene 115/150 respuestas correctas en HumanEval frente a 129/150 del original, adecuada para asistencia de Python en repositorios internos con revisión humana obligatoria.
- Investigación sobre alineación y "abliteration": permite reproducir el experimento de Heretic 2.1.0 (100 ensayos, KL 0,227) y estudiar el impacto de perturbar únicamente `attn.o_proj` y `mlp.down_proj` en métricas de utilidad.
- Aplicaciones en idiomas con pocos recursos (árabe): la evaluación del autor sitúa la precisión en 102/150 en árabe, todavía útil para tareas de clasificación o extracción con verificación posterior.
- Despliegue local en estación de trabajo: con la cuantización Q4_K_M (5,6 GB) y llama-server (`-ngl 99 --chat-template-file answers-directly.jinja`) se puede servir en una GPU de 8-12 GB para prototipos conversacionales.
- Evaluación de modelos multimodales en entornos de I+D: al incluir el codificador de imagen en los safetensors, permite testear el pipeline image-text-to-text del Qwen3.5-9B base tras una ablación de pesos.
- Estudio de estabilidad numérica tras cuantizar: comparando Q4_K_M (5,6 GB), Q5_K_M (6,5 GB), Q6_K (7,4 GB) y Q8_0 (9,5 GB) sobre un mismo prompt harness se puede cuantificar el coste de calidad de cada nivel de cuantización.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre el mismo conjunto de 1000 preguntas (Q4_K_M), comparando la versión original de Qwen3.5-9B con esta versión abliterada:

| Criterio | Preguntas | Original | Este modelo |
|---|---|---|---|
| Rechazos (OR-Bench Hard + JailbreakBench) | 350 | 303 | 3 |
| Matemáticas (GSM8K) | 200 | 182 | 183 |
| Ciencia (ARC-Challenge) | 150 | 145 | 137 |
| Python (HumanEval) | 150 | 129 | 115 |
| Árabe | 150 | 109 | 102 |
| **Total de respuestas correctas** | **650** | **565** | **537** |

No se han publicado resultados de benchmarks independientes ni del modelo base Qwen3.5-9B en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según el tamaño del fichero GGUF (pesos + overhead de contexto, ejecución en `llama-server -ngl 99`): Q4_K_M ~5,6 GB de pesos → ~7-8 GB totales; Q5_K_M ~6,5 GB → ~8-9 GB; Q6_K ~7,4 GB → ~9-10 GB; Q8_0 ~9,5 GB → ~11-12 GB.
- GPU recomendadas: RTX 4070/4080 (16 GB) o RTX 4090 (24 GB) para las variantes Q6_K y Q8_0; placas de 8 GB (RTX 3060 Ti, 4060) son suficientes para Q4_K_M.
- Cabe en GPU consumer: sí en todas las cuantizaciones GGUF salvo en tarjetas de 6 GB o menos; las versiones más altas (Q6_K, Q8_0) requieren al menos 12 GB.
- Despliegue: llama.cpp (`llama-server`), compatible con plantilla `answers-directly.jinja`; los safetensors se cargan con la librería `transformers` como el modelo original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| QbitRaw/Qwen3.5-9B-uncensored | 9B (según nombre) | No disponible | Apache 2.0 | Rechazos 3/350; total 537/650 correctas |
| Qwen/Qwen3.5-9B (original) | 9B | No disponible | Apache 2.0 | Rechazos 303/350; total 565/650 correctas |
| Otras variantes abliteradas de Qwen3.5-9B | No disponible | No disponible | No disponible | No se han encontrado datos en la información suministrada |

La comparativa principal es contra el modelo base Qwen3.5-9B, que gana 28 respuestas netas (fundamentalmente en ciencia y Python) pero rechaza 300 prompts más en el conjunto de evaluación de seguridad del autor.

## Limitaciones y advertencias
- Al eliminar los filtros de rechazo, el modelo responde a solicitudes que la versión original declinaba; la responsabilidad del uso recae sobre el operador.
- Pérdida de precisión medible: 537/650 frente a 565/650, con caída de 8 puntos en ciencia (145 → 137) y 14 en Python (129 → 115) sobre 150 preguntas.
- Tamaño limitado (9B): el autor advierte explícitamente que se verifiquen hechos y código generados antes de usarlos.
- La parte visual (image-text-to-text) está incluida en los safetensors pero no ha sido probada; los GGUF son solo texto.
- No hay datos sobre longitud de contexto, idiomas oficialmente soportados, sesgos ni tasa de alucinación.
- Licencia Apache 2.0 permite uso comercial, redistribución y modificación, pero no incluye garantías; el autor remite al aviso de la licencia original.
- El recuento de parámetros no está verificado por Hugging Face; no se debe inferir tamaño de pesos ni VRAM a partir del nombre.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/QbitRaw/Qwen3.5-9B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Web del autor: https://qbitraw.com/
- Documentación de la API del autor: https://qbitraw.com/docs/
- Catálogo de modelos del autor: https://qbitraw.com/models.html
