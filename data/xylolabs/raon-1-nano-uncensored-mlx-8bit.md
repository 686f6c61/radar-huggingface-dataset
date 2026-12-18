# Xylolabs/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. Se trata de una variante "abliterated" y sin censura, pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`, y que omite el bloque MTP (multi-token prediction) del modelo original. El modelo base es un transformers de KRAFTON orientado a generacion de texto conversacional en coreano e ingles.

La relevancia de esta ficha radica en que combina tres factores poco frecuentes: cuantizacion de 8 bits para el runtime MLX de Apple, un proceso de abliteration que elimina mecanismos de rechazo, y una licencia Apache 2.0 permisiva. El repositorio ocupa 3.4 GB y esta etiquetado como `text-generation` con soporte para `ko` y `en`.

No se dispone de informacion detallada sobre la arquitectura interna, el numero de parametros ni los datos de entrenamiento en la informacion proporcionada; los apartados correspondientes lo indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 8 bits del checkpoint KRAFTON/Raon-1-nano, realizada con el runtime MLX de Apple. La model card indica que se ha eliminado el bloque MTP (multi-token prediction) presente en el modelo original, lo que reduce el tamano y simplifica la inferencia en `mlx-lm`. Al tratarse de una variante "abliterated", se ha aplicado una tecnica de abliteration para eliminar direcciones de activacion asociadas al rechazo de peticiones, lo que da lugar a un modelo "uncensored".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card incluye metricas de fidelidad de la cuantizacion frente al BF16 original: divergencia KL de 0.006216 en Wiki, 0.016426 en Chat y 0.007997 en Held, con una tasa de coincidencia top-1 del 94.83%, 93.84% y 95.27% respectivamente. En la evaluacion de rechazo (HarmBench-200 y Alpaca-100 con thinking desactivado) el modelo obtiene 1.0% y 0.0% de rechazo, coherente con el proceso de abliteration.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento opcional: la model card menciona que se puede activar o desactivar el thinking mediante `--chat-template-config '{"enable_thinking": false}'`; por defecto el modelo puede emitir etiquetas think.
- Comportamiento "uncensored": no rechaza peticiones que el modelo base podria rechazar, segun las metricas de HarmBench-200 y Alpaca-100.
- Ejecucion en Apple Silicon mediante `mlx-lm`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades de agente multi-paso: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta cuantizado a 8 bits en MLX y puede ejecutarse con `mlx_lm.generate` en equipos con memoria unificada, lo que permite desplegar un modelo conversacional sin GPU dedicada.
- Generacion de texto conversacional en coreano e ingles: adecuado para asistentes y chatbots en esos dos idiomas, con la salvedad de que el modelo no aplica rechazo.
- Investigacion sobre abliteration y seguridad: util como referencia para estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo, comparando con el BF16 original.
- Evaluacion de fidelidad de cuantizacion: las metricas KL y top-1 publicadas permiten usar el modelo como caso de estudio de cuantizacion 8-bit en MLX.
- Prototipado de pipelines de generacion de texto en entornos de desarrollo con macOS, aprovechando la integracion con `mlx-lm` y `transformers`.
- Experimentos de generacion con modo thinking activado o desactivado, segun el caso de uso, para comparar respuestas directas frente a respuestas con razonamiento.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al BF16 original, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K, etc.):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 8-bit | 3.36 GB | 0.006216 / 94.83% | 0.016426 / 93.84% | 0.007997 / 95.27% | 6/7 (BF16: 6/7) | 1.0% / 0.0% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3.4 GB, por lo que la inferencia en 8 bits requiere aproximadamente esa cantidad de memoria unificada en Apple Silicon (no se dispone de cifra oficial de VRAM).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente para alojar los pesos; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos ~4 GB de memoria unificada disponible, aunque no se dispone de requisitos oficiales.
- Opciones de despliegue: `mlx-lm` (libreria oficial del formato), con `mlx_lm.generate` y `--trust-remote-code`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no consumen pesos MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | BF16 (segun model card) | no disponible en la informacion | Hugging Face |
| Otras variantes uncensored de Raon-1-nano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El proceso de abliteration elimina mecanismos de rechazo; el modelo puede generar contenido que el modelo base rechazaria, con los riesgos asociados en produccion.
- Las tasas de rechazo publicadas (1.0% en HarmBench-200 y 0.0% en Alpaca-100) indican que el modelo practicamente no aplica filtros de seguridad.
- Solo soporta coreano e ingles; no hay informacion sobre otros idiomas.
- No se dispone de datos sobre longitud de contexto, parametros ni sesgos conocidos.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- La cuantizacion a 8 bits introduce divergencia respecto al BF16 original (KL de hasta 0.016426 en Chat), lo que puede afectar a tareas sensibles a la precision.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.
- La model card referencia rutas de imagenes y repositorios bajo el usuario `hletrd`, distinto del autor `Xylolabs`; conviene verificar la procedencia de los artefactos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit/blob/main/LICENSE
