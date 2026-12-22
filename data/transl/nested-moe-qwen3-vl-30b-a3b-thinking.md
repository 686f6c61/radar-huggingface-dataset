# Transl/Nested-MoE-Qwen3-VL-30B-A3B-Thinking

## Resumen

Nested-MoE-Qwen3-VL-30B-A3B-Thinking es un modelo multimodal de tipo imagen-texto-a-texto derivado por destilación de Qwen/Qwen3-VL-30B-A3B-Thinking, publicado por el usuario Transl con licencia Apache 2.0. Su principal innovación es una arquitectura MoE anidada que permite exportar el modelo con un número variable de expertos por capa (de 8 a 128) sin reentrenar, manteniendo siempre 8 expertos activos por token. Esto permite ajustar el tamaño de los pesos y el compromiso precisión-coste en el momento del despliegue.

El modelo fue destilado sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos). Con 64 de los 128 expertos por capa, los pesos ocupan 30,86 GiB (frente a 57,87 GiB del checkpoint completo) y el modelo obtiene una media de 62,97 en nueve benchmarks, lo que representa el 93,0 % de la media del profesor congelado (67,71). Es relevante ahora porque ofrece una vía práctica para desplegar un modelo multimodal MoE de gran tamaño en hardware con VRAM limitada, eligiendo el presupuesto de expertos según las restricciones del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3-VL-MoE) con MoE anidada; 8 expertos activos por token |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | 8 expertos activos por token (el recuento de parametros activos no esta detallado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo usa safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 62,1 GB; exportaciones de 7,23 a 57,87 GiB segun expertos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-30B-A3B-Thinking, un transformer multimodal con capas MoE, y aplica una técnica de MoE anidada: en cada capa se ordenan los expertos y se destilan conjuntamente dos tamaños muestreados por paso durante 125 pasos, de modo que las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa. Cada token sigue activando 8 expertos independientemente del tamaño de exportación. El entrenamiento se realizó sobre 16.000 pares imagen-pregunta durante aproximadamente una época.

La innovación destacable es la posibilidad de exportar el modelo con cualquier número entero de expertos entre 8 y 128 sin reentrenar, lo que permite reducir el tamaño de los pesos de 57,87 GiB (128 expertos) a 30,86 GiB (64 expertos) o hasta 7,23 GiB (8 expertos), a costa de una caída de precisión. El checkpoint más grande corresponde al modelo destilado; los tamaños intermedios se obtienen mediante exportación a partir de él.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y preguntas (pipeline image-text-to-text).
- Modo de razonamiento activado por defecto en la plantilla de chat (el modelo base es de la variante Thinking; se recomienda ampliar max-new-tokens a 512 o más para respuestas largas).
- Comprensión de imágenes, incluida la lectura de gráficos y la respuesta a preguntas visuales (el ejemplo de validación pregunta qué barra es la más alta en un gráfico).
- Destilación y ajuste fino sobre datos propios documentados en el repositorio del proyecto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: exportar el modelo con 64 expertos (30,86 GiB) o 48 expertos (24,11 GiB) permite ejecutar un modelo multimodal MoE grande en GPUs de gama alta con memoria restringida, sacrificando parte de la precisión de forma controlada.
- Análisis de gráficos y documentos visuales: el modelo responde a preguntas sobre imágenes (por ejemplo, identificar la barra más alta de un gráfico), adecuado para extracción de información de informes y capturas.
- Evaluación de compromiso precisión-coste: la curva de 8 exportaciones (de 7,23 a 57,87 GiB con medias de 29,92 a 67,07) permite elegir el presupuesto de expertos según los requisitos de precisión de la tarea antes de desplegar.
- Ajuste fino sobre datos propios: el repositorio documenta cómo entrenar el modelo con datos propios, útil para especializar el modelo multimodal en un dominio concreto.
- Validación y verificación de exportaciones: el flujo `nmoe verify` y `nmoe run` permite comprobar la integridad de una exportación y ejecutar prompts reales en CPU antes de pasar a producción.
- Reexportación offline: a partir de una exportación de 64 expertos se puede generar una de 48 expertos sin volver a descargar los pesos completos, útil para entornos con ancho de banda limitado.

## Benchmarks y rendimiento

| Expertos por capa | Pesos (GiB) | Media en 9 benchmarks (0-100) |
|---:|---:|---:|
| 8 | 7,23 | 29,92 |
| 16 | 10,60 | 43,50 |
| 24 | 13,98 | 48,87 |
| 32 | 17,36 | 51,85 |
| 48 | 24,11 | 58,00 |
| 64 | 30,86 | 62,97 |
| 96 | 44,37 | 65,86 |
| 128 | 57,87 | 67,07 |
| Profesor congelado | 57,87 | 67,71 |

La media es la media no ponderada de nueve benchmarks de precisión en escala 0-100. Con 64 expertos el modelo retiene el 93,0 % de la media del profesor congelado. No se detallan los nombres individuales de los nueve benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos exportados ocupan entre 7,23 GiB (8 expertos) y 57,87 GiB (128 expertos), a lo que hay que sumar la caché KV y el runtime.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible; con 8 expertos (7,23 GiB de pesos) es plausible en GPUs de consumo de gama alta, pero no hay datos confirmados.
- Opciones de despliegue: el proyecto proporciona la herramienta `nmoe` (clonar el repositorio, instalar con pip, `nmoe plan`, `nmoe download`, `nmoe verify`, `nmoe run`, `nmoe export`); se menciona ejecución en CPU con una build de PyTorch compatible y RAM adicional para la caché KV. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: la primera exportación descarga 57,88 GiB; se reservan 30,86 GiB para los pesos (con 64 expertos) y hasta 1,58 GiB para un shard temporal, más metadatos y cachés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3-VL-30B-A3B-Thinking (64 expertos) | No disponible (8 activos) | No disponible | 62,97 media en 9 benchmarks | Apache 2.0 | Hugging Face y GitHub |
| Qwen/Qwen3-VL-30B-A3B-Thinking (profesor) | No disponible | No disponible | 67,71 media en 9 benchmarks | No disponible en la informacion | Hugging Face |
| Nested-MoE-Qwen3-VL-30B-A3B-Thinking (128 expertos) | No disponible (8 activos) | No disponible | 67,07 media en 9 benchmarks | Apache 2.0 | Hugging Face y GitHub |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La precisión cae al reducir el número de expertos: la media baja de 67,07 (128 expertos) a 29,92 (8 expertos); es necesario probar la exportación elegida en las tareas propias antes de desplegar.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma o contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo NOTICE por las modificaciones respecto al modelo base.
- El modelo está en modo de razonamiento por defecto; con límites bajos de max-new-tokens las respuestas pueden truncarse.
- La primera exportación requiere descargar 57,88 GiB, lo que exige espacio en disco y ancho de banda considerables.
- No se documentan cuantizaciones ni soporte en frameworks de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3-VL-30B-A3B-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Thinking
- Repositorio de código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria de GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
