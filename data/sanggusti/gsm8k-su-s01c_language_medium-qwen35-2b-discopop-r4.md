# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4` es un checkpoint ajustado por preferencias (fine-tuning con LoRA) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario de Hugging Face sanggusti como artefacto de investigación. Pertenece a un estudio sobre ajuste por preferencias nativo en idiomas de bajos recursos, en concreto el idioma sundanés (`su`), y se ha entrenado con el método DiscOpop, que combina DPO con una pérdida de SFT sobre la respuesta elegida.

El modelo aborda un problema concreto: mejorar el rendimiento en razonamiento matemático (evaluado sobre GSM8K) en sundanés sin degradar el rendimiento en inglés. El entrenamiento se realizó con un conjunto de 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs` y LoRA configurado con rango 16 sobre todos los módulos lineales. Su relevancia radica en que documenta de forma reproducible una receta de ajuste por preferencias para un idioma con pocos recursos, incluyendo métricas de regresión en inglés.

El checkpoint tiene un tamaño de repositorio de 3,9 GB y está etiquetado como artefacto de investigación, sin garantías de uso en producción. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | No disponible (no es un MoE según la información disponible) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma de entrenamiento; inglés evaluado para regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 con arquitectura de texto (`qwen3_5_text`). El ajuste se realizó mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos entrenables de tipo all-linear (incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`).

El método de entrenamiento es DiscOpop, una variante que combina DPO (con beta 0,1 y tau 0,05) y una pérdida de SFT sobre la respuesta elegida, con pesos [1,0, 1,0]. Se entrenó durante 3 épocas con learning rate 5e-6, scheduler coseno, warmup ratio 0,03, batch efectivo de 16 (batch_size 4 con acumulación de gradientes 4), max_length 3072, truncation_mode `keep_end` y semilla 44. El dataset de entrenamiento es `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`), con 345 filas y cobertura 0,345. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset.

## Capacidades

- Generación de texto en sundanés e inglés, orientada a tareas de razonamiento matemático (GSM8K).
- Razonamiento matemático de varios pasos, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias para alinear respuestas en un idioma de bajos recursos.
- Capacidad conversacional (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar métodos DPO/SFT en sundanés con métricas de regresión en inglés.
- Evaluación de razonamiento matemático en sundanés: permite medir la precisión de modelos de 2B parámetros sobre GSM8K traducido al sundanés usando el scorer `numeric_match_locale`.
- Estudio de regresión multilingüe: útil para analizar cuánto se degrada el rendimiento en inglés (delta de -0,30 puntos en la evaluación reportada) al ajustar en otro idioma.
- Base para experimentos de destilación o ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o compararse con otros checkpoints de la misma serie (`s01c_language_medium`).
- Prototipado de asistentes educativos en sundanés: aunque el rendimiento es bajo (26,6 % de precisión), puede usarse como punto de partida para iterar con más datos.
- Reproducción de experimentos: la model card documenta hiperparámetros, revisiones de dataset y configuración de la serie, lo que facilita replicar el entrenamiento.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7877 [0,765, 0,809] | 1319 | 0,7908 | -0,30 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint DiscOpop nativo | 0,2661 [0,243, 0,291] | 1319 | 0,2441 | +2,20 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y está etiquetado como `endpoints_compatible`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4 | No disponible | No disponible | 0,2661 (DiscOpop) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2441 (referencia base) | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos comparables en la misma categoría (ajuste por preferencias en sundanés sobre modelos de 2B parámetros).

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", sin garantías de uso en producción.
- Rendimiento bajo en sundanés: precisión de 0,2661 en GSM8K su, aunque con una mejora de +2,20 puntos sobre la base.
- Ligera regresión en inglés: -0,30 puntos respecto al modelo base en GSM8K en.
- Tamaño del dataset de entrenamiento reducido: 345 filas con cobertura 0,345.
- Riesgo de alucinación inherente a modelos de 2B parámetros en tareas matemáticas, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse.
- No se documentan limitaciones específicas de contexto o idioma más allá de las métricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
