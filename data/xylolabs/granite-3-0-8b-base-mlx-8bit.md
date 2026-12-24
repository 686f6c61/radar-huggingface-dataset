# Xylolabs/granite-3.0-8b-base-MLX-8bit

## Resumen

`Xylolabs/granite-3.0-8b-base-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx` y `ml-explore/mlx-lm`. Se trata de un modelo de generación de texto (no instruct, sin ajuste por instrucciones) orientado a servir como base para fine-tuning o para tareas de continuación de texto en hardware Apple.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con un compromiso medido entre tamaño y fidelidad numérica: la cuantización de 8 bits ocupa 8,68 GB y mantiene una divergencia KL media de 0,000809 frente a la referencia BF16 en WikiText-2, con un 98,28 % de acuerdo top-1. El repositorio incluye además una variante de 4 bits con cuantización OBS para equipos con menos memoria unificada.

El modelo hereda la licencia Apache 2.0 del modelo base de IBM y se distribuye en safetensors con pesos cuantizados en MLX. No se dispone de información sobre idiomas soportados, datos de entrenamiento ni benchmarks estándar en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `ibm-granite/granite-3.0-8b-base`; detalles no disponibles en la información proporcionada) |
| Parametros totales | 8B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K según la tabla de hardware del autor; 8K en equipos de 16 GB de memoria unificada |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base `ibm-granite/granite-3.0-8b-base`; únicamente se indica que se trata de un modelo de 8B parámetros de generación de texto. Esta publicación concreta es una cuantización post-entrenamiento en MLX con cuantización affine de 8 bits y tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precisión numérica.

El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,000809 y 98,28 % de acuerdo top-1 en WikiText-2, y 0,000948 / 98,11 % en un conjunto held-out de prosa. La variante 4-bit OBS del mismo autor reduce el tamaño a 5,99 GB a costa de un aumento notable de la divergencia KL (0,0249 en WikiText-2, 92,05 % top-1). No se dispone de información sobre datos de entrenamiento, RLHF, DPO ni innovaciones técnicas del modelo base.

## Capacidades

- Generación de texto autoregresiva en modo base (continuación de texto, no ajuste por instrucciones).
- Sirve como punto de partida para fine-tuning supervisado o instruccional.
- Capacidad de razonamiento y generación de código heredada del modelo base (no verificada en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (al ser un modelo base, no se espera soporte nativo de chat ni de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Fine-tuning supervisado en Apple Silicon: el modelo base cuantizado en 8 bits permite ajustar o adaptar el modelo en Macs con 24 GB o más de memoria unificada sin necesidad de GPU dedicada, usando `mlx-lm`.
- Generación de texto en local para prototipado: útil para experimentar con prompts de continuación y evaluar el comportamiento del modelo base antes de pasar a una variante instruct.
- Investigación sobre cuantización: el repositorio publica métricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio reproducible para comparar técnicas de cuantización (8-bit affine frente a 4-bit OBS).
- Aplicaciones de escritorio en macOS: integrable en apps nativas que usen MLX para tareas de autocompletado, resumen o generación de borradores sin conexión a la nube.
- Evaluación comparativa de hardware: la tabla de hardware del autor (16 GB a 256 GB de memoria unificada, con contexto de 8K a 32K) facilita dimensionar despliegues en distintos modelos de Mac.
- Base para destilación o adaptación a dominios específicos: al ser un modelo base de 8B con licencia Apache 2.0, puede reentrenarse o adaptarse a dominios verticales sin restricciones de licencia comercial.
- Servicio de inferencia en red local: ejecutable con `mlx_lm.generate` o mediante servidores compatibles con MLX para exponer el modelo a otras aplicaciones dentro de una red doméstica o de laboratorio.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Modelo | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 8,68 GB | 0,000809 | 98,28 % | 0,000948 | 98,11 % |
| Xylolabs MLX 4-bit (OBS) | 5,99 GB | 0,024944 | 92,05 % | 0,020731 | 91,77 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,68 GB de pesos en 8 bits; el autor recomienda 16 GB de memoria unificada como mínimo para contexto de 8K.
- GPU recomendadas: hardware Apple Silicon exclusivamente (MLX no soporta CUDA). La tabla del autor cubre MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/granite-3.0-8b-base-MLX-8bit --prompt "Hello"`), y el run guide del Model Zoo de Xylolabs. No compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Contexto según memoria: 8K con 16 GB; 32K con 24 GB o más (según la tabla del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-8bit | 8B (no verificado) | Hasta 32K (8K en 16 GB) | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 243 descargas |
| Xylolabs/granite-3.0-8b-base-MLX-4bit | 8B (no verificado) | No disponible | MLX safetensors 4-bit OBS | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-base | 8B | No disponible en esta ficha | Safetensors (BF16) | Apache 2.0 | Hugging Face (modelo base oficial) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros fabricantes (Llama, Mistral, Qwen, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no responde bien a formatos de chat ni a instrucciones directas sin fine-tuning previo.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B; no se han publicado evaluaciones de seguridad o factualidad en la información disponible.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento en castellano sin validación previa.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; requiere conversión para otros backends.
- La cuantización de 8 bits introduce una divergencia numérica pequeña pero no nula frente a BF16 (KL ~0,0008), que puede acumularse en generaciones largas.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño de pesos (8,68 GB) es el dato fiable para dimensionar memoria.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de IBM puede tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card del modelo base.
- No se han publicado datos de sesgos, toxicidad ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
