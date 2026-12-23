# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r7` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de preference tuning nativo (configuración `s01c_language_medium`, semilla 77) orientado a mejorar el rendimiento en tareas de razonamiento matemático en lengua sundanés (`su`), un idioma de bajos recursos.

El método empleado es DiscOpop, una variante de optimización por preferencias directas (DPO) que combina la pérdida DPO con una pérdida de ajuste supervisado (SFT) sobre la respuesta elegida, con pesos iguales (1.0 y 1.0) y un parámetro `discopop_tau` de 0.05. El ajuste se realiza mediante LoRA (r=16, alpha=32) sobre todos los módulos lineales del transformer, con una longitud máxima de secuencia de 3072 tokens.

El modelo es relevante como artefacto de investigación para estudiar cómo el preference tuning afecta a idiomas de bajos recursos sin degradar el rendimiento en inglés: según la evaluación del autor, el checkpoint mejora ligeramente tanto en sundanés (+0.23 puntos) como en inglés (+0.30 puntos) respecto al modelo base. No obstante, la precisión absoluta en sundanés (24,64 %) sigue siendo muy baja, lo que refleja la dificultad de la tarea en este idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el modelo base `Qwen/Qwen3.5-2B`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; tamaño del repo: 3,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo del ajuste; el modelo base soporta multilingüismo, aunque no se detallan los idiomas |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Los módulos entrenables son todos los lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección de entrada `in_proj_a`, `in_proj_b`, `in_proj_qkv` y `in_proj_z`, lo que sugiere una arquitectura con componentes de atención lineal o híbrida en el modelo base. La configuración LoRA usa rango 16, alpha 32 y dropout 0.05.

El entrenamiento emplea el método DiscOpop (DPO + pérdida SFT sobre la respuesta elegida) con `beta` 0.1 y `discopop_tau` 0.05, pesos de pérdida [1.0, 1.0]. Se entrenó durante 3 épocas con batch size efectivo de 4 (per_device_batch_size 1, gradient_accumulation_steps 4), learning rate 5e-6, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, weight decay 0.0 y max_grad_norm 1.0. La longitud máxima de secuencia fue 3072 tokens con truncation_mode `keep_end` y `train_on_inputs` activado.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura de 0.345. Se trata de pares de preferencia generados a partir de GSM8K traducido al sundanés.

## Capacidades

- Generación de texto conversacional en sundanés e inglés (según la evaluación del autor).
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos).
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en un idioma de bajos recursos.
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B (no se detallan los idiomas concretos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en preference tuning para idiomas de bajos recursos: el checkpoint sirve como punto de comparación en estudios sobre DPO y variantes como DiscOpop aplicadas a sundanés, con métricas reproducibles (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048).
- Evaluación de regresión multilingüe: permite medir si el ajuste en un idioma de bajos recursos degrada el rendimiento en inglés; el autor reporta una mejora de +0.30 puntos en inglés sobre el base, lo que lo hace útil para estudiar transferencia positiva.
- Experimentos de ablación de hiperparámetros: al pertenecer a una serie configurada (`s01c_language_medium`, semilla 77), se puede comparar con otros checkpoints de la misma serie para aislar el efecto de la configuración de entrenamiento.
- Generación de respuestas matemáticas en sundanés para conjuntos de evaluación: el modelo puede usarse para producir predicciones numéricas sobre el split `sanggusti/gsm8k-su@f1708e79` y medir precisión con el scorer del autor.
- Base para ajuste adicional (fine-tuning posterior): al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para experimentos posteriores en otros dominios o idiomas.
- Estudio de alineación con pérdida combinada DPO+SFT: el checkpoint documenta una receta concreta (beta 0.1, tau 0.05, pesos [1.0, 1.0]) que puede replicarse o modificarse en nuevos experimentos.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7938 [0.771, 0.815] | 1319 | 0.7908 | +0.30 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint DiscOpop nativo | 0.2464 [0.224, 0.270] | 1319 | 0.2441 | +0.23 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el modelo base es de 2B parámetros según su nombre, pero no se confirma en la información.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia es el propio modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +0.23 puntos en sundanés y +0.30 puntos en inglés según la evaluación del autor.

| Modelo | Parámetros | Contexto | Precisión su (GSM8K) | Precisión en (GSM8K) | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop) | No disponible | No disponible | 0.2464 | 0.7938 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0.2441 | 0.7908 | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo declara como tal y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción sin validación adicional.
- Precisión absoluta baja en sundanés: 24,64 % en GSM8K-su, lo que limita su utilidad práctica directa en tareas matemáticas en ese idioma.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasa de alucinación; al ser un modelo de 2B ajustado con datos limitados (345 filas), el riesgo es relevante.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base no se detalla; el ajuste se realizó con max_length 3072 y truncation_mode `keep_end`, lo que puede afectar a ejemplos más largos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat para producción: el checkpoint es un adaptador LoRA (los tags indican `lora` y `base_model:adapter:Qwen/Qwen3.5-2B`); es necesario cargarlo junto con el modelo base y verificar la compatibilidad de la versión de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
