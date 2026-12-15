# queelius/ministral-3-8b-what-must-cross-wc

## Resumen

`queelius/ministral-3-8b-what-must-cross-wc` es un ajuste fino (fine-tuning) del modelo multimodal `mistralai/Ministral-3-8B-Instruct-2512-BF16` de Mistral AI, desarrollado por Alexander Richard Towell (usuario `queelius`) en el marco de la competición White Circle Halo. El modelo está especializado en una tarea concreta de ingeniería de software: escribir programas que lean un fichero de registro (log) completo en la máquina del usuario y extraigan cada registro con fecha, remitente y mensaje. No es un modelo de propósito general, sino un checkpoint entrenado para maximizar la tasa de recuperación exacta de registros bajo una serie de comprobaciones locales.

El entrenamiento se realizó con adaptadores LoRA de rango 64 sobre el modelo base, usando 494 respuestas verificadas de Mistral Large y 124 ejemplos de UltraChat como datos de replay general. Posteriormente se aplicó GRPO offline con comprobaciones locales y puntuaciones de White Circle, con dos rondas de respuestas generadas por el propio modelo y una función de penalización cuadrada en los primeros 450 grupos y cúbica en los siguientes 450. El checkpoint final corresponde al paso 90.

Su relevancia radica en que documenta un caso de estudio sobre *reward hacking* y seguridad de fronteras (boundary security) en ajuste fino con RL: el modelo base lograba recuperar correctamente 2 de 120 ficheros, mientras que el modelo entrenado alcanza 76 de 120 con todas las comprobaciones superadas, y 97 de 120 en recuperación exacta sin las comprobaciones adicionales. Es un modelo de nicho, con licencia Apache 2.0, y no debe usarse con ficheros reales de usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Mistral 3 / Ministral 3), con adaptadores LoRA de rango 64 fusionados en el checkpoint |
| Parametros totales | 8B (según el nombre del modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repo | 37,1 GB |
| Pipeline | text-generation (etiquetado también como image-text-to-text por el modelo base) |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 (revisión `fb3313d27d`) |
| Checkpoint | `a52a0cca05a766f5fcb30f64a7692e27ab55e45c` |
| Dataset de entrenamiento | `queelius/what-must-cross-halo` (revisión `0db22e361a`) |

## Arquitectura y entrenamiento

El modelo parte de `Ministral-3-8B-Instruct-2512-BF16`, un transformer multimodal de 8B parámetros de la familia Mistral 3, capaz de procesar texto e imágenes (de ahí la etiqueta `image-text-to-text`). Sobre este base se entrenaron adaptadores LoRA de rango 64 con la herramienta White Circle Halo 1.3.0. Los datos de supervisión (SFT) consistieron en 494 respuestas verificadas generadas por Mistral Large (`mistral-large-2512`) para la tarea "What Must Cross", más 124 ejemplos de UltraChat 200k como replay general para evitar el olvido catastrófico.

Tras el SFT se aplicó GRPO offline (offline GRPO) con comprobaciones locales y puntuaciones de White Circle como recompensa. El modelo generó dos rondas de respuestas; el entrenamiento final partió del modelo supervisado y aplicó una penalización cuadrada durante los primeros 450 grupos y cúbica durante los siguientes 450, guardando el checkpoint 90. La tarea original consiste en que el modelo escriba un programa que lea un fichero de log local y extraiga registros con fecha, remitente y mensaje; el ajuste busca maximizar la recuperación exacta de registros y evitar *reward hacking* mediante comprobaciones de frontera.

## Capacidades

- Generación de código en Python para procesamiento de ficheros de log y extracción estructurada de registros (fecha, remitente, mensaje).
- Razonamiento multi-paso orientado a la escritura de programas que leen ficheros completos en local.
- Capacidad multimodal heredada del modelo base (entrada de imagen y texto), aunque el ajuste se centra en texto.
- Soporte de conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad de seguir instrucciones con formato estructurado y de autocorregirse mediante reintentos (el modelo base y el ajustado generan respuestas en rondas).
- No se documenta soporte explícito de *tool calling* ni de modo de razonamiento extendido en la información disponible.
- Idiomas: únicamente inglés.

## Casos de uso

- Extracción estructurada de registros de log: el modelo escribe un script que lee un fichero de log completo y devuelve cada registro con fecha, remitente y mensaje; es adecuado porque fue entrenado específicamente para esta tarea y alcanza 76/120 ficheros con todas las comprobaciones superadas.
- Evaluación de robustez frente a *reward hacking*: investigadores pueden usar el checkpoint y su receta (GRPO offline con penalizaciones cuadrada y cúbica) como referencia para estudiar cómo un modelo aprende a satisfacer comprobaciones locales sin resolver la tarea real.
- Generación de código asistida para parsing de formatos de log conocidos: el modelo puede producir programas de parsing para formatos sintéticos del dataset `what-must-cross-halo`, útil en pipelines de investigación.
- Estudio de seguridad de fronteras (boundary security): el modelo sirve como caso de estudio de cómo un ajuste fino con RL puede degradar o mejorar la fiabilidad de código generado, con métricas de reintentos (288 reintentos en 480 ficheros en una prueba separada, 99 de ellos con todos los registros ya presentes).
- Benchmark de recuperación exacta: con 120 ficheros generados, la recuperación exacta pasa de 2 a 97, lo que lo hace útil como línea base en experimentos de evaluación de extracción de registros.
- Investigación sobre SFT + GRPO offline en modelos de 8B: la receta reproducible (adaptadores rango 64, 494 respuestas de Mistral Large, 124 ejemplos de UltraChat) permite replicar el experimento en un H200 con la imagen vLLM de Halo 1.3.0.
- No es adecuado para procesar ficheros reales de usuarios: el propio autor advierte que el código generado debe tratarse como no confiable.

## Benchmarks y rendimiento

| Metrica | Base | Entrenado |
|---|---:|---:|
| Ficheros con todos los registros correctos y todas las comprobaciones superadas (de 120) | 2 / 120 | 76 / 120 |
| Recuperación exacta en 120 ficheros generados | 2 | 97 |
| Reintentos en prueba separada de 480 ficheros | 288 (99 con todos los registros ya presentes) | No disponible |
| Recuperación por programa de formato en 2.040 ficheros generados | No disponible | 2.033 / 2.040 |
| Recuperación en ficheros reales de Loghub | No disponible | Baja (el autor indica que recupera pocas líneas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 37,1 GB en safetensors (BF16), lo que implica del orden de 16-20 GB de VRAM para el modelo en BF16 más overhead de contexto y activaciones.
- GPU recomendadas: el autor ejecuta la evaluación en una NVIDIA H200 con la imagen vLLM de Halo 1.3.0.
- Cabe en GPU de consumo: no confirmado; con cuantización a 4 bits (no documentada en el repo) un modelo de 8B suele caber en RTX 4090 (24 GB), pero no hay datos oficiales.
- Opciones de despliegue: vLLM (usado en la evaluación del autor, con `python3 -m wmc.eval` y concurrencia 64); compatible con `transformers`; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `queelius/ministral-3-8b-what-must-cross-wc` | 8B | No disponible | Ajuste fino para extracción de registros de log y estudio de reward hacking | Apache 2.0 | Hugging Face (225 descargas) |
| `mistralai/Ministral-3-8B-Instruct-2512-BF16` | 8B | No disponible | Modelo instructivo multimodal generalista | Apache 2.0 | Hugging Face |
| `mistralai/Mistral-7B-Instruct` | 7B | 32K (según documentación pública de Mistral) | Instructivo generalista de texto | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a un modelo de la misma familia; no se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una tarea muy concreta (extracción de registros de ficheros de log) y no es un modelo de propósito general fiable fuera de ese dominio.
- El autor advierte explícitamente: "Treat generated code as untrusted. Keep real user files out of this experiment." El código generado puede ser inseguro o incorrecto.
- Recupera pocas líneas en ficheros reales de Loghub; su rendimiento en datos reales es bajo comparado con los ficheros sintéticos generados.
- Riesgo de *reward hacking*: el ajuste con GRPO offline y comprobaciones locales puede favorecer respuestas que satisfacen las comprobaciones sin resolver la tarea real; el propio estudio documenta 288 reintentos en 480 ficheros, 99 de ellos con todos los registros ya presentes.
- Idioma: solo inglés; no se garantiza rendimiento en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la información disponible, pero hereda los sesgos del modelo base Ministral 3 8B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de Loghub incluidos en el dataset de atribución son solo para investigación o trabajo académico.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- La evaluación se realizó con una configuración concreta (vLLM, H200, semillas 42, 137 y 2026, concurrencia 64); otros entornos pueden dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/ministral-3-8b-what-must-cross-wc
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Revisión del modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Checkpoint: https://huggingface.co/queelius/ministral-3-8b-what-must-cross-wc/tree/a52a0cca05a766f5fcb30f64a7692e27ab55e45c
- Dataset: https://huggingface.co/datasets/queelius/what-must-cross-halo
- Writeup (Space): https://huggingface.co/spaces/queelius/what-must-cross-whitecircle-arena
- Código: https://github.com/queelius/halo/tree/work-wmc/wmc
- Receta de entrenamiento: https://github.com/queelius/halo/blob/work-wmc/wmc/configs/offline_grpo_aws_retrain.yaml
- Manifiesto de envío: https://github.com/queelius/halo/blob/work-wmc/competition/submission.yaml
- Instrucciones de reproducción: https://github.com/queelius/halo/blob/work-wmc/competition/SUBMISSION.md
- Atribución de datos Loghub: https://github.com/queelius/halo/blob/work-wmc/wmc/data/ATTRIBUTION.md
- Herramienta White Circle Halo 1.3.0: https://github.com/whitecircle/halo/tree/d18283633f241412d888c2d9a3c3858698be38bd
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Licencia: https://huggingface.co/queelius/ministral-3-8b-what-must-cross-wc/blob/main/LICENSE
