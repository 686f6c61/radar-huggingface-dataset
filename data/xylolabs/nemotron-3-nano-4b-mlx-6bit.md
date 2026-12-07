# Xylolabs/Nemotron-3-Nano-4B-MLX-6bit

## Resumen

Nemotron-3-Nano-4B-MLX-6bit es una cuantización de 6 bits del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, publicada por Xylolabs mediante su técnica Full-Hessian Block-OBS combinada con GPTQ intra-bloque. El resultado son pesos en formato MLX pensados para ejecutarse de forma nativa en Apple Silicon, con un tamaño de repositorio de 3,2 GB y 3.973.556.832 parámetros totales.

El modelo base pertenece a la familia Nemotron 3 de NVIDIA, orientada a generación de texto y conversación, y esta versión cuantizada busca preservar al máximo la fidelidad respecto al original BF16. Según las métricas publicadas por el autor, la divergencia KL frente a la referencia en GPU completa se mantiene en el orden de 0,0018 en WikiText-2, con una concordancia top-1 del 97,63 %, lo que la sitúa como una opción de compromiso entre el 4-bit (más ligero, pero con mayor pérdida) y el 8-bit (más fiel, pero de mayor tamaño).

Es relevante ahora porque permite desplegar un modelo de casi 4.000 millones de parámetros en equipos con memoria unificada de Apple dentro de un rango de 3,2 GB de pesos, algo que el BF16 original no facilita. La ficha se centra en los datos verificables del repositorio; los detalles de arquitectura, entrenamiento y benchmarks del modelo base no se incluyen en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag del modelo base: nemotron_h; pesos con custom_code) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (incluye refit de lm_head); existen variantes 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como other) |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. El tag `nemotron_h` y la presencia de `custom_code` en el repositorio indican que se requiere código personalizado del modelo para cargarlo, y que la topología no es un transformer denso estándar de Hugging Face. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea mezcla de expertos.

En cuanto al proceso de cuantización, Xylolabs aplica Full-Hessian Block-OBS junto con GPTQ intra-bloque sobre los pesos BF16 del modelo original (commit `dfaf35de`), incluyendo un refit del `lm_head`. Las métricas de fidelidad se miden contra la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Cuantización de 6 bits con refit de la cabeza de salida, orientada a preservar la calidad del BF16 original.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes o modo de razonamiento extendido.
- El soporte multilingüe no está declarado en el repositorio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede cargarse con MLX en equipos Apple Silicon dentro de 3,2 GB de pesos, lo que permite mantener conversaciones multi-turno sin conexión a servicios en la nube.
- Prototipado rápido en portátiles: al caber en memoria unificada de 8 GB o 16 GB, sirve para iterar sobre prompts y flujos conversacionales antes de escalar a un despliegue mayor.
- Generación de texto en aplicaciones de escritorio: integrable en apps macOS nativas que usen MLX como backend de inferencia.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de 4, 6 y 8 bits sobre la misma familia de modelos, dado que el autor publica las tres variantes con métricas KL.
- Filtrado y resumen de documentos en local: un modelo de casi 4.000 millones de parámetros puede resumir o clasificar texto sin enviar datos a terceros, relevante por privacidad.
- Pruebas de regresión de pipelines MLX: sirve como referencia para validar que una actualización del runtime MLX mantiene la fidelidad numérica frente al BF16.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización (divergencia KL y concordancia top-1) frente a la referencia BF16, no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 3,2 GB solo para los pesos en 6 bits, más overhead de contexto y runtime; en la práctica se recomienda un mínimo de 8 GB de memoria unificada.
- Hardware objetivo: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con la librería MLX.
- No está pensado para GPU NVIDIA o AMD en este formato; para esas plataformas habría que recurrir a otras cuantizaciones del modelo base.
- Despliegue: runtime MLX con soporte para el modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 y su `custom_code`. No se documentan opciones vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B MLX 6-bit | 3.973.556.832 | no disponible | safetensors MLX | nvidia-nemotron-open-model-license | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B MLX 4-bit | no disponible | no disponible | safetensors MLX | nvidia-nemotron-open-model-license | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B MLX 8-bit | no disponible | no disponible | safetensors MLX | nvidia-nemotron-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | no disponible | no disponible | BF16 | nvidia-nemotron-open-model-license | Hugging Face |

La comparación con modelos de otros autores de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia nvidia-nemotron-open-model-license impone condiciones específicas de uso; conviene revisar el acuerdo de NVIDIA antes de un despliegue comercial.
- Al ser una cuantización de 6 bits, existe una pérdida medible frente al BF16 (KL de 0,0018 en WikiText-2), pequeña pero no nula; para aplicaciones sensibles a la fidelidad numérica, la variante 8-bit reduce la divergencia a 0,000684.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas publicadas.
- Requiere `custom_code` y una versión del runtime MLX que soporte el modelo base; la incompatibilidad de versiones puede impedir la carga.
- No se documentan idiomas soportados, por lo que el rendimiento en castellano no está garantizado.
- No se dispone de información sobre sesgos, riesgo de alucinación o comportamiento en contextos largos del modelo base.
- El formato MLX limita su uso a Apple Silicon; no es portable a otras plataformas sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
