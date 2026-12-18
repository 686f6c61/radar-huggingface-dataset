# Xylolabs/Qwen3.6-27B-MLX-8bit

## Resumen

Qwen3.6-27B-MLX-8bit es una conversión cuantizada a 8 bits del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con la librería MLX de Apple (mlx-lm). Se trata de un modelo de generación de texto y conversación, de arquitectura transformer y 27.000 millones de parámetros, optimizado para ejecutarse en hardware de Apple Silicon (chips de la serie M) mediante el framework MLX.

La conversión es solo de texto: según la model card, se han eliminado la torre de visión y la capa MTP (multi-token prediction) del modelo original. El modelo está cuantizado a 8 bits con GPTQ/OBS, y la card reporta una divergencia KL de 0,002949 frente al BF16 en WikiText-2 y una tasa de acuerdo top-1 del 98,00 %, lo que indica una degradación muy baja respecto al modelo de referencia.

Su relevancia radica en que permite ejecutar un modelo de 27B en equipos Apple con memoria unificada, manteniendo una fidelidad numérica muy alta respecto al BF16, con licencia Apache 2.0 y un tamaño de repositorio de 28,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.6, base Qwen/Qwen3.6-27B) |
| Parametros totales | 27B (según nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (OBS/GPTQ); la familia Xylolabs ofrece también 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits del modelo base Qwen/Qwen3.6-27B, de arquitectura transformer y 27.000 millones de parámetros. La conversión a MLX elimina la torre de visión y la capa MTP del modelo original, por lo que el resultado es estrictamente de texto. La cuantización se realizó con técnicas OBS/GPTQ sobre los pesos convertidos a MLX; la model card no detalla el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La model card indica que el modelo "piensa" por defecto (modo thinking), y que se puede desactivar pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`. No se menciona decodificación especulativa ni atención lineal en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Modo thinking activado por defecto, desactivable mediante configuración de plantilla de chat.
- Capacidades de razonamiento y código heredadas del modelo base Qwen3.6-27B (no se detallan en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Visión: no soportada (la torre de visión se eliminó en la conversión).
- Audio: no disponible.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: el modelo está en formato MLX y puede ejecutarse con `mlx_lm.generate` o `mlx_lm.chat`, aprovechando la memoria unificada de los chips M para un modelo de 27B en 8 bits (28,6 GB de pesos).
- Asistente conversacional de escritorio: con el modo chat de mlx-lm, puede gestionar conversaciones multi-turno en local sin conexión, útil para entornos con requisitos de privacidad.
- Generación de texto y resúmenes en pipelines offline: al ser solo texto y con licencia Apache 2.0, se puede integrar en flujos de procesamiento de documentos en máquinas Apple.
- Prototipado de aplicaciones de razonamiento: el modo thinking por defecto permite obtener cadenas de razonamiento para tareas de análisis; se puede desactivar para respuestas directas y menor latencia.
- Evaluación comparativa de cuantizaciones: la familia Xylolabs publica versiones de 3, 4, 6 y 8 bits con métricas KL y top-1, lo que permite elegir el equilibrio tamaño/fidelidad en un mismo hardware.
- Desarrollo de aplicaciones con mlx-lm: la API de la librería permite integrar el modelo en scripts Python para generación de texto por lotes en local.
- Sustitución de modelos BF16 en equipos con memoria limitada: la baja degradación reportada (KL 0,002949 en WikiText-2, top-1 98,00 %) lo hace adecuado cuando no cabe el BF16 pero se necesita alta fidelidad.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente al mismo modelo en BF16 (WikiText-2: 80 chunks de 512 tokens; texto held-out: 40 chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,002949 | 98,00 % | 0,001016 | 98,56 % |
| Xylolabs MLX 6-bit | 21,856383 GB | 0,005205 | 97,564 % | 0,003258 | 98,029 % |
| Xylolabs MLX 4-bit | 15,494803 GB | 0,028544 | 93,564 % | 0,036375 | 94,108 % |
| Xylolabs MLX 3-bit | 13,400928 GB | 0,081288 | 88,784 % | 0,114786 | 88,716 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos en 8 bits ocupan 28,58 GB; se necesita memoria unificada suficiente para pesos más caché KV, por lo que se recomienda al menos 32 GB de memoria unificada (no confirmado en la información disponible).
- GPU recomendadas: hardware Apple Silicon (chips de la serie M); el modelo usa la librería MLX, no CUDA.
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA/AMD; en Apple Silicon, los equipos con 32 GB o más de memoria unificada son los candidatos razonables.
- Opciones de despliegue: mlx-lm (versión 0.32.2 indicada en la card) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B | No disponible | 28,58 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | No disponible | 21,86 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B | No disponible | 15,49 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | No disponible | Apache 2.0 | No disponible |

Las alternativas de la misma familia permiten intercambiar tamaño por fidelidad: la versión 6-bit reduce el tamaño un 23,5 % con un aumento de KL de 0,002949 a 0,005205 en WikiText-2; la 4-bit reduce el tamaño un 45,8 % con KL 0,028544. Para comparar con modelos de otros autores de la misma categoría, no hay datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión solo de texto: no incluye la torre de visión ni la capa MTP del modelo original, por lo que no soporta tareas multimodales.
- El modo thinking está activado por defecto; en producción conviene desactivarlo si se busca menor latencia y respuestas directas.
- La cuantización introduce degradación numérica: aunque baja en 8 bits (KL 0,002949, top-1 98,00 %), no es idéntica al BF16.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo NOTICE incluido en el repositorio.
- Dependencia de mlx-lm 0.32.2: la card fija esa versión; versiones distintas pueden requerir ajustes.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM; el dato de tamaño relevante es el del repositorio (28,6 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Versión 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Versión 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Versión 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
