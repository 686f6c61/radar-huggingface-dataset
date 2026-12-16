# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de un estudio de investigación sobre ajuste fino con preferencias nativas en un idioma de bajos recursos: el minangkabau (`min`), una lengua austronesia hablada en Sumatra Occidental (Indonesia).

El entrenamiento se realizó con LoRA (r=16, alpha=32, sobre todos los módulos lineales) y datos derivados de GSM8K traducidos al minangkabau (`sanggusti/gsm8k-min-rft-pairs`, 329 filas). El objetivo declarado es medir cómo el ajuste fino por preferencias afecta al rendimiento en el idioma minoritario frente al inglés, y el checkpoint reporta una mejora de +5,16 puntos en minangkabau con una pérdida de -1,97 puntos en inglés respecto al modelo base.

Es relevante ahora porque documenta de forma bastante transparente el compromiso (trade-off) entre rendimiento multilingüe y regresión en inglés en modelos pequeños (2B), un problema central para quien despliega modelos en lenguas de bajos recursos. No obstante, se trata de un artefacto de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`), base `Qwen/Qwen3.5-2B` con LoRA |
| Parametros totales | ~2B (modelo base Qwen3.5-2B; recuento de parámetros no verificado en el repo) |
| Parametros activos | no disponible (no es MoE, según la información disponible) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización GGUF no publicada) |
| Idiomas soportados | `min` (minangkabau) declarado; evaluación también en inglés (`en`) |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de 2B parámetros de la familia Qwen3.5. Sobre él se aplicó un ajuste fino por preferencias con KTO (`loss_type: kto`, `beta: 0.1`), usando LoRA con rango 16, alpha 32 y dropout 0.05 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, y proyecciones específicas del bloque de atención lineal: `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`).

Hiperparámetros clave: batch size 4, acumulación de gradiente 2, learning rate 5e-06, scheduler cosine con 0.03 de warmup, 3 épocas, `max_length` 3072, `max_grad_norm` 1.0, weight decay 0.0. El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188...`), con 329 filas y cobertura 0.329. El entrenamiento se hizo con `train_on_inputs: True`.

## Capacidades

- Generación de texto y razonamiento aritmético básico (el dataset de entrenamiento y evaluación es GSM8K, problemas de matemáticas de nivel escolar).
- Razonamiento en minangkabau (`min`) como idioma objetivo del ajuste.
- Capacidad multilingüe residual heredada del modelo base (evaluada en inglés).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.
- Visión, audio u otras modalidades: no disponible (pipeline `text-generation`).

## Casos de uso

- Investigación sobre ajuste fino por preferencias en lenguas de bajos recursos: usar el checkpoint como referencia reproducible para comparar KTO frente a otras técnicas (DPO, RLHF) en minangkabau, con métricas de regresión en inglés ya publicadas.
- Evaluación de regresión multilingüe: medir el coste en inglés (-1,97 puntos en GSM8K-en) de ganar +5,16 puntos en minangkabau, útil para diseñar estrategias de mezcla de datos.
- Generación de problemas matemáticos escolares en minangkabau: el modelo puede servir para prototipar ejercicios y soluciones en ese idioma, dado que se entrenó sobre pares GSM8K-min.
- Base para experimentos de destilación o currículum: el checkpoint puede actuar como punto de partida de estudios posteriores con LoRA sobre otras lenguas austronesias.
- Análisis de sesgos y calidad en lenguas minoritarias: útil para auditar cómo un modelo de 2B se comporta en un idioma con pocos datos, antes de considerar despliegues reales.
- Referencia en benchmarks internos: usar las métricas publicadas (Wilson 95%, `numeric_match_locale`) como línea base para comparar checkpoints de la misma serie.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens; intervalos de Wilson al 95%. La referencia base es el modelo base evaluado en el mismo split.

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0.7710 [0.748, 0.793] | 1319 | 0.7908 | -1.97 |
| min | KTO nativo (minangkabau) | 0.3290 [0.304, 0.355] | 1319 | 0.2775 | +5.16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 3,9 GB, lo que sugiere pesos en precisión completa/bf16 del modelo de 2B más artefactos de entrenamiento.
- GPU recomendadas: no disponible; por el tamaño del modelo base (2B), cabría en GPUs de consumo con cuantización, pero no hay datos publicados.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA KTO) | ~2B | no disponible | GSM8K-min 0.329; GSM8K-en 0.771 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | GSM8K-min 0.2775; GSM8K-en 0.7908 | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie s01c | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope".
- Regresión en inglés: -1,97 puntos en GSM8K-en respecto al base, lo que muestra un compromiso claro al ajustar hacia minangkabau.
- Rendimiento absoluto bajo en minangkabau: 0.329 de accuracy, insuficiente para uso en producción sin validación adicional.
- Sesgos conocidos: no documentados; al entrenarse sobre una traducción de GSM8K, el dominio queda limitado a problemas matemáticos escolares.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Restricciones de licencia: MIT según la model card, pero la licencia del modelo base Qwen3.5-2B no está confirmada en esta ficha; conviene verificarla antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Idiomas: solo `min` está declarado explícitamente; el resto de capacidades multilingües dependen del modelo base y no están documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
