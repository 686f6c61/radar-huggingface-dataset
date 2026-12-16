# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO, *Kahneman-Tversky Optimization*) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigación dentro de un estudio de *native preference tuning* sobre lenguas de bajos recursos, en concreto el javanés (`jv`). El objetivo declarado es mejorar el razonamiento aritmético en javanés (tarea GSM8K traducida) sin degradar el rendimiento en inglés.

El entrenamiento se realizó con LoRA (`r=16`, `alpha=32`, `dropout=0.05`, todos los módulos lineales) sobre un conjunto de 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs`, durante 3 épocas y con `max_length` de 3072. El checkpoint se publica en formato `safetensors` con la librería `transformers`, ocupa 3.9 GB en el repositorio y se etiqueta con `qwen3_5_text`, lo que sugiere que el base pertenece a la familia Qwen3.5 de 2B.

La relevancia es acotada pero clara: es un ejemplo reproducible de cómo aplicar KTO con LoRA para adaptar un modelo multilingüe a una lengua de bajos recursos, con métricas de evaluación publicadas tanto en javanés como en inglés. No es un modelo listo para producción, sino un artefacto de investigación con licencia MIT según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el tamaño del repo es 3.9 GB) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors` sin cuantizar) |
| Idiomas soportados | Javanés (`jv`) como idioma de ajuste; inglés evaluado como regresión. La model card declara `language: [jv]` |
| Licencia | MIT (según la model card; el campo de licencia de Hugging Face aparece como "no disponible") |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con tag `qwen3_5_text`. La información disponible no detalla la arquitectura interna del base (número de capas, dimensión oculta, tipo de atención), por lo que esos datos deben consultarse en la model card del modelo original. El ajuste se aplica mediante LoRA con `r=16`, `alpha=32`, `dropout=0.05` y módulos objetivo `all-linear`, incluyendo proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones específicas `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`.

El método de ajuste es KTO (`loss_type: kto`) con `beta=0.1`, optimizador con `learning_rate=5e-06`, scheduler coseno (`scheduler_num_cycles=0.5`), `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `batch_size=4` con `gradient_accumulation_steps=2` (`per_device_batch_size=2`) y 3 épocas. El dataset de entrenamiento es `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y cobertura 0.325. La semilla es 44. No se menciona RLHF clásico ni DPO; el único método de preferencias es KTO.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas tipo GSM8K, con evaluación específica en javanés e inglés.
- Resolución de problemas matemáticos de varios pasos (el scorer `numeric_match_locale` sugiere evaluación de respuesta numérica final).
- Capacidad multilingüe heredada del base Qwen3.5-2B, aunque el ajuste se centra en javanés.
- No hay información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte explícito de etiquetas think ni de modos de pensamiento en la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar KTO frente a otros métodos (DPO, ORPO) sobre el mismo base y dataset, gracias a que se publican hiperparámetros, semilla y revisión del dataset.
- Evaluación de regresión multilingüe: permite medir cuánto degrada el ajuste en javanés el rendimiento en inglés (en este caso, delta de +0.08 puntos en inglés frente a +3.56 en javanés), útil para diseñar pipelines de evaluación bilingüe.
- Generación de respuestas matemáticas en javanés para datasets educativos: el modelo puede producir soluciones paso a paso en javanés con una precisión del 27,07 % en GSM8K-jv, adecuada para prototipos de tutores o generación de datos sintéticos con revisión humana.
- Análisis de transferencia entre idiomas: al mantener el rendimiento en inglés (79,15 % de precisión) mientras se mejora el javanés, el checkpoint es útil para estudiar cuánto conocimiento aritmético se transfiere desde el idioma de entrenamiento principal del base.
- Punto de partida para ajustes posteriores: al ser un LoRA KTO de bajo rango, puede servir como inicialización para experimentos adicionales de SFT o KTO en javanés sin partir del base completo.
- Benchmarking de infraestructura de evaluación: el scorer `numeric_match_locale` con temperatura 0.0 y 2048 tokens máximos permite reproducir evaluaciones deterministas y comparar checkpoints de la misma serie (`s01c_language_medium`).
- Estudio de artefactos de investigación: útil para auditar cómo se documentan hiperparámetros, pines de dataset y ledger de experimentos en publicaciones de Hugging Face.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (scorer `numeric_match_locale`, temperatura 0.0, `max_tokens=2048`, intervalos Wilson al 95 %, `n=1319` por condición):

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0.7915 [0.769, 0.813] | 1319 | 0.7908 | +0.08 |
| jv | KTO nativo en javanés | 0.2707 [0.247, 0.295] | 1319 | 0.2350 | +3.56 |

El delta se expresa en puntos de accuracy (checkpoint menos base). El ajuste mejora el javanés en 3,56 puntos y mantiene prácticamente intacto el inglés (+0,08 puntos). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros no está confirmado y el tamaño del repo (3.9 GB) incluye pesos y posibles artefactos de entrenamiento, por lo que no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real del base `Qwen/Qwen3.5-2B`, que no se detalla.
- Opciones de despliegue: el checkpoint se publica para `transformers` con pesos `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas. La información proporcionada solo incluye el modelo base `Qwen/Qwen3.5-2B` como referencia de evaluación (accuracy 0.7908 en inglés y 0.2350 en javanés), pero no se detallan parámetros, contexto ni licencia del base en esta ficha. Otros checkpoints de la misma serie (`s01c_language_medium`) no se describen en la información disponible.

| Modelo | Parametros | Contexto | Accuracy jv | Accuracy en | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (KTO, r4) | No disponible | No disponible (max_length entrenamiento 3072) | 0.2707 | 0.7915 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0.2350 | 0.7908 | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión baja en javanés: 27,07 % en GSM8K-jv, insuficiente para uso autónomo en aplicaciones matemáticas reales sin verificación humana.
- Dataset de entrenamiento pequeño: 325 filas con cobertura 0.325, lo que limita la generalización y aumenta el riesgo de sobreajuste al conjunto de evaluación.
- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre un base multilingüe, hereda los sesgos del base, que no se detallan.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas aritméticas con precisión del 27 % el riesgo de respuestas incorrectas es alto.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face aparece como "no disponible"; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Idiomas: el ajuste se centra en javanés; el resto de idiomas del base no se evalúan en esta ficha.
- Contexto: el `max_length` de entrenamiento es 3072, pero la longitud de contexto efectiva del modelo no se documenta.
- Formato de pesos: solo `safetensors`; no hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
