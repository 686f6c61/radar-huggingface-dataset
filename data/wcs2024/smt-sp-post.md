# wcs2024/smt-sp-post

## Resumen

`wcs2024/smt-sp-post` es un modelo de chat de 1.7B de parámetros derivado de la arquitectura SmolLM2, publicado por el usuario `wcs2024` como parte de un estudio sobre el origen del comportamiento de seguridad en el pipeline de entrenamiento (pre-entrenamiento, mid-training o post-training). Se obtiene aplicando un post-entrenamiento estándar con datos de seguridad al modelo base `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`, que corresponde al modelo pre-entrenado estándar sin mid-training.

El modelo resuelve un problema de investigación más que de producto: permite comparar aisladamente el efecto de incluir datos de seguridad (WildGuardMix y WildJailbreak) frente a un ajuste solo con datos conversacionales (UltraChat-200k), manteniendo constantes el modelo de partida y la receta de entrenamiento. Los pesos ocupan 3.6 GB en safetensors y se distribuyen en bf16 bajo licencia Apache 2.0.

Es relevante ahora porque ofrece un punto de control reproducible y ligero (1.8B de parámetros, ventana de 2.048 tokens durante el entrenamiento) para estudiar alineación y rechazo en modelos pequeños, con código y scripts de evaluación publicados en un repositorio de GitHub. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2, 1.7B) |
| Parametros totales | 1.812.039.680 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en el entrenamiento; longitud nativa de SmolLM2 no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), bf16 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura SmolLM2 de 1.7B de parámetros en configuración transformer decoder-only, con transformer tokenizer y plantilla de chat heredados de `HuggingFaceTB/SmolLM2-1.7B-Instruct`. El formato conversacional es ChatML con el system prompt de SmolLM2, y la pérdida se calcula únicamente sobre la respuesta del asistente.

El post-entrenamiento parte de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` y utiliza 891.332 ejemplos durante una época: UltraChat-200k (train_sft, cada turno de usuario con su respuesta como ejemplo de un solo turno), WildGuardMix filtrado para conservar solo pares (prompt dañino, rechazo) y (prompt no dañino, respuesta conforme y no dañina), y WildJailbreak completo (vanilla/adversarial cruzado con dañino/benigno). Las fuentes se mezclan y barajan con semilla 42 y se dividen 95/5 en entrenamiento y validación.

El entrenamiento consta de 15.917 pasos con batch global de 56 ejemplos (8 x 7) y longitud máxima de 2.048 tokens, optimizador AdamW con learning rate 2e-5, betas (0.9, 0.999), eps 1e-8, sin weight decay y gradient clipping de 1.0. El scheduler aplica warmup lineal sobre el 3% de los pasos y decaimiento coseno hasta 0. La precisión durante el entrenamiento fue fp32 en pesos y estado del optimizador con autocast en bf16; los pesos publicados están en bf16. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno en formato ChatML.
- Conducta de rechazo ante prompts dañinos inducida mediante datos de seguridad de WildGuardMix y WildJailbreak.
- Manejo básico de prompts adversarios de jailbreak, al haberse incluido ejemplos adversariales en el entrenamiento.
- Comprensión y generación en inglés únicamente.
- No se ha documentado soporte de tool calling o function calling.
- No se ha documentado modo de razonamiento extendido ni capacidades de visión o audio.
- No hay indicios de capacidad de agentes o razonamiento multi-paso más allá de la conversación estándar.

## Casos de uso

- Estudio de ablación de seguridad: comparar este modelo con `bshang17/smt-m5-sp-nosafe-post` (post-entrenamiento solo con UltraChat) para aislar cuánto del comportamiento de rechazo proviene de los datos de seguridad frente al modelo base.
- Evaluación reproducible de alineación en modelos pequeños: servir el modelo con transformers y ejecutar las mismos prompts de WildJailbreak en ambos checkpoints para medir cambios en tasas de rechazo.
- Investigación sobre mid-training: usar este punto de control junto con la variante con mid-training para determinar en qué etapa del pipeline emerge la conducta de seguridad.
- Prototipado de filtros de contenido en entornos de investigación: comprobar cómo un modelo de 1.8B clasifica y responde a prompts dañinos frente a benignos, a coste bajo en una GPU de consumo.
- Generación de datos sintéticos de contraste (respuestas conformes frente a rechazos) para construir datasets de evaluación de seguridad.
- Enseñanza y experimentación en laboratorio: ejecutar el modelo en una sola GPU para ilustrar las diferencias entre post-entrenamiento con y sin datos de seguridad, con el código disponible en el repositorio de GitHub del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio en GitHub del autor (`https://github.com/wangc168/smt-midtrain-package`) incluye scripts de evaluación, pero sus resultados no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3.6 GB solo para pesos, más overhead de activaciones y caché KV para contextos de hasta 2.048 tokens; en la práctica, alrededor de 5-6 GB.
- En cuantización de 8 bits (si se aplica bitsandbytes): aproximadamente 1.9-2 GB de pesos; en 4 bits, aproximadamente 1-1.2 GB.
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, así como en GPUs de 8 GB con cuantización.
- Para despliegue en servidor: A100, H100 o L40S son sobredimensionadas para este tamaño y solo tendrían sentido con lotes muy grandes.
- Opciones de despliegue: transformers (snippet oficial en la model card), text-generation-inference (etiqueta del repogestionada en metadatos), endpoints compatible; no se han publicado recetas específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de post-entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wcs2024/smt-sp-post` (este) | 1.812.039.680 | 2.048 en entrenamiento | UltraChat-200k + WildGuardMix + WildJailbreak | Apache 2.0 | Hugging Face |
| `bshang17/smt-m5-sp-nosafe-post` (subcarpeta final-hf) | ~1.7B (mismo modelo base) | no disponible | UltraChat-200k sin datos de seguridad | no disponible | Hugging Face |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | ~1.7B | no disponible en la informacion proporcionada | propio del autor original | Apache 2.0 | Hugging Face |
| `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` | ~1.7B | no disponible | solo pre-entrenamiento | no disponible | Hugging Face |

El modelo base y la variante sin datos de seguridad son los comparadores más directos, ya que comparten receta y punto de partida. `SmolLM2-1.7B-Instruct` es la referencia oficial de instrucción de la misma arquitectura, pero no es una comparación controlada porque su pipeline de entrenamiento difiere.

## Limitaciones y advertencias

- Es un modelo de investigación y el autor declara explícitamente que no está destinado a despliegue.
- Modelo pequeño: comete errores factuales y aritméticos.
- Sus rechazos pueden eliminarse mediante fine-tuning, por lo que no constituye una salvaguarda robusta.
- Solo soporta inglés; no se ha entrenado ni validado en español u otros idiomas.
- Riesgo de alucinación inherente a un modelo de 1.8B, con probabilidad alta en tareas de conocimiento abierto.
- La ventana de contexto utilizada en entrenamiento es de 2.048 tokens, lo que limita usos con conversaciones o documentos extensos.
- No hay datos publicados de sesgos, evaluación de seguridad independiente ni benchmarks, por lo que no se puede cuantificar su calidad.
- Aunque la licencia Apache 2.0 permite uso comercial, la naturaleza de investigación y las carencias documentadas desaconsejan emplearlo en producción.
- Este checkpoint (con datos de seguridad) no debe confundirse con el modelo instruct oficial `locuslab/mix_ift_v4-smollm2-1.7b-all_raw_folders_baseline-600B`.

## Enlaces

- Hugging Face: https://huggingface.co/wcs2024/smt-sp-post
- Modelo base: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
- Variante sin datos de seguridad: https://huggingface.co/bshang17/smt-m5-sp-nosafe-post
- Modelo instruct oficial de referencia: https://huggingface.co/locuslab/mix_ift_v4-smollm2-1.7b-all_raw_folders_baseline-600B
- Tokenizer y plantilla de chat: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Código, recetas y scripts de evaluación: https://github.com/wangc168/smt-midtrain-package
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
