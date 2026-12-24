# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5` es un punto de control afinado mediante DPO (preferencia directa, variante sigmoid) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el autor `sanggusti` dentro de un estudio privado de ajuste por preferencias nativo. El objetivo concreto es mejorar el razonamiento matemático en indonesio (`id`) sobre el conjunto GSM8K traducido, manteniendo la competencia en inglés como referencia de regresión.

Se trata de un experimento de investigación (etiqueta `research`) orientado a idiomas de bajos recursos, no a un modelo de propósito general. El ajuste se hizo con LoRA de rango 16 sobre todos los módulos lineales, y se evaluó con el criterio `numeric_match_locale` a temperatura 0.0 y máximo de 2048 tokens.

Su relevancia ahora es doble: por un lado, documenta el efecto medible del DPO sigmoid sobre una tarea concreta (+3,71 puntos en indonesio, +1,52 en inglés frente a la base); por otro, sirve como ejemplo reproducible de una cadena de entrenamiento con datos fijados por revisión (`8452b953...`) y semilla determinada (55). El repositorio ocupa 3,9 GB y su licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`qwen3_5_text`) del modelo base Qwen/Qwen3.5-2B; adaptador LoRA sobre todos los módulos lineales |
| Parametros totales | No disponible (los 2B corresponden al nombre del modelo base; no se ha verificado el recuento en el repositorio) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | Hasta 3072 tokens durante el entrenamiento (`max_length`); la ventana efectiva en inferencia no está confirmada en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio se publica en safetensors; no se enumerated variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `id` (indonesio) como idioma de entrenamiento declarado; etiqueta de idioma `id`. No hay listado adicional de idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El punto de control parte de Qwen/Qwen3.5-2B, un modelo de texto de la familia Qwen 3.5 con torre de texto identificada como `qwen3_5_text`. Sobre esa base se aplicó un adaptador LoRA con `lora_r = 16`, `lora_alpha = 32` y `lora_dropout = 0.05` sobre los módulos `down_proj`, `gate_proj`, `up_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. Llama la atención la presencia de `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, propios de bloques lineales tipo SSM o híbridos dentro de la torre de texto; la información disponible no detalla la proporción de capas atención frente a capas recurrentes.

El entrenamiento fue un DPO con función de pérdida `sigmoid`, `beta = 0.1`, tasa de aprendizaje de 5e-6 con planificador coseno (`scheduler_num_cycles = 0.5`), `warmup_ratio = 0.03`, 3 épocas, tamaño de lote efectivo de 4 (batch de 4 con acumulación de gradientes de 4, por dispositivo 1), `max_grad_norm = 1.0`, `weight_decay = 0.0` y truncado `keep_end`. Se usaron 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs` en la revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con una cobertura declarada de 0.388. No se menciona RLHF ni otros conjuntos de datos.

## Capacidades

- Generación de texto conversacional (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento matemático de tipo GSM8K en indonesio, donde se observa la mejora respecto al modelo base.
- Mantenimiento del rendimiento en inglés tras el ajuste (regresión medida en GSM8K-English).
- Capacidad bilingüe implícita id/inglés por la base, aunque solo `id` está declarado en la model card.
- Soporte de `tool calling` no documentado.
- Capacidad de agentes y razonamiento multi-paso no documentada.
- Modo de pensamiento (etiquetas think) no documentado para este punto de control.
- Visión y audio no soportados (modelo de texto, `qwen3_5_text`).

## Casos de uso

- Evaluación interna de DPO sigmoid sobre tareas matemáticas: el punto de control sirve como referencia reproducible para medir cuánto gana un modelo de 2B afinado con preferencias frente a su base en GSM8K indonesio, usando la métrica `numeric_match_locale` a temperatura 0.0.
- Traducción y resolución de problemas de aritmética escolares en indonesio: los problemas con pasos básicos de suma, división y porcentajes se resuelven con la cadena de razonamiento del modelo base más el sesgo hacia respuestas preferidas que introduce el DPO.
- Generación de datos sintéticos en indonesio: el modelo emite soluciones numeradas en `id` que pueden filtrarse con el mismo scorer `numeric_match_locale` para ampliar el conjunto `gsm8k-id-rft-pairs`.
- Prototipos de asistentes educativos en indonesio en entornos con GPU modesta: un modelo de 2B con cuantización permite ejecutar pruebas de calidad de explicaciones paso a paso sin infraestructura dedicada.
- Investigación sobre corrupción de competencias en inglés: sirve para estudiar el equilibrio entre mejora en el idioma objetivo (+3,71 en id) y regresión en el idioma de origen (+1,52 en inglés), un phenomenon habitual en ajustes con datos limitados.
- Generación de respuestas cortas para preguntas de matemáticas en encuestas y formularios: el scorer de coincidencia numérica hace viable usarlo como extracción de respuesta final en pipelines donde solo importa el número.
- Evaluación comparativa de métodos de preferencia: combinado con los otros puntos de control de la serie `s01c_language_medium` (mismas semillas y configuración), permite aislar el efecto de la variante DPO sigmoid frente a otras alternativas.

## Benchmarks y rendimiento

| Evaluación | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| Inglés (`sanggusti/gsm8k-en@675872dd`) | Punto de control DPO | 0.8059 [0.784, 0.826] | 1319 | 0.7908 | +1.52 |
| Indonesio (`sanggusti/gsm8k-id@4123fdb5`) | Punto de control DPO sigmoid | 0.6990 [0.674, 0.723] | 1319 | 0.6619 | +3.71 |

Intervalos de confianza Wilson al 95 %. Scorer: `numeric_match_locale`, decodificación con temperatura 0.0 y 2048 tokens máximos. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia: al tratarse de un ajuste sobre una base de 2B, los pesos en bf16 y el adaptador LoRA (rango 16) caben con holgura en una única GPU consumer de 8 GB. El repositorio pesa 3,9 GB, lo que es compatible con carga en precisión nativa y espacio adicional para la caché de claves/valores a 3072 tokens.
- GPU recomendadas: cualquier GPU RTX con 8 GB o más (RTX 3060, 3070, 4060 Ti, 4090) para pruebas de desarrollo; A100/H100 solo para tirar de lote grande, no son necesarias por tamaño.
- Cabe en GPU consumer: sí, en tarjetas con ≥8 GB si se carga en bf16 o fp16; cuantizaciones GGUF de 4 bits deberían permitir incluso tarjetas de 4-6 GB, aunque no se publican variantes cuantizadas en el repositorio.
- Despliegue: el punto de control está en safetensors y declarado compatible con `text-generation` y `endpoints_compatible`; para servidores se puede usar vLLM o TGI, y si se convierte a GGUF, llama.cpp y Ollama. La información no incluye archivos de cuantización listos para usar.
- Latencia y throughput: no disponible. La evaluación se hizo a temperatura 0.0 con hasta 2048 tokens de salida, pero no se publican medidas de latencia ni tokens/segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DPO sigmoid) | 2B nominales | 3072 de entrenamiento | id 0.6990; en 0.8059 | MIT | Hugging Face (3,9 GB, 99 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B nominales | No disponible | id 0.6619; en 0.7908 | No disponible (la del modelo base) | Hugging Face |
| Otros puntos de control de la serie s01c | 2B nominales | 3072 de entrenamiento | No disponible | MIT | No disponible |
| Modelos de 2B para matemáticas en los idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos duros es frente al modelo base, del que el checkpoint parte. No hay otros modelos de 2B con evaluación GSM8K indonesia publicada en la información disponible para hacer una comparativa homogénea.

## Limitaciones y advertencias

- Es un artefacto de investigación (etiqueta `research`): el propio autor remite a los informes del estudio para conocer el alcance, que no se detalla en la model card.
- El conjunto de entrenamiento es muy pequeño (388 filas, cobertura 0.388), por lo que los efectos de DPO pueden ser ruidosos fuera de GSM8K; la evaluación usa intervalos Wilson al 95 % pero no hay evaluación en dominios fuera de matemáticas.
- Riesgo de alucinación: no se documenta evaluación de hechos; el DPO sobre pares numéricos no reduce fidelidad a hechos generales.
- Sesgos: no hay diagnóstico publicado sobre sesgos de género, nacionalidad o cultura en indonesio.
- Idioma: solo `id` está declarado. El inglés mantiene rendimiento, pero otros idiomas no están evaluados y el ajuste puede degradarlo.
- Uso comercial permitido por licencia MIT, pero la licencia MIT cubre el checkpoint; las condiciones del modelo base Qwen/Qwen3.5-2B deben revisarse por separado.
- No hay variantes cuantizadas oficiales en el repositorio; quien necesite GGUF deberá convertir los safetensors.
- La nota de Hugging Face indica que el recuento de parámetros es sin verificar, por lo que el "2B" del nombre no es un dato confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencias a ficheros internos del estudio citados en la model card: `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` sección 3 (no son URLs públicas; no se han encontrado enlaces web adicionales).
