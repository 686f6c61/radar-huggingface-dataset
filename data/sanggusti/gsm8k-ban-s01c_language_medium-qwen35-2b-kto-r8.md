# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) derivado del modelo base `Qwen/Qwen3.5-2B` mediante LoRA, publicado por el usuario sanggusti. Forma parte de un estudio de investigación sobre ajuste fino nativo de preferencias en idiomas de bajos recursos, en concreto el balinés (`ban`), una lengua de Indonesia con escasa representación en corpus de entrenamiento.

El modelo se entrena sobre `sanggusti/gsm8k-ban-rft-pairs` (364 filas, revisión fijada `c8727510c990e33585e938b9f9c8461d2ec12a66`), un conjunto de pares de preferencia generados por RFT sobre el benchmark GSM8K traducido al balinés. El objetivo es mejorar la precisión aritmética en balinés sin degradar en exceso el rendimiento en inglés. Según la evaluación del autor, el checkpoint gana +4,17 puntos de exactitud en balinés (0,2244 frente a 0,1827 del base) a costa de una pérdida de -1,90 puntos en inglés (0,7718 frente a 0,7908).

Es un artefacto de investigación con 27 descargas y 0 likes en el momento de la consulta, orientado a estudiar la transferencia de preferencias en lenguas de bajos recursos, no a un uso comercial de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `Qwen/Qwen3.5-2B`; adaptador LoRA sobre módulos lineales) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa `max_length` 3072, pero no se especifica la ventana de contexto del base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balinés (`ban`); el base Qwen3.5-2B soporta multitud de idiomas, pero el ajuste se centra en `ban` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repo | 3,9 GB |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | KTO (preference tuning) con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Dataset de entrenamiento | `sanggusti/gsm8k-ban-rft-pairs` (364 filas) |
| Semilla | 88 |
| Epocas | 3 |
| Learning rate | 5e-06 (cosine, warmup 0,03) |
| Batch size | 4 (per_device 2, gradient accumulation 2) |
| Beta (KTO) | 0,1 |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5. El ajuste emplea KTO (Kahneman-Tversky Optimisation), una variante de optimización por preferencias que no requiere pares emparejados, con `beta=0.1`, `loss_type=kto`, `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`.

Los módulos objetivo del LoRA son `q_proj`, `v_proj`, `k_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv` e `in_proj_z`, lo que indica que el base incorpora capas de atención lineal o híbrida con proyecciones `in_proj_*` además de la atención estándar. El entrenamiento se realizó durante 3 épocas sobre 364 filas del dataset `sanggusti/gsm8k-ban-rft-pairs` (cobertura 0,364), con `max_length=3072`. No se detalla la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del KTO.

## Capacidades

- Generación de texto en balinés (`ban`) y en los idiomas del base Qwen3.5-2B.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, con mejora medida en balinés (+4,17 puntos de exactitud).
- Ajuste por preferencias orientado a respuestas de mayor calidad en el idioma objetivo.
- Capacidad de conversación multi-turno heredada del base (tag `conversational`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- El modelo está etiquetado como `endpoints_compatible`, por lo que puede desplegarse en infraestructura de inferencia compatible con transformers.

## Casos de uso

- Investigación sobre ajuste fino de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, configuración `s01c_language_medium`) para estudiar cómo KTO con LoRA afecta a la precisión aritmética en balinés frente al modelo base.
- Evaluación de regresión multilingüe: al medir simultáneamente exactitud en balinés y en inglés, permite cuantificar el compromiso entre mejora en el idioma objetivo y degradación en el idioma dominante del base (-1,90 puntos en inglés).
- Generación de respuestas matemáticas en balinés para conjuntos de evaluación GSM8K traducidos: el modelo puede usarse para producir predicciones numéricas con `temperature=0.0` y `max_tokens=2048`, tal como en la evaluación del autor.
- Línea base para experimentos de ajuste por preferencias: otros investigadores pueden comparar sus propios adaptadores KTO, DPO o RLHF contra este checkpoint en el mismo split (`sanggusti/gsm8k-ban@cfd6043c`).
- Estudio de adaptadores LoRA sobre modelos Qwen3.5 pequeños: la configuración de módulos objetivo (`in_proj_*`, `gate_proj`, etc.) documenta qué capas conviene adaptar en arquitecturas híbridas de esta familia.
- Docencia y divulgación sobre preference tuning: el repositorio incluye hiperparámetros completos, semilla y revisiones fijadas de datasets, lo que facilita reproducir el flujo en un curso o taller.

## Benchmarks y rendimiento

Evaluación del autor con el scorer `numeric_match_locale`, decodificación con `temperature=0.0` y `max_tokens=2048`; intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2244 [0,203; 0,248] | 1319 | 0,1827 | +4,17 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresion en ingles, checkpoint KTO | 0,7718 [0,748; 0,794] | 1319 | 0,7908 | -1,90 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El autor advierte explícitamente de no inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar. El repo ocupa 3,9 GB, lo que da una cota superior del espacio en disco de los pesos en safetensors, pero no equivale a la VRAM de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No se especifica; el modelo base es de la familia Qwen3.5-2B, pero no hay datos verificados de VRAM en la ficha.
- Opciones de despliegue: `transformers` (librería declarada), con compatibilidad con endpoints (`endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r8` | No disponible (base Qwen3.5-2B + LoRA) | No disponible | GSM8K ban: 0,2244; en: 0,7718 | MIT | Hugging Face (27 descargas) |
| `Qwen/Qwen3.5-2B` (base) | No disponible en la información | No disponible | GSM8K ban: 0,1827; en: 0,7908 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` (método DPO/RLHF, otras semillas) | No disponible | No disponible | No disponible | MIT (según la serie) | No disponible en la información |

No se dispone de datos de otros modelos comparables de la misma categoría (ajuste por preferencias en balinés) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como `research` y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Exactitud absoluta baja en balinés (0,2244), aunque mejora al base; el modelo falla en más del 77 % de los problemas GSM8K en ese idioma.
- Regresión en inglés de -1,90 puntos, lo que indica un compromiso entre idioma objetivo e idioma dominante del base.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-2B hereda los sesgos del base, que no se detallan.
- Riesgo de alucinación: no cuantificado; el dominio evaluado es aritmético y el scorer es de coincidencia numérica, por lo que no se mide la veracidad del razonamiento intermedio.
- Cobertura de entrenamiento limitada: solo 364 filas y cobertura 0,364 del dataset, con 3 épocas, lo que restringe la generalización.
- Longitud de contexto: el entrenamiento usa `max_length=3072`, pero no se especifica la ventana efectiva del modelo base.
- Licencia MIT: permite uso comercial según los términos del repositorio, pero el modelo base Qwen3.5-2B puede tener condiciones propias que deben verificarse antes de un uso comercial.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse que las herede del base sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r8
- Dataset de entrenamiento: `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`)
- Dataset de evaluación en balinés: `sanggusti/gsm8k-ban@cfd6043c`
- Dataset de evaluación en inglés: `sanggusti/gsm8k-en@675872dd`
- Modelo base: `Qwen/Qwen3.5-2B`
- Configuración de la serie: `configs/series/s01c_language_medium.yaml`
- Fijación de revisiones de datos: `data/dataset_revisions.json`
- Exportaciones de evaluación: `logs/<series>/<benchmark>/<lang>/<condition>/`
- Registro del estudio: `docs/experiments.md`, sección 3
- Resultado de búsqueda web no relacionado con el modelo: https://translate.google.com/about/
