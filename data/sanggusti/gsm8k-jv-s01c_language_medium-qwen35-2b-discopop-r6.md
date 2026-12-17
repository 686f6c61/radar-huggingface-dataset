# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r6` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación sobre ajuste fino por preferencias nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el javanés (`jv`), usando el método DiscOpop (una combinación de DPO con pérdida SFT sobre la respuesta elegida).

El modelo se entrenó con 325 filas del conjunto de datos `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), derivado de GSM8K traducido al javanés, con semilla 66. La relevancia es doble: por un lado, explora técnicas de alineación de preferencias en un idioma con pocos recursos; por otro, publica métricas de regresión en inglés y de rendimiento en javanés con intervalos de confianza Wilson, lo que permite evaluar de forma rigurosa si el ajuste fino degrada capacidades previas.

El checkpoint se distribuye con licencia MIT y está etiquetado explícitamente como artefacto de investigación. Su tamaño de repositorio es de 3,9 GB y su pipeline es `text-generation` con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el tag `qwen3_5_text` del modelo base) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el modelo base es `Qwen/Qwen3.5-2B`) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`); se evalúa también regresión en inglés |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del modelo base `Qwen/Qwen3.5-2B`, cuyo tag `qwen3_5_text` indica que pertenece a la familia Qwen3.5 de tipo texto. El ajuste se realizó con el método DiscOpop, que combina una pérdida DPO (con `beta=0.1` y `discopop_tau=0.05`) y una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0.

Los hiperparámetros del entrenamiento incluyen LoRA con rango 16, `lora_alpha=32` y `lora_dropout=0.05`, aplicado a todos los módulos lineales (`in_proj_qkv`, `gate_proj`, `in_proj_a`, `in_proj_b`, `q_proj`, `down_proj`, `in_proj_z`, `v_proj`, `out_proj`, `o_proj`, `k_proj`, `up_proj`). Se entrenó durante 3 épocas con `learning_rate=5e-6`, programador coseno, `warmup_ratio=0.03`, `max_length=3072`, truncamiento `keep_end` y `train_on_inputs=True`. El tamaño de lote efectivo fue 16 (`batch_size=4`, `per_device_batch_size=1`, `gradient_accumulation_steps=4`).

El conjunto de datos de entrenamiento contiene 325 filas, lo que supone una cobertura de 0,325 sobre el dataset completo de pares de preferencias. El modelo base no se modificó en su arquitectura; únicamente se adaptaron los pesos mediante los adaptadores LoRA.

## Capacidades

- Generación de texto en javanés, orientada a tareas de razonamiento aritmético del estilo GSM8K.
- Razonamiento matemático de varios pasos en javanés (evaluado con el scorer `numeric_match_locale`).
- Capacidad multilingüe limitada: el modelo conserva parcialmente su rendimiento en inglés (0,7945 de precisión en el split de evaluación de GSM8K en inglés).
- Ajuste por preferencias: el checkpoint incorpora la señal de preferencia del método DiscOpop, lo que puede influir en el estilo de las respuestas elegidas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en alineación de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, hiperparámetros documentados) para estudiar el efecto de DiscOpop frente a DPO puro o SFT en javanés.
- Evaluación de regresión multilingüe: al publicar métricas en inglés y en javanés con intervalos Wilson, el modelo permite medir si el ajuste fino en un idioma de bajos recursos degrada capacidades previas en inglés.
- Experimentos de ajuste fino LoRA sobre Qwen3.5-2B: los adaptadores entrenados (`lora_r=16`, `all-linear`) pueden reutilizarse como referencia para comparar configuraciones de LoRA en tareas de razonamiento matemático.
- Generación de respuestas matemáticas en javanés para conjuntos de evaluación: el modelo puede usarse para producir respuestas candidatas en el split `gsm8k-jv@2b92d78b` y analizar errores con el scorer `numeric_match_locale`.
- Estudio de truncamiento y longitud de contexto: con `max_length=3072` y `truncation_mode=keep_end`, el checkpoint es útil para analizar cómo afecta el truncamiento por el final a problemas matemáticos largos en javanés.
- Reproducción de experimentos: la configuración de la serie (`configs/series/s01c_language_medium.yaml`), las revisiones de datos fijadas y el registro de experimentos (`docs/experiments.md`, sección 3) permiten reproducir el entrenamiento y las evaluaciones.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7945 [0,772; 0,815] | 1319 | 0,7908 | +0,38 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DiscOpop nativo | 0,2381 [0,216; 0,262] | 1319 | 0,2350 | +0,30 | `sanggusti/gsm8k-jv@2b92d78b` |

Los intervalos son Wilson al 95 %. La decodificación se realizó con temperatura 0,0 y un máximo de 2048 tokens. El scorer utilizado es `numeric_match_locale`. El delta se expresa en puntos de precisión respecto al modelo base evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. Al tratarse de un ajuste fino de un modelo base de 2B, es plausible que quepa en GPU de consumo, pero no hay datos verificados en la información proporcionada.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: `transformers` (librería declarada en la model card). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r6` | No disponible (base 2B) | No disponible | MIT | Hugging Face | Checkpoint LoRA DiscOpop sobre Qwen3.5-2B, javanés |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según nombre) | No disponible | No disponible | Hugging Face | Modelo base sin ajuste de preferencias |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No se detallan en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (ajustes de preferencias en javanés sobre modelos de 2B) más allá del modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Precisión baja en javanés: 0,2381 en el split `gsm8k-jv`, muy por debajo del 0,7945 en inglés, lo que refleja la dificultad del razonamiento matemático en un idioma de bajos recursos.
- Mejora marginal: los deltas respecto al base son de +0,38 puntos en inglés y +0,30 en javanés, dentro o cerca de los intervalos de confianza, por lo que el efecto del ajuste puede no ser estadísticamente significativo.
- Datos de entrenamiento reducidos: solo 325 filas (cobertura 0,325), lo que limita la generalización.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 2B ajustado con pocos datos, el riesgo en tareas fuera de dominio es relevante.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse.
- Limitaciones de contexto e idioma: solo se declara javanés como idioma; el contexto máximo de entrenamiento fue 3072 tokens y no se documenta la ventana de contexto efectiva.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
