# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como artefacto de investigación sobre preferencia nativa en lenguas de bajos recursos. El modelo se entrena sobre el conjunto `sanggusti/gsm8k-su-rft` (390 filas), que contiene problemas matemáticos de GSM8K traducidos al sundanés (`su`), con el objetivo de evaluar si el ajuste fino con datos de preferencia mejora el razonamiento aritmético en ese idioma.

Se trata de un adaptador LoRA fusionado en el modelo base de 3.000 millones de parámetros, con una ventana de contexto heredada de Llama 3.2 (hasta 128.000 tokens según la arquitectura del base, aunque la evaluación se realiza con un máximo de 2048 tokens de generación). Su relevancia es metodológica: forma parte de una matriz experimental (`s01c_language_medium`, semilla 55) que compara configuraciones de entrenamiento en un idioma con escasa cobertura en los corpus habituales, y publica métricas con intervalos de confianza de Wilson para facilitar la reproducibilidad.

No es un modelo listo para producción generalista, sino una pieza de un estudio controlado con licencia MIT y pocas descargas (151 en el momento de la ficha), orientado a investigadores que trabajan en multilingüismo de bajos recursos o en técnicas de RFT-SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste LoRA fusionado sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3B (heredados del modelo base; recuento no verificado por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Llama 3.2 3B Instruct admite hasta 128K tokens, pero la evaluación usa max_tokens 2048 |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Sundanés (`su`), según el campo `language` de la model card; el base soporta multilingüe, pero el ajuste se centra en `su` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención por grupos (GQA) y RoPE. Sobre él se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `batch_size: 4`, `learning_rate: 0.0002`, scheduler coseno con `warmup_ratio: 0.03`, 3 épocas, `weight_decay: 0.0` y `max_grad_norm: 1.0`, con `train_on_inputs: True`.

Los datos provienen de `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0.390. El nombre del método, RFT-SFT (Rejection Fine-Tuning + SFT), sugiere una fase previa de filtrado por recompensa o preferencia antes del ajuste supervisado, aunque la model card no detalla el pipeline de generación de preferencias. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0.0 y hasta 2048 tokens de generación.

## Capacidades

- Generación de texto conversacional en sundanés y, por herencia del base, en otros idiomas.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K (el dominio de entrenamiento).
- Ajuste a formatos de instrucción y respuesta conversacional (hereda el chat template de Llama 3.2 Instruct).
- Soporte de tool calling y function calling: no documentado en la model card; el base Llama 3.2 3B Instruct lo soporta, pero no hay evidencia de que se preserve tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: el campo `language` declara únicamente `su`; el resto de idiomas no está evaluado.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en multilingüismo de bajos recursos: el checkpoint sirve como punto de comparación en estudios sobre cómo el ajuste con datos de preferencia afecta el rendimiento en idiomas con poca representación, usando la métrica de exactitud con intervalos de Wilson publicada.
- Evaluación reproducible de técnicas RFT-SFT: al fijar semilla (55), revisión de dataset y configuración de LoRA, permite replicar experimentos y comparar contra otras configuraciones de la serie `s01c_language_medium`.
- Educación matemática en sundanés: puede generar explicaciones paso a paso de problemas aritméticos escolares en `su`, útil para prototipos de tutores locales.
- Generación de datos sintéticos en sundanés: el modelo puede producir problemas matemáticos y soluciones en `su` para ampliar corpus de entrenamiento de otros modelos.
- Benchmarking de cuantizaciones: al ser un modelo de 3B con pesos safetensors, es adecuado para medir el impacto de cuantizar a 4/8 bits sobre tareas matemáticas en idiomas de bajos recursos.
- Estudio de olvido catastrófico: permite analizar cuánto se degrada el rendimiento del base en inglés u otros idiomas tras el ajuste en `su`, comparando con el modelo original.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0.3313 [0.306, 0.357] (Wilson 95%) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

La model card indica explícitamente que no hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora atribuible al ajuste. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,5 GB en fp16/bf16 (3B parámetros × 2 bytes, más overhead de activaciones y KV cache); aproximadamente 2-3 GB en cuantización de 4 bits.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), y en 6 GB en cuantización agresiva.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, llama.cpp y Ollama tras conversión a GGUF, Text Generation Inference (TGI) por la compatibilidad con `text-generation-inference` declarada en los tags.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5` | 3B | Heredado de Llama 3.2 (hasta 128K, no verificado) | 0.3313 en GSM8K-su (n=1319) | MIT | Hugging Face, 151 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128K | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | Heredado de Llama 3.2 | No disponible en la información proporcionada | MIT | Hugging Face |
| Modelos multilingües de 3B (p. ej., Qwen2.5-3B-Instruct) | 3B | 32K | No disponible | Apache 2.0 / otras | Hugging Face |

La comparativa directa con alternativas de la misma tarea (ajuste fino en sundanés) no está disponible en la información proporcionada; la única referencia cuantitativa es la métrica publicada por el propio autor.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact; see the study reports for scope", sin garantías de calidad para uso general.
- Sesgos conocidos: no documentados; al entrenarse sobre GSM8K traducido al sundanés, puede heredar sesgos de la traducción y del corpus original.
- Riesgo de alucinación: no evaluado; el ajuste sobre un dominio estrecho (matemáticas escolares) puede degradar la fidelidad en otras tareas.
- Limitaciones de contexto e idioma: el campo `language` declara únicamente `su`; no hay evaluación en inglés ni en otros idiomas tras el ajuste, por lo que el rendimiento multilingüe del base no está garantizado.
- Restricciones de licencia: MIT para el adaptador, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` se rige por la Llama 3.2 Community License, con restricciones de uso comercial y de atribución que deben respetarse al redistribuir el modelo fusionado.
- Caveats para producción: pocas descargas (151) y ausencia de evaluación del base dificultan validar la mejora real; la evaluación se limita a un único benchmark (GSM8K-su) con 1319 ejemplos.
- Recuento de parámetros no verificado por el autor; el tamaño del repositorio (6,5 GB) sugiere pesos en fp16 sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: `sanggusti/gsm8k-su` (revisión `f1708e79`)
- Repositorio del estudio: no disponible en la información proporcionada (la model card referencia `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/...` y `docs/experiments.md`, pero sin URL pública).
