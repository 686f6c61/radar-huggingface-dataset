# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r8` es un adaptador LoRA de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. El checkpoint forma parte de un estudio de ajuste fino con preferencias nativas centrado en jv (javanés), una lengua de bajos recursos, y aplica el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida. El objetivo es evaluar si el ajuste por preferencias mejora el rendimiento en razonamiento matemático (GSM8K) en javanés sin degradar el rendimiento en inglés.

El entrenamiento se realizó con 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (cobertura del 0,325), con LoRA de rango 16 sobre todos los módulos lineales, 3 épocas, tasa de aprendizaje de 5e-6 y longitud máxima de 3072 tokens. Los resultados publicados muestran que el checkpoint no mejora la precisión en javanés respecto al modelo base (0,2343 frente a 0,2350, delta de -0,08 puntos) y degrada ligeramente el inglés (0,7801 frente a 0,7908, delta de -1,06 puntos). Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

Su relevancia radica en documentar de forma reproducible una línea de experimentos sobre ajuste por preferencias en lenguas de bajos recursos, con hiperparámetros, revisiones de datos y exportaciones de evaluación fijadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, de arquitectura transformer de tipo `qwen3_5_text`. El ajuste emplea LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`). El método DiscOpop combina una pérdida DPO (beta 0,1, tau 0,05) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0.

El entrenamiento usó 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con batch size 4, acumulación de gradiente 4, 3 épocas, learning rate 5e-6 con scheduler coseno, warmup ratio 0,03, weight decay 0,0, max_grad_norm 1,0, `train_on_inputs` activado y truncamiento `keep_end`. La semilla fue 88.

## Capacidades

- Generación de texto en javanés e inglés (el modelo base es multilingüe, aunque el ajuste se centró en javanés).
- Razonamiento matemático de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a respuestas conversacionales de mayor calidad.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-2B (no detalladas en la información disponible).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Investigación reproducible en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación en estudios sobre DPO, SFT y métodos híbridos como DiscOpop, gracias a que la model card documenta hiperparámetros, revisiones de datos y exportaciones de evaluación.
- Evaluación de regresión multilingüe: permite medir el impacto de un ajuste en javanés sobre el rendimiento en inglés (el estudio reporta una caída de 1,06 puntos en GSM8K en inglés), útil para diseñar protocolos de ajuste que preserven capacidades previas.
- Línea base para experimentos de razonamiento matemático en javanés: con una precisión de 0,2343 en GSM8K-jv, sirve como referencia frente a la que comparar futuros checkpoints de la misma serie.
- Estudio de escalado de datos de preferencias: al usar solo 325 filas (cobertura 0,325), el checkpoint ayuda a analizar el efecto del tamaño del dataset de preferencias en el rendimiento final.
- Reproducción de pipelines de ajuste LoRA: los hiperparámetros y módulos objetivo documentados permiten replicar el entrenamiento en entornos con GPU de consumo.
- Análisis de métodos híbridos DPO + SFT: el checkpoint es un ejemplo concreto de combinación de pérdidas con pesos iguales, útil para comparar frente a DPO puro o SFT puro en la misma serie.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7801 [0,757; 0,802] | 1319 | 0,7908 | -1,06 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DiscOpop nativo | 0,2343 [0,212; 0,258] | 1319 | 0,2350 | -0,08 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en formato transformers (safetensors) y es compatible con endpoints; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El único punto de comparación documentado es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint obtiene -1,06 puntos en GSM8K-en y -0,08 puntos en GSM8K-jv.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- No mejora el rendimiento en javanés: la precisión en GSM8K-jv es prácticamente idéntica a la del modelo base (delta de -0,08 puntos, dentro del intervalo de confianza).
- Regresión en inglés: se observa una caída de 1,06 puntos en GSM8K-en respecto al modelo base.
- Cobertura de datos limitada: solo 325 filas de entrenamiento (cobertura 0,325), lo que limita la generalización.
- Idiomas: el ajuste se centró en javanés; no hay evaluación de otros idiomas distintos de inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse.
- No apto para producción sin validación adicional: los resultados de evaluación no muestran mejoras y el alcance del estudio es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
