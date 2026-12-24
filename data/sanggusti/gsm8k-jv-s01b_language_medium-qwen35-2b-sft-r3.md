# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino (LoRA sobre SFT) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de *preference tuning* nativo en el que se evalúa la adaptación de un modelo multilingüe a una lengua de bajos recursos, en concreto el javanés (`jv`), usando datos del benchmark GSM8K traducidos y re-etiquetados en el dataset `sanggusti/gsm8k-jv-rft`.

El objetivo del checkpoint es medir la ganancia de precisión en aritmética de problemas verbales en javanés frente al modelo base, así como el coste en *forgetting* sobre inglés. Los resultados publicados muestran una mejora de +5,38 puntos porcentuales en la condición nativa `jv` (0,2889 frente a 0,2350 del base) y una degradación de -2,50 puntos en inglés (0,7657 frente a 0,7908). El modelo es un artefacto de investigación, no un modelo listo para producción.

La relevancia ahora mismo radica en que documenta de forma reproducible (con revisiones de dataset fijadas por hash, intervalos de confianza Wilson y re-instanciaciones de evaluación) el compromiso entre adaptación a lenguas de bajos recursos y olvido catastrófico en modelos pequeños. El repo ocupa 3,9 GB y se distribuye en safetensors bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; el campo `architectures` no aparece en la información disponible) |
| Parámetros totales | No disponible (el modelo base es `Qwen/Qwen3.5-2B`, con ~2B parámetros por nombre; el recuento del repo no está verificado) |
| Parámetros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se publican en safetensors, sin variantes GGUF/AWQ ni similares) |
| Idiomas soportados | Javanés (`jv`) como lengua de entrenamiento; el modelo base es multilingüe, pero la ficha solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

Metadatos adicionales: pipeline `text-generation`, `library_name: transformers`, dataset de entrenamiento `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), configuración de serie `s01b_language_medium`, semilla 33, modelo base `Qwen/Qwen3.5-2B` y adaptador LoRA sobre ese base.

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante RFT-SFT (Rejection-sampling Fine-Tuning / Rejection Fine-Tuning con Supervised Fine-Tuning) en la modalidad LoRA, partiendo de `Qwen/Qwen3.5-2B`. La configuración de LoRA usa rango `r=16`, `lora_alpha=32`, `lora_dropout=0,05` y módulos lineales completos (`all-linear`), con una lista explícita de `target_modules` que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones específicas del bloque de atención del base (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). Esta lista de módulos sugiere un bloque de atención con proyecciones `in_proj_*`, aunque la ficha no detalla la arquitectura interna del base.

El entrenamiento se realizó sobre 395 filas del dataset `sanggusti/gsm8k-jv-rft` (cobertura 0,395), con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0,03` y `scheduler_num_cycles=0,5`, 3 épocas, `max_grad_norm=1,0`, `weight_decay=0,0` y `train_on_inputs=True`. No se documenta el número total de tokens ni la composición del corpus de RFT más allá de las 395 filas registradas. Tampoco se indica el uso de RLHF o DPO en el procedimiento; el etiquetado del autor es `preference-tuning` y `sft`, con `lora`.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones sobre el modelo base.
- Resolución de problemas aritméticos de historia verbal (tarea GSM8K) en javanés, evaluado con el scorer `numeric_match_locale` y decodificación determinista (temperatura 0,0, máximo 2048 tokens).
- Capacidad de razonamiento matemático en inglés heredada del base, aunque con una caída medible de -2,50 puntos porcentuales respecto al original.
- Adaptación lingüística a javañés (`jv`), con mejora de +5,38 puntos sobre el base en la evaluación nativa.
- Capacidad adicional de manejo de etiquetas `think` si el base `Qwen3.5-2B` las soporta (no verificado en la información proporcionada).
- No se documenta soporte de tool calling, function calling, agents o multimodalidad en el modelo card, aunque el base podría soportar alguna de estas capacidades; no se informa de ello.

## Casos de uso

- Investigación sobre olvido catastrófico en lenguas de bajos recursos: este checkpoint es un artefacto experimental que permite reproducir el compromiso entre la mejora en javanés (+5,38) y la pérdida en inglés (-2,50) con la misma configuración del estudio `s01b_language_medium`.
- Evaluación de técnicas de LoRA sobre modelos pequeños: sirve como referencia con hiperparámetros publicados (`r=16`, `alpha=32`, `dropout=0,05`) para comparar métodos de adaptación en un base de ~2B.
- Construcción de pipelines de evaluación con scorers locales: el scorer `numeric_match_locale` con intervalos de confianza Wilson 95% y revisiones de dataset pinneadas permite integrar este checkpoint en benchmarks de exactitud numérica.
- Baseline para fine-tuning adicional en javanés: el modelo puede usarse como punto de partida (o de comparación) para nuevos experimentos en la misma serie, manteniendo la trazabilidad de `docs/experiments.md` y `data/dataset_revisions.json`.
- Estudio de re-instanciaciones de evaluación (pro1): los datos permiten comparar el mismo modelo sobre dos versiones del dataset de evaluación (0,2889 nativo frente a 0,2646 en pro1), útil para medir varianza de la propia evaluación.
- Análisis de sesgo y cobertura lingüística: el checkpoint sirve para cuantificar cuánto se degrada un modelo multilingüe pequeño al especializarlo en una lengua, dato relevante para despliegues reales en Indonesia.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máx. 2048 tokens, intervalos de confianza Wilson 95%. La referencia base es el modelo original evaluado sobre el mismo split y delta está en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| `en` | Regresión en inglés (control de olvido) | 0,7657 [0,742; 0,788] | 1319 | 0,7908 | -2,50 | `sanggusti/gsm8k-en@675872dd` |
| `jv` | Nativa (idioma de entrenamiento y evaluación) | 0,2889 [0,265; 0,314] | 1319 | 0,2350 | +5,38 | `sanggusti/gsm8k-jv@2b92d78b` |
| `jv` (pro1) | Nativa sobre re-instanciación pro1 | 0,2646 [0,241; 0,289] | 1319 | 0,2085 | +5,61 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el repo ocupa 3,9 GB en disco (pesos más adaptador LoRA). Dado que el base es de ~2B parámetros, la inferencia en fp16 requeriría aproximadamente 4-5 GB de VRAM más sobrecarga de contexto; estos valores son estimaciones no verificadas en la información publicada.
- GPU recomendadas: no disponibles; no se documenta hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no hay datos publicados; por el tamaño del base (~2B), un despliegue en fp16 sería viable en GPUs con 8-16 GB, pero no se confirma en la ficha.
- Opciones de despliegue: la librería declarada es `transformers` con `safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Mejora en tarea javanés | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3` | Base ~2B (recuento no verificado) | No disponible | MIT | +5,38 p. p. sobre su base en `jv` nativo | LoRA SFT de investigación, semilla 33 |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible | No disponible en la información | Referencia (0,2350 en `jv`) | Base sin adaptación |
| Otros checkpoints de la serie `s01b_language_medium` | No disponible | No disponible | No disponible | No disponible | La serie se menciona (`configs/series/s01b_language_medium.yaml`) pero no se listan otros miembros |

No se identifican en la información proporcionada modelos comparables adicionales con la misma tarea y tamaño.

## Limitaciones y advertencias

- Es un artefacto de investigación ("Research artifact; see the study reports for scope"); no está pensado ni validado para producción.
- El rendimiento absoluto en javanés es bajo: 0,2889 de precisión en la condición nativa, lejos de utilidad práctica directa para tareas aritméticas.
- Olvido en inglés documentado: -2,50 puntos porcentuales respecto al base (de 0,7908 a 0,7657).
- Los intervalos Wilson son amplios (por ejemplo, 0,265-0,314 para `jv` nativo), con lo que las diferencias de ~5 puntos deben interpretarse con cautela.
- No se declaran restricciones adicionales a la licencia MIT, pero al ser un artefacto de investigación conviene revisar los informes del estudio antes de cualquier uso comercial.
- La ficha no documenta sesgos conocidos, longitud de contexto, idiomas soportados más allá de `jv`, composición del dataset de entrenamiento ni riesgos de alucinación específicos; todos esos datos figuran como no disponibles.
- No se especifica la arquitectura interna del base ni si soporta tool calling, modo thinking o multimodalidad; no debe asumirse.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaño de pesos ni VRAM a partir de él sin medir.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (jv pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
