# Xylolabs/granite-3.0-8b-instruct-MLX-8bit

## Resumen

Granite-3.0-8b-instruct-MLX-8bit es una cuantización de 8 bits en formato MLX (Apple Silicon) del modelo instructivo Granite 3.0 de 8B parámetros desarrollado por IBM Research. La conversión la ha realizado Xylolabs, que publica esta variante junto a una versión de 4 bits. El modelo base está diseñado para generación de texto conversacional, razonamiento, código y tareas de instrucciones generales, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El modelo original es un transformer decoder-only denso de 8.170.848.256 parámetros (aproximadamente 8,17B), con una ventana de contexto de 128K tokens en su versión nativa según la documentación de IBM. Esta cuantización MLX emplea cuantización afín de 8 bits con grupo de tamaño 64 y mantiene normas, escalas y sesgos en BF16, lo que preserva la calidad del modelo original con una divergencia KL muy baja respecto a la referencia BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B con calidad casi idéntica al original en hardware Apple Silicon con memoria unificada, algo útil para desarrolladores que trabajan en Mac y necesitan inferencia local sin depender de GPUs dedicadas. El repo ocupa 8,7 GB y está pensado para su uso con la librería `mlx_lm`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Granite 3.0) |
| Parámetros totales | 8.170.848.256 (8,17B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens en el modelo base; 8K–32K según memoria unificada en esta cuantización (ver tabla de hardware) |
| Tipos de cuantización | 8 bits afín, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Granite 3.0 8B instruct es un transformer decoder-only denso de IBM, entrenado sobre un corpus multilingüe y afinado con instrucciones y preferencias humanas (RLHF/DPO) para comportamiento conversacional. La información proporcionada no detalla el número exacto de tokens de entrenamiento ni la composición del dataset del modelo original.

Esta variante concreta es una cuantización post-entrenamiento en MLX de 8 bits. Según la model card, se aplicó cuantización afín de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16. La calibración de la versión de 4 bits (publicada en paralelo) usó OBS basado en Hessiano, pero para la variante de 8 bits la card no especifica calibración adicional más allá de la cuantización afín estándar. La evaluación de calidad se realizó midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada.

## Capacidades

- Generación de texto conversacional multi-turno en el modelo base.
- Razonamiento e instrucciones generales (modelo "instruct" afinado).
- Generación de código y tareas de programación (capacidad del modelo base Granite 3.0).
- Soporte de tool calling / function calling en el modelo base (según la familia Granite 3.0).
- Capacidades multilingües del modelo base (idiomas concretos no disponibles en esta información).
- Ejecución local en Apple Silicon mediante MLX, con buen equilibrio calidad/tamaño.
- No se documentan capacidades de visión ni audio en esta información.

## Casos de uso

- Asistente de código en local en un Mac: usar `mlx_lm.generate` o `mlx_lm.server` para autocompletar y explicar código sin enviar datos a la nube, aprovechando la cuantización de 8 bits con calidad casi BF16 (KL 0,0012).
- Chatbot de atención al cliente en prototipos: desplegar el modelo con `mlx_lm.server` en un Mac mini de 24 GB con contexto de 32K para conversaciones multi-turno con historial largo.
- Procesamiento de documentos largos: con 32K tokens de contexto efectivo en Mac de 24 GB o más, resumir contratos, informes o transcripciones sin trocear en exceso.
- Generación aumentada por recuperación (RAG) local: integrar el modelo como generador en un pipeline RAG que corra íntegramente en el portátil del desarrollador, útil para prototipado rápido y entornos con requisitos de privacidad.
- Evaluación y benchmarking de modelos: servir como referencia cuantizada de 8 bits para comparar calidad frente a la versión 4 bits del mismo repo (KL 0,033) y decidir el compromiso tamaño/calidad.
- Automatización de tareas de texto en macOS: clasificación, extracción y reescritura por lotes mediante scripts que llaman a `mlx_lm` en un Mac Studio con 64–128 GB de memoria unificada.
- Fine-tuning ligero o experimentación educativa: usar el modelo cuantizado como base para pruebas de prompting y agentes en entornos Apple sin GPU dedicada.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Variante | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64, BF16 normas/escalas/sesgos) | 8,68 GB | 0,001185 | 98,24% | 0,001221 | 97,99% |
| MLX 4-bit OBS (mixto 4/6/8 bits, g=64, BF16) | 5,99 GB | 0,032784 | 92,45% | 0,026210 | 91,43% |

## Requisitos de hardware

- Memoria unificada mínima: 16 GB para contexto de 8K (MacBook Air / Mac mini).
- 24 GB o más: contexto de 32K (MacBook Pro / Mac mini / Mac Studio).
- 36, 48, 64, 128 y 256 GB: contexto de 32K según la tabla del autor.
- Tamaño en disco del repo: 8,7 GB; pesos cuantizados de 8,68 GB.
- No está pensado para GPUs NVIDIA/AMD: requiere Apple Silicon y la librería MLX.
- Despliegue: `mlx_lm.generate` para inferencia puntual y `mlx_lm.server` para servir como API compatible con OpenAI (según el ecosistema MLX).
- Latencia y throughput: no disponibles en la información proporcionada.
- No cabe en GPUs de consumo tipo RTX 4090 en este formato; para esas plataformas habría que usar una cuantización GGUF o GPTQ del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Calidad de cuantización |
|---|---:|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | 8,17B | 128K nativo; 8K–32K efectivo según RAM | MLX 8 bits, Apple Silicon | Apache 2.0 | KL 0,0012 vs BF16 |
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit | 8,17B | igual | MLX mixto 4/6/8 bits, Apple Silicon | Apache 2.0 | KL 0,033 vs BF16 |
| ibm-granite/granite-3.0-8b-instruct (BF16) | 8,17B | 128K | safetensors, GPU/CPU | Apache 2.0 | referencia |

La comparación con otros modelos de 8B (Llama 3.1 8B, Qwen 2.5 7B, Mistral 7B) no está disponible en la información proporcionada, por lo que no se incluyen datos de rendimiento relativo.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU genérica sin reconversión.
- El contexto efectivo queda limitado a 8K–32K según la memoria unificada, muy por debajo de los 128K nativos del modelo base.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de esta cuantización.
- Sesgos del modelo base no documentados en esta información; conviene evaluarlos antes de producción.
- Idiomas soportados no especificados en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor de la cuantización no ofrece garantías ni soporte; el repo tiene 0 descargas y 0 likes, sin validación comunitaria.
- La cuantización de 8 bits introduce una divergencia KL pequeña pero no nula (0,0012), por lo que en tareas sensibles conviene validar contra el modelo BF16.
- No hay datos de latencia ni throughput publicados; el rendimiento dependerá del chip (M1/M2/M3/M4 y variantes Pro/Max/Ultra).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
