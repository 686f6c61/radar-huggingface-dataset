# Xylolabs/Nemotron-3-Nano-4B-MLX-3bit

## Resumen

Nemotron-3-Nano-4B-MLX-3bit es una versión cuantizada a 3 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por NVIDIA Corporation y convertida por Xylolabs (identificador de autor Xylolabs). Se trata de un modelo de lenguaje pequeno (SLM) disenado como modelo unificado para tareas de razonamiento y no razonamiento: genera primero una traza de razonamiento y despues la respuesta final, y ese comportamiento puede controlarse mediante el system prompt.

El modelo base parte de la arquitectura híbrida Nemotron-H (identificador de arquitectura `nemotron_h` en el repositorio), que combina capas transformer con capas de estado recurrente (SSM/Mamba) y capas de atención. Fue comprimido desde NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic. Esta variante concreta reduce el peso a 1,741 GB en 3 bits por peso (por debajo de 4,5 bits por peso), pensada para entornos con memoria muy limitada, a costa de una degradación medible frente a la referencia BF16.

Es relevante porque permite ejecutar un modelo de razonamiento de la familia Nemotron en Apple Silicon con MLX ocupando menos de 2 GB de disco, manteniendo una tasa de acierto del 6/7 en la comprobación greedy de chat de 7 preguntas que obtiene también la referencia BF16. La ficha se limita a los datos publicados por el autor de la conversión y por la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (identificador `nemotron_h`), híbrida transformador + estado recurrente |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere tamaño) |
| Parametros activos | No aplica / no disponible (esta versión no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (MLX 3-bit, OBS/GPTQ, menos de 4,5 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License (`license: other`); código `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo Apache-2.0 |
| Formato de pesos | safetensors (repositorio MLX, 1,8 GB de tamaño total) |
| Bibliotecas / pipeline | `mlx`, `text-generation`, etiquetas `quantized`, `conversational`, `custom_code` |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (revisión `dfaf35de3e30`), relación `quantized` |
| Tamaño de pesos publicados | 1,741 GB |
| Fecha de creación / actualización | 2026-12-11 / 2026-12-24 |

## Arquitectura y entrenamiento

La arquitectura `nemotron_h` es híbrida: la model card del modelo base describe un modelo que combina atención con componentes de estado recurrente (la descripción original queda truncada en el texto disponible, por lo que no se detalla la proporción exacta de capas de atención frente a capas recurrentes). El modelo base es un SLM entrenado desde cero por NVIDIA con una fecha de corte de datos de preentrenamiento de septiembre de 2024 y fechas de modelo entre diciembre de 2025 y enero de 2026. Su entrenamiento lo orienta a un uso unificado de razonamiento y no razonamiento: el modelo produce trazas de razonamiento antes de la respuesta final y su activación se controla desde el prompt de sistema, con una ligera pérdida de precisión en prompts difíciles cuando se desactiva.

El modelo de 4B se obtuvo comprimiendo NVIDIA-Nemotron-Nano-9B-v2 con el framework Nemotron Elastic. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Esta versión concreta no se ha reentrenado: Xylolabs convirtió los pesos BF16 y los cuantizó a 3 bits con un esquema OBS/GPTQ para MLX, manteniendo los archivos de código (`configuration_nemotron_h.py` y `modeling_nemotron_h.py`) bajo Apache-2.0. La model card incluye métricas de fidelidad frente a BF16 en `mlx-lm` sobre WikiText-2, chat y un conjunto held-out, más una comprobación greedy de 7 preguntas.

## Capacidades

- Generación de texto conversacional y de un solo turno con `pipeline_tag: text-generation` y etiqueta `conversational`.
- Modo de razonamiento activable: genera una traza de razonamiento antes de la respuesta final; el sistema puede solicitar respuesta directa sin traza, con coste de precisión en tareas complejas.
- Razonamiento y resolución de problemas en prompts difíciles cuando el modo razonamiento está activado.
- Integración con `mlx-lm` para generación en línea de comandos y en Apple Silicon.
- Comportamiento multilingüe: no disponible (el autor no lista idiomas soportados).
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades de visión, audio o multimodalidad: no documentadas.
- Ajuste de precisión en tareas de chat con rendimiento fidelidad documentado frente a BF16 (ver benchmark de fidelidad).

## Casos de uso

- Inferencia local en Apple Silicon con memoria limitada: con 1,741 GB de pesos en 3 bits, el modelo se puede cargar en un Mac con poca RAM unificada para tareas de chat donde no se dispone de GPU dedicada. Es adecuado porque el espacio de memoria es el factor limitante y esta cuantización reduce el peso a menos de 4,5 bits por peso.
- Asistentes de chat de un solo turno con razonamiento: el modelo produce trazas de razonamiento antes de la respuesta, útil para preguntas de razonamiento lógico o preguntas abiertas en aplicaciones locales. Se recomienda activar el modo razonamiento para prompts difíciles y desactivarlo cuando la latencia importe.
- Prototipado de aplicaciones de agentes locales: al ser un modelo pequeño y con código de arquitectura bajo Apache-2.0, sirve para experimentar con integración en `mlx-lm` antes de mover cargas a un modelo mayor de la familia Nemotron.
- Despliegue en entornos donde el espacio de disco y RAM es crítico (por ejemplo, portátiles o contenedores ligeros): la versión 3-bit ocupa 1,741 GB frente a 2,237 GB de la 4-bit y 4,223 GB de la 8-bit. Es adecuada cuando la memoria prima sobre la precisión.
- Evaluación comparativa de cuantizaciones: la model card publica las métricas de KL y top-1 de esta cuantización frente a las de 4, 6 y 8 bits, lo que la convierte en una referencia reproducible para validar el impacto de la cuantización en un modelo Nemotron-H.
- Uso educativo o de demostración en documentación técnica: el modelo se puede ejecutar con una línea (`mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-3bit --prompt "Hello"`), lo que facilita ejemplos reproducibles.
- Tareas interactivas de baja exigencia (resúmenes cortos, preguntas y respuestas de conocimiento general): la comprobación de 7 preguntas greedy en chat acierta 6/7, igual que BF16; adecuado siempre que no se requiera tool calling ni contexto largo.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad frente a BF16 en `mlx-lm` (WikiText-2 80x512, split de chat 37x512, split held-out 40x512 y comprobación greedy de chat de 7 preguntas, en la que BF16 obtiene 6/7):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta) | 1,741 | 0,092511 | 83,89 % | 0,102855 | 85,31 % | 0,092186 | 84,03 % | 6/7 |
| Xylolabs MLX 4-bit | 2,237 | 0,020118 | 91,87 % | 0,021866 | 92,60 % | 0,019649 | 91,97 % | 6/7 |
| Xylolabs MLX 6-bit | 3,230 | 0,001872 | 97,41 % | 0,001837 | 97,96 % | 0,001803 | 97,65 % | 6/7 |
| Xylolabs MLX 8-bit | 4,223 | 0,000697 | 98,41 % | 0,000639 | 98,88 % | 0,000662 | 98,55 % | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores son métricas de fidelidad de la cuantización frente a BF16, no de rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como valor publicado; el único dato objetivo es el tamaño de pesos, 1,741 GB para la versión 3-bit, al que se suma el coste de KV cache y overhead de ejecución (no cuantificado en la información).
- GPU recomendadas: no disponibles en la información encontrada; el formato es MLX (Apple Silicon). Las GPUs NVIDIA A100, H100 o RTX 4090 no están documentadas para esta variante MLX.
- Cabe en consumer GPU: no se dispone de datos para GPU consumer; en Apple Silicon el repo de 1,8 GB y los pesos de 1,741 GB indican un consumo de memoria muy bajo, pero no se publica ningún umbral verificado.
- Opciones de despliegue: `mlx-lm` (comando publicado para generación); vLLM, llama.cpp, Ollama o TGI no están documentados para esta variante.
- Latencia y throughput estimados: no disponibles (no se publican cifras).
- Repositorio: tamaño de 1,8 GB; pesos en safetensors; librería `mlx`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-3bit | no disponible (base 4B, no verificado) | no disponible | 3-bit MLX safetensors, 1,741 GB | NVIDIA Nemotron Open Model License | Menor fidelidad (top-1 83,89 % en WikiText-2); pensado para memoria limitada |
| Xylolabs/Nemotron-3-Nano-4B-MLX-4bit | no disponible | no disponible | 4-bit MLX, 2,237 GB | NVIDIA Nemotron Open Model License | top-1 91,87 %; mejor compromiso tamaño/fidelidad |
| Xylolabs/Nemotron-3-Nano-4B-MLX-8bit | no disponible | no disponible | 8-bit MLX, 4,223 GB | NVIDIA Nemotron Open Model License | top-1 98,41 %; casi fiel a BF16, pero 2,4x el tamaño del 3-bit |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | no disponible | no disponible | BF16 | NVIDIA Nemotron Open Model License | Referencia; responde 6/7 en la comprobación de chat |

Las comparativas con modelos de otras familias de tamaño similar no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Degradación de fidelidad apreciable en 3 bits: el KL de WikiText-2 (0,092511) es unas 46 veces mayor que en 4 bits (0,020118) y la coincidencia top-1 baja al 83,89 %, frente al 91,87 % en 4 bits. Para tareas sensibles a la precisión se recomienda 4, 6 u 8 bits.
- La licencia NVIDIA Nemotron Open Model License impone condiciones propias (enlace en la model card); no es una licencia permisiva genérica y conviene revisar términos de uso comercial antes de producción. El código de modelado sí es Apache-2.0.
- Idioma: no se documentan idiomas soportados; no se puede asumir calidad en castellano ni en otros idiomas.
- Contexto: no se publica la longitud de contexto (la descripción de arquitectura del modelo base está truncada en la información disponible); no se puede asumir ventana larga.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al ser un modelo cuantizado, a la cuantización se le suma el riesgo inherente del modelo base.
- El modelo está orientado a razonamiento: si se desactiva la traza de razonamiento se pierde precisión en prompts difíciles, según la model card del modelo base.
- Tool calling, agentes, multimodalidad, vLLM, llama.cpp y Ollama no están documentados; el despliegue solo está soportado explícitamente en `mlx-lm`.
- Es un modelo derivado-comprimido de Nemotron-Nano-9B-v2, con una fecha de corte de datos de septiembre de 2024 en el preentrenamiento; el conocimiento puede estar desactualizado.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para valorar rendimiento de tarea; las métricas publicadas son de fidelidad de la cuantización.
- Etiquetas think: la model card describe la generación de trazas de razonamiento y su control por system prompt, pero no se detalla el formato exacto de las etiquetas; no se reproducen literalmente aquí.

## Enlaces

- Repositorio Hugging Face de esta versión: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Versiones hermanas: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit , https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit , https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Página del desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de post-entrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Papers referenciados: https://arxiv.org/abs/2511.16664 (Nemotron Elastic), https://arxiv.org/abs/2504.03624 (Nemotron-H), https://arxiv.org/abs/2512.20856 , https://arxiv.org/abs/2512.20848 , https://arxiv.org/abs/2412.02595
- BENCHMARKS.md, LICENSE, CODE_LICENSE y NOTICE: incluidos en el repositorio de Hugging Face
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
