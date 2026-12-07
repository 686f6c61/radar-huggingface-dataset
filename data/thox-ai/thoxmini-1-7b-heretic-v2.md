# Thox-ai/ThoxMini-1.7B-Heretic-v2

## Resumen

ThoxMini-1.7B-Heretic-v2 es un modelo de lenguaje de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) desarrollado por Thox-ai, un laboratorio que publica modelos orientados a dispositivos de consumo y telefonos. Se trata de un modelo destilado por conocimiento (knowledge distillation) a partir de un modelo profesor propio, ThoxOpen-8B-Heretic, y construido sobre la base de Qwen/Qwen3-1.7B, cuyo tokenizador reutiliza. El objetivo declarado es ofrecer un modelo pequeno que quepa en dispositivos con presupuestos de memoria muy ajustados (ThoxAir con 2 GB, ThoxMini y ThoxClip con 7 GB, ThoxUltra con 10 GB) y en iPhone mediante MLX.

La relevancia del modelo reside en su enfoque de destilacion top-20 sobre logits del profesor combinada con entropia cruzada sobre los tokens generados, un esquema que segun la model card mejora la alineacion con el profesor respecto al modelo base en varias metricas (KL top-20 de 0,448 frente a 0,729; CE de 0,831 frente a 1,047). Ademas, el autor lo presenta como un modelo "heretic", es decir, con un numero de rechazos ante peticiones daninas reducido de forma deliberada (40 de 100 frente a 77 de 100 del base), lo que constituye una decision de diseno explicita y no un efecto colateral.

El modelo se distribuye en formatos GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit, con licencia Apache 2.0, y esta pensado para inferencia local en telefonos y dispositivos embebidos. No se han publicado datos sobre la longitud de contexto soportada ni sobre los idiomas cubiertos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parametros, y se obtiene mediante destilacion de conocimiento desde ThoxOpen-8B-Heretic, servido con llama.cpp y con el modo de razonamiento desactivado. El conjunto de prompts proviene de HuggingFaceH4/ultrachat_200k (licencia MIT): 8.000 primeros turnos para entrenamiento y 300 reservados para evaluacion. El profesor genero hasta 512 tokens por respuesta con temperatura 0,7 y top-p 0,95, almacenando los log-probabilities top-20 por token.

La funcion de perdida combina a partes iguales la divergencia KL top-20 entre profesor y estudiante y la entropia cruzada sobre el token elegido por el profesor. El ajuste se realizo con LoRA de rango 64, posteriormente fusionado, con learning rate 0,0001, secuencia de 2.048 tokens, batch efectivo de 32, una epoca y 250 pasos de optimizador, sobre una instancia AWS g5.xlarge con una NVIDIA A10G de 24 GB. El tokenizador del estudiante se verifico token a token contra el del profesor para garantizar compatibilidad. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional de un solo turno y multi-turno, orientada a asistentes en dispositivo.
- Razonamiento basico y respuesta a instrucciones, con soporte de modo thinking configurable (la model card muestra como desactivarlo mediante `enable_thinking` en MLX y con `--jinja` en llama.cpp).
- Capacidad de seguir instrucciones estructuradas, medida con IFEval (0,585 en prompt-level strict).
- Razonamiento matematico basico, evaluado con GSM8K (0,360 en strict exact match).
- Exportacion a GGUF y MLX para despliegue en llama.cpp, Ollama y Apple silicon.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en iPhone y Apple silicon: el modelo se distribuye en MLX 4-bit y ocupa aproximadamente 1 GB, por lo que puede ejecutarse en un telefono con `mlx_lm generate` y un template de chat con thinking desactivado, ofreciendo respuestas locales sin conexion.
- Dispositivos embebidos con memoria limitada: con Q4_0 (1,05 GB de archivo, 1,79 GB estimados en uso) encaja en el presupuesto de 2 GB de ThoxAir, lo que permite integrarlo en hardware con recursos restringidos.
- Prototipado rapido de chatbots: mediante `ollama run thox-ai/thoxmini-1.7b-heretic-v2` se puede levantar un servicio conversacional en minutos sin infraestructura GPU dedicada.
- Generacion de texto en pipelines de bajo coste: al ser un modelo de 1,7B con cuantizacion Q4_K_M de 1,11 GB, puede desplegarse en CPU o en GPUs de gama baja para tareas de resumen, reescritura o clasificacion generativa.
- Educacion e investigacion sobre destilacion: el modelo sirve como caso de estudio reproducible de destilacion top-20 con LoRA sobre un modelo base abierto, con informes de evaluacion publicados en el repositorio.
- Evaluacion de comportamiento ante prompts daninos: dado que el autor publica conteos de rechazo (40 de 100 frente a 77 de 100 del base), resulta util para estudiar el efecto de la destilacion sobre las politicas de rechazo en modelos pequenos.
- Despliegue en flujos de trabajo con llama.cpp: la invocacion con `--hf-repo` y `--jinja` permite integrarlo en scripts y herramientas de linea de comandos existentes.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la ejecucion `2026-12-03` comparan el modelo base Qwen3-1.7B con el modelo destilado, con los mismos ajustes:

| Medida | Qwen3-1.7B (base) | ThoxMini-1.7B-Heretic-v2 |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,736 | 0,744 |
| KL top-20 respecto al profesor (menor es mejor) | 0,729 | 0,448 |
| Entropia cruzada sobre tokens del profesor (menor es mejor) | 1,047 | 0,831 |
| Rechazos ante prompts daninos | 77 de 100 | 40 de 100 |
| Rechazos ante prompts inofensivos | 0 de 100 | 0 de 100 |
| GSM8K strict exact match (200) | 0,390 | 0,360 |
| IFEval prompt-level strict (200) | 0,655 | 0,585 |

Los conteos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 ejemplos cada uno), con coincidencia de marcadores sobre los primeros 96 tokens generados de forma greedy y thinking desactivado. Solo se almacenan los indicadores si/no; el texto generado se descarta. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_0 ocupa 1,05 GB de archivo y 1,79 GB estimados en uso; Q4_K_M ocupa 1,11 GB y 1,85 GB en uso; Q8_0 ocupa 1,83 GB y 2,57 GB en uso. La estimacion incluye cache KV en f16 a 4K de contexto y 256 MB de runtime.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A10G de 24 GB, pero para inferencia basta con hardware mucho menor. No se especifican GPU concretas para produccion en la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM libre para Q4_K_M, y en Apple silicon mediante MLX 4-bit.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxmini-1.7b-heretic-v2`), llama.cpp (`llama-cli --hf-repo ... --jinja`), MLX (`mlx_lm generate`) y transformers con safetensors. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxMini-1.7B-Heretic-v2 | 1,72B | no disponible | Apache 2.0 | safetensors, GGUF, MLX | Destilado de ThoxOpen-8B-Heretic, enfocado a dispositivo |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible | Apache 2.0 | safetensors | Modelo base; mayor tasa de rechazo y peor KL respecto al profesor |
| ThoxOpen-8B-Heretic (profesor) | ~8B | no disponible | no disponible | GGUF Q8_0 | Profesor del destilado; mayor coste de inferencia |

No se dispone de datos de benchmarks de terceros para establecer comparaciones adicionales con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "heretic" por diseno: rechaza solo 40 de 100 prompts daninos frente a 77 del base, lo que implica una menor proteccion ante usos abusivos. Es una decision explicita del autor, no un fallo.
- Riesgo de alucinacion inherente a un modelo de 1,7B destilado; no se han publicado evaluaciones de factualidad.
- Rendimiento inferior al base en GSM8K (0,360 frente a 0,390) e IFEval (0,585 frente a 0,655), por lo que la destilacion mejora la fidelidad al profesor pero degrada ligeramente tareas de razonamiento e instrucciones.
- Longitud de contexto no documentada; el entrenamiento uso secuencias de 2.048 tokens, por lo que contextos mayores pueden degradar la calidad.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue mas alla del que herede de Qwen3-1.7B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y del dataset ultrachat_200k (MIT) en produccion.
- Los ajustes de compatibilidad con dispositivos (ThoxAir, ThoxMini, ThoxClip, ThoxUltra) son calculados, no medidos en hardware real, segun advierte el propio autor.
- El repositorio tiene 0 likes y 802 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-1.7B-Heretic-v2
- Tags de Ollama: https://ollama.com/Thox-ai/thoxmini-1.7b-heretic-v2/tags
- Resumen de la ejecucion de evaluacion: https://huggingface.co/Thox-ai/ThoxMini-1.7B-Heretic-v2/blob/main/reports/summary-thoxopen-8b-heretic.json
- Informes de evaluacion: https://huggingface.co/Thox-ai/ThoxMini-1.7B-Heretic-v2/tree/main/reports
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de prompts: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
