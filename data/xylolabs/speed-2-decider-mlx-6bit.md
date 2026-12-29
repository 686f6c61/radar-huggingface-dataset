# Xylolabs/Speed-2-Decider-MLX-6bit

## Resumen

Speed-2-Decider-MLX-6bit es una compilación cuantizada a 6 bits en formato MLX del modelo Speed-2-Decider de sKT-Ai-Labs, un modelo Mixture-of-Experts (MoE) ligero entrenado desde cero para tomar decisiones tipadas con probabilidades calibradas. Dado un estado y un conjunto de opciones, el modelo elige la óptima devolviendo una distribución de probabilidad normalizada entre las opciones candidatas. Lo publica Xylolabs Inc. como cuantización para Apple Silicon.

La relevancia de esta build concreta radica en su formato: pesos de 0,642 GB (frente a 0,793 GB de la build de 8 bits), con embeddings, embeddings atados y atención mantenidos a 8 bits y los enrutadores MoE en FP16. La conversión de `Speed2CausalLM` a `MixtralForCausalLM` se realiza sin pérdida (PCC = 1,000000), lo que permite ejecutarla directamente con `mlx-lm` en hardware Apple Silicon. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo Mixtral, mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (`group_size=64`), con embeddings y atención a 8 bits y enrutadores MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo Mixtral (`MixtralForCausalLM`) entrenado desde cero por sKT-Ai-Labs. La build de Xylolabs mapea la implementación original `Speed2CausalLM` al formato estándar de Mixtral con una correlación de 1,000000, lo que permite usar `mlx_lm.generate` sin código personalizado. La cuantización aplica 6 bits con `group_size=64` a los pesos del MoE, mientras que los embeddings (atados) y las capas de atención permanecen a 8 bits, y los enrutadores MoE se mantienen en FP16 para preservar la precisión de la selección de expertos.

Los datos de entrenamiento y las técnicas de optimización del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La evaluación de la cuantización en el modelo cuantizado se expone en la model card mediante divergencia KL media, acuerdo top-1 y tasa de acierto en 64 prompts de decisión.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones con etiquetas, selecciona la opción óptima y emite probabilidades calibradas.
- Generación de texto en modalidad conversacional con el formato `### User:` / `### Assistant:`.
- Cálculo de probabilidades normalizadas por opción (pipeline de evaluación `decide`).
- Inferencia en Apple Silicon mediante `mlx-lm`.
- Capacidad multilingüe: no disponible.
- No se documenta vision, audio, tool calling ni agentes multi-paso en la información proporcionada.

## Casos de uso

- **Enrutamiento de tickets en atención al cliente**: el modelo recibe el mensaje del cliente como estado y un conjunto de departamentos como opciones, devolviendo la etiqueta y la probabilidad. Su formato de decisión tipada encaja con este flujo sin postprocesado complejo.
- **Clasificación binaria en producción**: con opciones `true`/`false` (por ejemplo, "¿devolver?", "¿es fraude?"), el modelo devuelve probabilidad calibrada para umbralizar según la política de negocio.
- **Procesamiento local en Mac para tareas de agente**: con 0,642 GB de pesos y ejecución vía `mlx-lm`, es viable en MacBook con memoria unificada limitada para sustituir llamadas a API en bucles de decisión de un agente.
- **A/B test de decisiones en pipelines de eval**: la build 6-bit alcanza un 90,19 % de acuerdo top-1 y 92,2 % en 64 prompts de decisión, lo que permite ejecutar suites de evaluación locales de forma rápida.
- **Asistente de triaje en flujos conversacionales**: precediendo al modelo grande de conversación, filtra y etiqueta la intención antes de pasar el contexto al generador principal.
- **Decisión en entornos de memoria muy restringida**: al disponer de builds de 3, 4, 6 y 8 bits en MLX (0,416–0,793 GB), se puede degradar la cuantización según el presupuesto de memoria y la precisión aceptable.

## Benchmarks y rendimiento

Evaluación de la cuantización publicada por Xylolabs:

| Variante | Pesos (GB) | KL medio | Top-1 medio | Acierto en 64 decisiones |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,416 | 0,045838 | 81,67 % | 53/64 (82,8 %) |
| Xylolabs MLX 4-bit | 0,491 | 0,024807 | 87,34 % | 58/64 (90,6 %) |
| Xylolabs MLX 6-bit | 0,642 | 0,015532 | 90,19 % | 59/64 (92,2 %) |
| Xylolabs MLX 8-bit | 0,793 | 0,014588 | 90,58 % | 60/64 (93,8 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 0,642 GB en pesos para la build 6-bit; el modelo base en bfloat16 en CUDA está referenciado en la model card del constructor.
- GPU: esta build está pensada para Apple Silicon (MLX). En CUDA, la model card del modelo base indica ejecución con `device_map="cuda"`, sin requisitos concretos documentados.
- Cabe en GPU de consumo: sí, por volumen de pesos; para MLX requiere Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`); la model card enlaza formatos GGUF y NVFP4 como alternativas en otras builds de Xylolabs, y el modelo base con `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pesos | Cuantización | Licencia | Disponibilidad | Rendimiento de decisión (64 prompts) |
|---|---|---|---|---|---|
| Speed-2-Decider MLX 3-bit | 0,416 GB | 3 bits MLX | Apache 2.0 | HF Xylolabs | 53/64 (82,8 %) |
| Speed-2-Decider MLX 4-bit | 0,491 GB | 4 bits MLX | Apache 2.0 | HF Xylolabs | 58/64 (90,6 %) |
| **Speed-2-Decider MLX 6-bit** | **0,642 GB** | **6 bits MLX** | **Apache 2.0** | **HF Xylolabs** | **59/64 (92,2 %)** |
| Speed-2-Decider MLX 8-bit | 0,793 GB | 8 bits MLX | Apache 2.0 | HF Xylolabs | 60/64 (93,8 %) |

No se identifican modelos comparables de otros autores en la información disponible.

## Limitaciones y advertencias

- Los parámetros totales y activos del modelo base no se publican en la información disponible; no se debe inferir tamaño a partir del tamaño del repo ni del recuento de parámetros.
- La longitud de contexto, los idiomas soportados y los datos de entrenamiento no están documentados.
- La cuantización introduce degradación medible: 90,19 % de acuerdo top-1 frente a 90,58 % en 8 bits, y 92,2 % frente a 93,8 % en decisiones.
- El modelo está especializado en decisiones tipadas; no se documenta su comportamiento en generación abierta, código o matemáticas.
- Los enrutadores MoE en FP16 y los embeddings/atención en 8 bits implican que la cuantización no es homogénea; los cálculos de mejora de memoria deben considerar los pesos mixtos.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de notificación habituales; requiere mantener avisos de copyright.
- El alcance del recuento de parámetros no está verificado en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Variante 3 bits: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Formato GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de utilidades de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
