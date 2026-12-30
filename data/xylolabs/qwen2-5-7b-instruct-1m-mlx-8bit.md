# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit

## Resumen
Qwen2.5-7B-Instruct-1M-MLX-8bit es una cuantización a 8 bits del modelo Qwen2.5-7B-Instruct-1M (Qwen team), publicada por Xylolabs y optimizada para ejecutarse con MLX en Apple Silicon. El modelo original es un transformer de 7.000 millones de parámetros con soporte nativo de contexto extendido hasta 1 millón de tokens y capacidad de generación de texto conversacional con tool calling.

La cuantización 8-bit aplica cuantización afín con grupo de 64 y mantiene las normas, deltas y sesgos en BF16, logrando una divergencia KL media de 0,00134 frente al modelo BF16 de referencia sobre WikiText-2 (97,58% de coincidencia top-1). El repositorio ocupa 8,09 GB, lo que permite ejecutar el modelo en Mac con 16 GB de memoria unificada (con ventana de 8K) y hasta 32K de contexto en configuraciones de 24 GB o superiores.

Es relevante para desarrolladores en macOS porque ofrece una vía sencilla (mlx-lm) para desplegar localmente un modelo instructivo de 7B con calidad cercana al BF16 original y contexto largo, sin requerir GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, dense) |
| Parámetros totales | 7B (modelo base Qwen2.5-7B-Instruct-1M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M en el base; según hardware en MLX: 8K en 16 GB y 32K en 24 GB o más (según model card) |
| Tipos de cuantización | 8-bit affine g=64, BF16 norms/scales/biases; MLX |
| Idiomas soportados | No disponible (los idiomas del repo figuran como no disponibles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamaño del repositorio | 8,09 GB |
| Biblioteca | mlx / mlx-lm |

## Arquitectura y entrenamiento
El modelo base es Qwen2.5-7B-Instruct-1M, un transformer denso de 7.000 millones de parámetros derivado de Qwen2.5-7B-Instruct y ajustado para soportar un contexto de hasta 1 millón de tokens. Esta publicación no reentrena el modelo: aplica cuantización a 8 bits en formato affine con grupo de tamaño 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la precisión. El resultado son pesos MLX compatibles con mlx-lm.

La model card reporta la fidelidad frente al BF16 de referencia: sobre WikiText-2, divergencia KL media de 0,00134 y coincidencia top-1 del 97,58%; sobre prosa retenida, KL de 0,00109 y coincidencia top-1 del 98,08%. No se proporcionan detalles sobre datos de entrenamiento, número de tokens ni técnicas de ajuste (RLHF/DPO) en la información disponible de esta cuantización.

## Capacidades
- Generación de texto instructiva y conversacional multi-turno.
- Razonamiento y resolución de tareas generales (heredadas del modelo base Qwen2.5-7B-Instruct-1M).
- Contexto extendido hasta 1M tokens en el modelo base; limitado en MLX a 8K–32K según memoria unificada.
- Soporte de tool calling / function calling (capacidad del base Qwen2.5-Instruct).
- Capacidades multilingües (soporte del base Qwen2.5; no detallado en el repo).
- Ejecución local en Apple Silicon mediante mlx-lm.
- Fidelidad cercana al BF16 en 8-bit (97,58% top-1 en WikiText-2).

## Casos de uso
- Asistente local en Mac para desarrollo de software: usando mlx-lm y un MacBook con 24 GB o más, se puede ejecutar en local con contexto de 32K para generar código y revisar diffs sin enviar datos a servicios externos.
- Procesamiento de documentos muy largos en el Mac Studio (con 128 GB o más): explotando el contexto largo hasta 32K en MLX, o usando el base 1M si se dispone de otro entorno de despliegue, para resumir o extraer información de informes extensos.
- Automatización de tareas con agentes: integrando el modelo en flujos de razonamiento multi-paso con tool calling (Qwen2.5-Instruct soporta function calling) para una CLI local de escritorio.
- Chatbot de prototipado rápido: el quickstart con `mlx_lm.generate` permite validar prompts y comportamientos conversacionales en minutos en un MacBook Air de 16 GB con ventana de 8K.
- Evaluación de fidelidad de cuantizaciones: el modelo sirve como referencia 8-bit para comparar frente a la variante 4-bit (OBS) con las métricas de KL y top-1 publicadas.
- Generación de texto creativo o redacción asistida en local, aprovechando la licencia Apache 2.0 para uso comercial y la ejecución sin conexión.
- Pipelines de análisis de código repositorio por repositorio en entornos privados, con integración directa en scripts Python vía mlx-lm.

## Benchmarks y rendimiento
Métricas de fidelidad de la cuantización frente al modelo BF16 de referencia (publicadas en la model card):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 8,09 GB | 0,00134 | 97,58% | 0,00109 | 98,08% |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,02837 | 91,71% | 0,02168 | 93,14% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Memoria unificada mínima: 16 GB en MacBook Air / Mac mini para la variante 8-bit, con ventana de contexto de 8K.
- Memoria recomendada: 24 GB o más (MacBook Pro / Mac mini) para contexto de 32K; el modelo permanece en la variante 8-bit hasta 256 GB según la tabla de la model card.
- No cabe en GPU consumer con less de 8 GB de VRAM (tamaño del repo 8,09 GB); no se describe soporte CUDA en la información disponible.
- Opciones de despliegue: mlx-lm (python / CLI), integración como librería Python en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentación proporcionada.
- Latencia y throughput: no disponibles.
- Compatibilidad: exclusiva Apple Silicon (MLX), no diseñada para NVIDIA o AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Tamaño | Fidelidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7B | 1M base; 8K–32K en MLX | 8-bit affine | Apache 2.0 | 8,09 GB | 97,58% top-1 (WikiText-2) |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7B | 1M base | 4-bit OBS | Apache 2.0 | 4,39 GB | 91,71% top-1 (WikiText-2) |
| Qwen/Qwen2.5-7B-Instruct-1M (BF16 original) | 7B | 1M | BF16 | Apache 2.0 | ~15 GB | Referencia |

## Limitaciones y advertencias
- Modelo destinado exclusivamente a entornos Apple Silicon con MLX; no es portable a CUDA sin conversión.
- La ventana de contexto útil en MLX está limitada a 8K o 32K según memoria, muy por debajo del 1M del modelo base.
- Al ser una cuantización 8-bit, se introduce una pequeña degradación (KL ~0,0013) frente al BF16; no es idéntico al modelo original.
- Riesgo de alucinación y sesgos heredados de Qwen2.5-7B-Instruct-1M base; conviene validar en tareas críticas.
- No se detallan idiomas soportados en el repo; usar con cautela en idiomas distintos del inglés y chino (los del base Qwen2.5).
- La licencia Apache 2.0 permite uso comercial; consultar las condiciones del modelo base para atribuciones.
- Repositorio con 345 descargas y 0 likes; comunidad limitada, sin garantía de mantenimiento continuado.
- No se publican resultados de benchmarks de tareas ni latencias en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
