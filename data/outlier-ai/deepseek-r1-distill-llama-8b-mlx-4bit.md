# Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Llama-8B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo DeepSeek-R1-Distill-Llama-8B, publicada por Outlier-Ai para ejecucion local en Apple Silicon (chips M1, M2, M3 y M4). El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Llama de 8.000 millones de parametros, orientado a generacion de texto con razonamiento explicito mediante cadena de pensamiento (etiquetas think). La conversion mantiene los pesos originales y la licencia MIT, y solo modifica el formato en disco: safetensors MLX 4-bit con group size 64 y cuantizacion simetrica, junto con el tokenizer y la plantilla de chat.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 8B en equipos Mac sin conexion a la nube, con un peso en disco de aproximadamente 4,5 GB. Es compatible con la libreria mlx-lm 0.31.x y esta pensado para inferencia local en macOS con Metal, lo que lo hace adecuado para entornos de desarrollo, prototipado y aplicaciones de escritorio con requisitos de privacidad. No es un modelo entrenado por Outlier-Ai, sino una redistribucion cuantizada del checkpoint oficial de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), destilado de DeepSeek-R1 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64, simetrica) |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX 4-bit (shards `model.safetensors`), con `config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Llama-8B, un destilado de DeepSeek-R1 sobre la arquitectura Llama de 8B. La model card de esta conversion no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. La arquitectura es un transformer decoder-only estandar de la familia Llama, con soporte de cadena de pensamiento mediante etiquetas think, segun las etiquetas y ejemplos de la model card.

La innovacion de esta publicacion concreta es exclusivamente el formato: una cuantizacion a 4 bits en MLX con group size 64 y cuantizacion simetrica, empaquetada como safetensors compatible con `mlx-lm` 0.31.x. No se introducen cambios en los pesos originales ni en la plantilla de chat mas alla del repackaging para Apple Silicon. La model card indica que los numeros de rendimiento que aparecen en la misma proceden de experimentos internos y no de pruebas de release.

## Capacidades

- Generacion de texto y razonamiento explicito mediante cadena de pensamiento (etiquetas think).
- Resolucion de problemas matematicos y de logica, con ejemplos en la model card sobre problemas de palabras, cuadriculas de logica y calculo de proporciones.
- Generacion de codigo y tareas de instruccion general, segun las etiquetas `instruct` y `chat`.
- Conversacion multi-turno mediante plantilla de chat (`chat_template.jinja`).
- Capacidades multilingues declaradas para diez idiomas: ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe.
- Ejecucion local sin nube y sin conexion (etiquetas `no-cloud`, `offline`, `on-device`, `private`).
- No se declara soporte de vision, audio, tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento local en macOS: ejecutar el modelo con `mlx-lm` en un Mac con chip M1-M4 para resolver problemas de logica y matematicas sin enviar datos a la nube, aprovechando su cadena de pensamiento y su peso de 4,5 GB en disco.
- Prototipado de aplicaciones de escritorio: integrar el modelo mediante la API de Python de `mlx-lm` (`load` y `generate`) en una app macOS que necesite inferencia offline con requisitos de privacidad.
- Educacion y tutoria: usar los ejemplos de la model card (problemas de palabras, cuadriculas de logica) como base para un tutor interactivo que muestre el razonamiento paso a paso.
- Procesamiento de texto multilingue en local: atender consultas en espanol, frances, aleman, japones, coreano o arabe en un entorno sin conexion, gracias a los diez idiomas declarados.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la perdida de calidad de la cuantizacion 4-bit MLX frente al checkpoint original de DeepSeek-R1-Distill-Llama-8B en tareas de razonamiento.
- Chat conversacional de uso personal: desplegar un asistente de chat con plantilla de chat incluida en equipos Mac con memoria unificada, sin depender de servicios externos.
- Investigacion sobre destilacion de modelos de razonamiento: analizar el comportamiento de un destilado de R1 en tareas de cadena de pensamiento ejecutado en hardware de consumo Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros que aparecen en ella proceden de experimentos internos y no de pruebas de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamano del repositorio es de 4,5 GB, lo que da una referencia del espacio en disco necesario, pero no se debe inferir el tamano de los pesos ni la VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: Apple Silicon con Metal (chips M1, M2, M3 y M4), segun las etiquetas de la model card; no se declara soporte para GPU NVIDIA ni AMD.
- Cabe en hardware de consumo: si, en equipos Mac con Apple Silicon; la model card menciona MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI `python -m mlx_lm.generate` y API de Python `load`/`generate`); no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-MLX-4bit (este) | No disponible (base de 8B) | No disponible | MLX 4-bit safetensors | MIT | Hugging Face, 640 descargas |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (Outlier-Ai) | No disponible (base de 7B) | No disponible | MLX 4-bit safetensors | No disponible | Hugging Face, 1.932 descargas |
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit (Outlier-Ai) | No disponible (base de 14B) | No disponible | MLX 4-bit safetensors | No disponible | Hugging Face, 1.087 descargas |
| DeepSeek-R1-Distill-Qwen-32B-MLX-4bit (Outlier-Ai) | No disponible (base de 32B) | No disponible | MLX 4-bit safetensors | No disponible | Hugging Face, 1.353 descargas |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un destilado de DeepSeek-R1, hereda las limitaciones del modelo base, que no se detallan aqui.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; la generacion con cadena de pensamiento no elimina el riesgo de respuestas incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada; los diez idiomas soportados se indican como etiquetas, sin niveles de calidad por idioma.
- Restricciones de licencia: licencia MIT heredada del modelo base; se recomienda consultar la model card oficial de `deepseek-ai/DeepSeek-R1-Distill-Llama-8B` para el texto canonico y posibles restricciones de uso.
- Caveat de produccion: la model card aclara que esta conversion no se distribuye en la app Outlier y que los numeros de rendimiento proceden de experimentos internos, no de pruebas de release; ademas, el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Compatibilidad limitada: solo se declara soporte para MLX y Apple Silicon; no hay garantia de funcionamiento en otras plataformas o runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Outlier (app): https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-32B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-14B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
