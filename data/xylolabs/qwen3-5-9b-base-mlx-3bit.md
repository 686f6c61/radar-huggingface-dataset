# Xylolabs/Qwen3.5-9B-Base-MLX-3bit

## Resumen

Qwen3.5-9B-Base-MLX-3bit es una cuantización de 3 bits en formato MLX de los pesos del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. El modelo subyacente es un transformer híbrido de Qwen que combina Gated Delta Networks (atención lineal) con capas de atención clásica y un diseño Mixture-of-Experts disperso, entrenado con fusión temprana de tokens multimodales (texto e imagen).

La versión MLX-3bit reduce el tamaño del repositorio a 4,3 GB, lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada limitada mediante la librería mlx-lm. La cuantización emplea una asignación de precisión por capas con GPTQ/OBS: 3 bits para atención y MLP, 4 bits para embeddings y cabeza de salida, y 8 bits para ciertas proyecciones de la atención lineal, manteniendo normas y parámetros de GatedDeltaNet en BF16/FP32.

El artefacto incluye además un drafter MTP de 8 bits (290 MB) para decodificación especulativa en oMLX ≥ 0.8.6rc1. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated Delta Networks (atención lineal) + atención clásica + Mixture-of-Experts disperso; multimodal con fusión temprana |
| Parametros totales | No disponible (nombre comercial "9B"; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits afín (group_size 64 y 128), 4 bits afín (embeddings y lm_head, group_size 128), 8 bits afín (in_proj_a/in_proj_b de linear_attn, group_size 64), BF16/FP32 para normas y parámetros de GatedDeltaNet |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, librería mlx (mlx-lm) |
| Tamano del repo | 4,3 GB |
| Modelo base | Qwen/Qwen3.5-9B-Base (commit 68c46c4b3498) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida que combina Gated Delta Networks —un mecanismo de atención lineal con estado recurrente— con capas de atención clásica y capas Mixture-of-Experts dispersas. La fusión temprana de tokens multimodales permite tratar texto e imagen en un espacio unificado desde el entrenamiento. Según la model card del base, el entrenamiento incluyó escalado de RL en entornos con millones de agentes y distribución de tareas progresivamente más compleja.

Esta versión concreta es una cuantización post-entrenamiento realizada por Xylolabs con técnicas OBS/GPTQ sobre los pesos BF16 del base. La asignación de precisión por grupos de capas prioriza memoria: los embeddings y lm_head (no atados) se mantienen a 4 bits, las proyecciones de atención clásica y MLP a 3 bits, y las proyecciones sensibles de la atención lineal (in_proj_a, in_proj_b) a 8 bits. Se añade un drafter MTP de 8 bits (29 tensores language_model.mtp.*) para decodificación especulativa.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en el modelo base a partir de la información proporcionada.

## Capacidades

- Generación de texto y modelado de lenguaje en modo base (pre-entrenado, no ajustado para instrucciones).
- Comprensión de imagen y texto (pipeline image-text-to-text; fusión temprana multimodal en el modelo base).
- Razonamiento, código y matemáticas, según los benchmarks reportados por Qwen para la familia Qwen3.5.
- Capacidades de agentes y entornos multi-paso (entrenamiento con RL a escala de agentes en el base).
- Multilingüe: 201 idiomas y dialectos según la model card del base.
- Decodificación especulativa mediante drafter MTP de 8 bits en oMLX ≥ 0.8.6rc1.
- Ajuste fino tipo LoRA/PEFT facilitado por tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados en el base.
- No es un modelo instruct/chat: requiere ajuste o prompting específico para interacción directa.

## Casos de uso

- Experimentación en Apple Silicon: ejecutar un modelo de ~9B en 3 bits (4,3 GB) con mlx-lm en Macs con 8-16 GB de memoria unificada para pruebas de concepto.
- Ajuste fino LoRA/PEFT: usar el base cuantizado como punto de partida para adaptación a dominios concretos con el chat template oficial, aprovechando los tokens de control entrenados.
- Investigación de cuantización: comparar la degradación KL y top-1 frente a las versiones 4, 6 y 8 bits del mismo autor sobre WikiText-2 y prosa reservada.
- Evaluación de atención lineal y MoE: estudiar el comportamiento de Gated Delta Networks en tareas de contexto largo o razonamiento multi-paso.
- Procesamiento multimodal de bajo coste: prototipos de descripción de imágenes o extracción de información visual en entornos locales sin GPU dedicada.
- Generación de texto multilingüe en local: demostraciones con cobertura de 201 idiomas y dialectos en portátiles Apple.
- Decodificación especulativa: medir la aceleración del drafter MTP de 8 bits en oMLX respecto a decodificación estándar.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización publicados por el autor frente a la referencia PyTorch BF16 (evaluada en fp16) en WikiText-2 (80×512) y prosa reservada (40×512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Prosa reservada KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,253 | 0,086613 | 85,85 % | 0,105218 | 85,62 % |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88 % | 0,032558 | 90,96 % |
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87 % | 0,001935 | 97,92 % |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94 % | 0,000736 | 98,19 % |

Las pruebas de completado en decodificación greedy con mlx-lm obtienen 7/7 en BF16 según la model card. No se reportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~4,3 GB de pesos en 3 bits; con overhead de contexto y activaciones, alrededor de 6-8 GB para ventanas moderadas.
- Diseñado para Apple Silicon: el formato MLX y la librería mlx-lm apuntan a Macs con M1/M2/M3/M4 (memoria unificada). Cabe en equipos de 8 GB justo para pesos; 16 GB recomendable.
- GPU NVIDIA/AMD: no es el objetivo del formato; requeriría reconversión, no disponible en la información proporcionada.
- Opciones de despliegue: mlx-lm (generación y servidor), oMLX ≥ 0.8.6rc1 con drafter MTP para decodificación especulativa. No compatible directamente con vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles; el drafter MTP de 290 MB añade coste de memoria mínimo a cambio de aceleración especulativa.
- El modelo base (no cuantizado) es compatible con Hugging Face Transformers, vLLM y SGLang, pero esta versión MLX-3bit no.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | KL WikiText-2 | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Xylolabs MLX 3-bit | 3-bit MLX | 4,253 GB | 0,0866 | 85,85 % | Apache 2.0 | HF (517 descargas) |
| Xylolabs MLX 4-bit | 4-bit MLX | 5,328 GB | 0,0268 | 90,88 % | Apache 2.0 | HF |
| Xylolabs MLX 6-bit | 6-bit MLX | 8,076 GB | 0,0017 | 97,87 % | Apache 2.0 | HF |
| Xylolabs MLX 8-bit | 8-bit MLX | 9,805 GB | 0,0008 | 97,94 % | Apache 2.0 | HF |
| Qwen/Qwen3.5-9B-Base | BF16 | no disponible | referencia | referencia | Apache 2.0 | HF |

Alternativas de otros autores (GGUF, AWQ, etc.) para el mismo base: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base pre-entrenado: no está ajustado para seguir instrucciones ni para chat directo; el autor desaconseja su uso directo.
- La cuantización a 3 bits produce una degradación notable: KL de 0,0866 y top-1 de 85,85 % frente a 97,94 % en 8 bits; puede afectar tareas sensibles a precisión.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque el modelo multilingüe con 201 idiomas puede heredar sesgos culturales y lingüísticos del dataset del base.
- Riesgo de alucinación: inherente a los modelos base; no se aportan métricas de calibración.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; se recomienda revisar la licencia del base y cualquier dependencia de mlx-lm (MIT).
- Compatibilidad restringida a mlx-lm y oMLX; no funciona con ecosistemas CUDA estándar sin reconversión.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño real puede diferir del nombre "9B".
- El drafter MTP requiere oMLX ≥ 0.8.6rc1; versiones anteriores no lo aprovechan.
- Contexto máximo no documentado; el uso de ventanas largas podría degradar la precisión en esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Versión 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Versión 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Versión 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Benchmark detallado del autor: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit/blob/main/BENCHMARKS.md
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
