# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino de preferencias nativo (código de serie `s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el javanés (`jv`), dentro de la familia de lenguas indonesias.

El objetivo declarado es mejorar el razonamiento aritmético en javanés sobre el conjunto de evaluación GSM8K traducido a ese idioma. Según la propia model card, el ajuste con KTO eleva la precisión en javanés de 0,2350 (base) a 0,2881, mientras que la precisión en inglés retrocede ligeramente de 0,7908 a 0,7900. El modelo se publica como artefacto de investigación, con licencia MIT, en formato `safetensors` compatible con `transformers`.

Su relevancia radica en que documenta una receta reproducible (LoRA sobre todas las capas lineales, KTO con beta 0,1, tres épocas, `max_length` 3072) y un compromiso explícito entre fidelidad al idioma de destino y regresión en inglés, un aspecto crítico al adaptar modelos multilingües a lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de texto; el checkpoint se publica como adaptador LoRA sobre `Qwen/Qwen3.5-2B`) |
| Parametros totales | No disponible de forma verificada. El modelo base es Qwen/Qwen3.5-2B; el recuento de parámetros del repositorio no está verificado |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible como contexto nativo del modelo base. Durante el entrenamiento se usó `max_length` de 3072 tokens; en evaluación, `max_tokens` de 2048 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; inglés (`en`) evaluado como referencia de regresión. La model card no declara una lista completa de idiomas |
| Licencia | MIT |
| Formato de pesos | `safetensors` (repositorio de 3,9 GB; librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B` mediante LoRA con rango 16, `lora_alpha` 32 y `lora_dropout` 0,05, aplicado a todas las capas lineales (`all-linear`). Los módulos objetivo declarados incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, así como `in_proj_qkv`, `in_proj_z`, `in_proj_b` y `in_proj_a`. La presencia de módulos `in_proj_*` sugiere componentes híbridos o de tipo SSM/atención lineal en el modelo base, aunque la model card no detalla la arquitectura interna de Qwen3.5-2B.

El entrenamiento usa KTO (`loss_type: kto`) con `beta` 0,1, learning rate 5e-6, scheduler coseno con `warmup_ratio` 0,03, `weight_decay` 0,0 y `max_grad_norm` 1,0. Se ejecutaron 3 épocas con `batch_size` 4, `per_device_batch_size` 2 y `gradient_accumulation_steps` 2, con `train_on_inputs` activado y semilla 77. El conjunto de datos es `sanggusti/gsm8k-jv-rft-pairs` en la revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y una cobertura declarada de 0,325.

## Capacidades

- Generación de texto conversacional en javanés, orientada a la resolución de problemas aritméticos de tipo GSM8K.
- Razonamiento matemático de varios pasos con respuesta numérica final, evaluado con el scorer `numeric_match_locale`.
- Capacidad de ajuste por preferencias sobre pares de respuestas, lo que permite alinear el estilo y la corrección de las cadenas de razonamiento.
- Evaluación determinista con temperatura 0,0 y hasta 2048 tokens de generación.
- Capacidades multilingües limitadas al ámbito documentado: javanés como idioma de destino e inglés como referencia.
- Soporte de `tool calling`, agentes, visión, audio o modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación en ajuste fino de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible frente al base Qwen3.5-2B con la misma partición de evaluación (`sanggusti/gsm8k-jv@2b92d78b`).
- Estudio de regresión multilingüe: permite medir el coste en inglés (−0,08 puntos) al adaptar el modelo al javanés, útil para diseñar estrategias de mitigación.
- Evaluación de metodologías KTO frente a DPO o SFT en un dominio acotado (razonamiento aritmético), con hiperparámetros documentados.
- Generación de resúmenes de razonamiento matemático en javanés para materiales educativos de bajo coste computacional, dado el tamaño de 2B del modelo base.
- Prototipado de asistentes conversacionales en javanés en entornos con recursos limitados, siempre que se acepte una precisión de ~29 % en GSM8K-jv.
- Reproducción de pipelines de evaluación con `numeric_match_locale` y extracción de respuestas numéricas finales, útil para construir bancos de pruebas locales.
- Base para experimentos posteriores de destilación o ajuste adicional con más datos javaneses, aprovechando el adaptador LoRA ya entrenado.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale` con temperatura 0,0, `max_tokens` 2048 e intervalos de confianza Wilson al 95 %. El delta se expresa en puntos de precisión frente al modelo base fijado, evaluado en la misma partición.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7900 [0,767; 0,811] | 1319 | 0,7908 | −0,08 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint KTO nativo | 0,2881 [0,264; 0,313] | 1319 | 0,2350 | +5,31 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parámetros y el repositorio pesa 3,9 GB, pero la model card no ofrece medidas de VRAM ni de cuantizaciones.
- GPU recomendadas: no especificadas. Por el tamaño del modelo base (2B), cabría esperar ejecución en GPUs de consumo, pero no hay datos confirmados en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado en la documentación; dependería del peso real del checkpoint y del formato de cuantización, que no se detalla.
- Opciones de despliegue: el repositorio es compatible con `transformers` (tag `endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7` | Base 2B (adaptador LoRA) | No disponible (entrenamiento con `max_length` 3072) | GSM8K-jv: 0,2881; GSM8K-en: 0,7900 | MIT | Hugging Face, 113 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B | No disponible en la información proporcionada | GSM8K-jv: 0,2350; GSM8K-en: 0,7908 (según la model card) | No disponible en la información proporcionada | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica «Research artifact; see the study reports for scope». No está pensado como producto listo para producción.
- Precisión absoluta baja en javanés: 0,2881 sobre GSM8K-jv, lejos del 0,7900 en inglés; no es adecuado para tareas matemáticas fiables en javanés sin validación humana.
- Sesgos: no documentados en la model card; el entrenamiento con 325 filas de un único dataset puede introducir sesgos de dominio y de estilo de respuesta.
- Riesgo de alucinación: no evaluado explícitamente; los modelos de 2B ajustados con preferencias sobre un dataset pequeño suelen mostrar degradación en dominios fuera de distribución.
- Cobertura del entrenamiento limitada: 325 filas con cobertura 0,325, lo que reduce la generalización más allá de GSM8K-jv.
- Regresión en inglés: −0,08 puntos en GSM8K-en, pequeña pero documentada; conviene monitorizarla si el modelo se usa en contextos multilingües.
- Idiomas: solo javanés e inglés están documentados; el comportamiento en otras lenguas indonesias o en castellano no está verificado.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene revisar.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en entornos locales requiere convertir los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
