# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`, semilla 44) centrado en el idioma javanés (`jv`), un idioma de bajos recursos dentro de la familia de lenguas indonesias. El método empleado es DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida, aplicado mediante LoRA sobre todas las capas lineales.

El checkpoint se entrena con el conjunto `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0.325) y se evalúa con el scorer `numeric_match_locale` sobre GSM8K en inglés y en javanés. Los resultados publicados muestran que el ajuste no mejora la precisión en javanés (0.2335 frente a 0.2350 del base, delta de -0.15 puntos) y mantiene prácticamente intacta la precisión en inglés (0.7923 frente a 0.7908, delta de +0.15 puntos). Se trata, por tanto, de un artefacto de investigación orientado a estudiar el efecto del ajuste por preferencias en lenguas de bajos recursos, no de un modelo listo para producción.

Su relevancia actual es metodológica: documenta de forma reproducible hiperparámetros, revisiones de datos y evaluación con intervalos de Wilson, lo que permite analizar si el ajuste por preferencias sobre datos sintéticos o de razonamiento matemático en un idioma de bajos recursos transfiere capacidad o solo degrada el rendimiento nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`), ajustado con LoRA |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posterior no documentada) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B soporta multitud de idiomas, pero no se detallan |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`, compatible con endpoints) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0.05 y módulos lineales seleccionados (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`, lo que sugiere componentes de atención lineal o híbrida en el base). El entrenamiento usa el método DiscOpop: una combinación de pérdida DPO (beta 0.1, tau 0.05) y pérdida SFT sobre la respuesta elegida, con pesos iguales (1.0 y 1.0).

Los datos provienen de `sanggusti/gsm8k-jv-rft-pairs`, revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y cobertura 0.325. Se entrenó durante 3 épocas con learning rate 5e-6, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, batch efectivo de 16 (batch 4 con acumulación 4, per-device 1), `max_grad_norm` 1.0, `max_length` 3072, truncación `keep_end` y `train_on_inputs` activado. La innovación destacable es el propio protocolo experimental: evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens e intervalos de confianza de Wilson al 95 %, con referencia al base fijado en el mismo split.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas tipo GSM8K, evaluado con coincidencia numérica.
- Ajuste por preferencias para alinear respuestas en javanés, con pérdida DPO y SFT combinadas.
- Capacidad multilingüe heredada del base Qwen3.5-2B, con evaluación específica en inglés y javanés.
- Conversación multi-turno básica (etiqueta `conversational` en la model card).
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con la librería `transformers`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 44, hiperparámetros fijados) para medir si DiscOpop transfiere capacidad matemática del inglés al javanés.
- Reproducción de experimentos de alineación: permite replicar el pipeline LoRA + DPO/SFT con los mismos datos y evaluar deltas frente al base con intervalos de Wilson.
- Evaluación de regresión multilingüe: útil para comprobar que un ajuste en un idioma minoritario no degrada el rendimiento en inglés (en este caso, delta de +0.15 puntos).
- Estudio de métodos de preferencia alternativos: base para comparar DiscOpop frente a DPO puro, ORPO o SFT solo, manteniendo constantes datos y semilla.
- Docencia y formación en ajuste fino eficiente: ejemplo completo de configuración LoRA (rango, módulos objetivo, scheduler) aplicada a un modelo de 2B.
- Prototipado de asistentes conversacionales en javanés: con cautela, dado que la precisión matemática en javanés es baja (0.2335), es más adecuado para exploración que para producción.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta (pp) | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7923 [0.770, 0.813] | 1319 | 0.7908 | +0.15 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DiscOpop nativo | 0.2335 [0.211, 0.257] | 1319 | 0.2350 | -0.15 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el modelo base es de 2B parámetros y el repositorio ocupa 3.9 GB en safetensors, por lo que en fp16 se situaría en torno a 4-5 GB de pesos más overhead de contexto, pero el recuento de parámetros del checkpoint no está verificado.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base, cabría en GPUs consumer de gama media-alta con suficiente VRAM.
- Cabe en GPU consumer: previsiblemente sí (base de 2B), pero sin datos confirmados de VRAM exacta.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4 | Base 2B (checkpoint no verificado) | No disponible | en 0.7923 / jv 0.2335 | MIT | Hugging Face, 77 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | en 0.7908 / jv 0.2350 | Según el base (no disponible en esta ficha) | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | Base 2B | No disponible | No disponible | MIT (previsible) | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- El ajuste no mejora el rendimiento en javanés: la precisión cae 0.15 puntos frente al base (0.2335 frente a 0.2350), dentro de los intervalos de confianza solapados.
- Riesgo de alucinación no cuantificado; la evaluación se limita a coincidencia numérica en GSM8K.
- Cobertura de datos baja: 325 filas con cobertura 0.325, lo que limita la generalización.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias que deben verificarse.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumirlas en producción.
- El recuento de parámetros del checkpoint no está verificado; no inferir VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Datos de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Datos de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
