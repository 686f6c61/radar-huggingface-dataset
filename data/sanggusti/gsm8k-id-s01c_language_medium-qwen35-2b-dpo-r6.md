# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste fino de preferencias en entornos de bajos recursos ("native-preference-tuning study", configuración s01c_language_medium). El entrenamiento se realizó con LoRA sobre el conjunto de datos sanggusti/gsm8k-id-rft-pairs (388 filas, revisión fijada), con idioma de entrenamiento indonesio (id) y semilla 66.

El modelo está orientado a la resolución de problemas matemáticos de tipo GSM8K en indonesio, con evaluación también en inglés para medir regresión. Su relevancia radica en que documenta de forma reproducible un pipeline de DPO sobre un modelo de 2B para un idioma de bajos recursos, con métricas de exactitud numérica y comparación frente al modelo base en el mismo split.

Se distribuye en formato safetensors con la librería transformers, con un tamaño de repositorio de 3.9 GB. Es un artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para delimitar su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica base Qwen/Qwen3.5-2B, pero el recuento no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) según la model card; evaluación adicional en inglés (en) |
| Licencia | MIT (según el frontmatter de la model card); el campo de licencia de Hugging Face figura como no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante DPO con función de pérdida sigmoide, usando LoRA con rango 16, alpha 32 y dropout 0.05 sobre todos los módulos lineales (gate_proj, down_proj, up_proj, q_proj, k_proj, v_proj, o_proj, out_proj e in_proj_qkv, in_proj_a, in_proj_b, in_proj_z). El conjunto de datos de preferencias es sanggusti/gsm8k-id-rft-pairs, con 388 filas y cobertura 0.388.

Los hiperparámetros documentados incluyen learning rate 5e-06, beta 0.1, 3 épocas, batch size efectivo de 16 (batch 4 con acumulación de gradientes 4, per_device_batch_size 1), scheduler coseno con warmup_ratio 0.03, max_grad_norm 1.0, max_length 3072, truncation_mode keep_end y train_on_inputs activado. La evaluación usa el scorer numeric_match_locale con temperatura 0.0 y 2048 tokens máximos, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de tipo GSM8K.
- Resolución de problemas aritméticos de varios pasos en indonesio, con evaluación de regresión en inglés.
- Ajuste de preferencias para alinear las respuestas con pares de preferencia del dataset gsm8k-id-rft-pairs.
- Capacidad multilingüe limitada: indonesio como idioma de entrenamiento y evaluación en inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de etiquetas think.

## Casos de uso

- Evaluación de técnicas de DPO en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible frente al modelo base en el split gsm8k-id, con delta documentado de +2,20 puntos de exactitud.
- Investigación en ajuste fino con LoRA: los hiperparámetros completos y la revisión fijada del dataset permiten replicar el experimento y analizar el efecto del rango, beta y scheduler.
- Benchmarking de modelos de 2B en matemáticas: útil para medir exactitud numérica en GSM8K indonesio e inglés con el scorer numeric_match_locale a temperatura 0.0.
- Estudio de regresión multilingüe: la evaluación en inglés (0.8074 frente a 0.7908 del base) permite analizar si el ajuste en indonesio degrada el rendimiento en otro idioma.
- Docencia y formación en pipelines de preferencias: el repositorio documenta linaje, pines de datos y exportaciones de evaluación, lo que facilita usarlo como ejemplo didáctico de un flujo completo de DPO.
- Prototipado de tutores de matemáticas en indonesio: aunque es un artefacto de investigación, puede emplearse en entornos controlados para generar explicaciones paso a paso de problemas aritméticos.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8074 [0.785, 0.828] | 1319 | 0.7908 | +1.67 | sanggusti/gsm8k-en@7b1298ef |
| id | Checkpoint DPO-sigmoid nativo | 0.6839 [0.658, 0.708] | 1319 | 0.6619 | +2.20 | sanggusti/gsm8k-id@4123fdb5 |

Los intervalos son Wilson al 95 %. El scorer empleado es numeric_match_locale con temperatura 0.0 y 2048 tokens máximos. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 3.9 GB en safetensors. El nombre del checkpoint sugiere un modelo base de 2B, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica library_name transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6 | No disponible (base Qwen/Qwen3.5-2B) | No disponible | GSM8K id 0.6839; en 0.8074 | MIT (model card) | Hugging Face, 44 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | GSM8K id 0.6619; en 0.7908 | No disponible | Hugging Face |
| Otras variantes del estudio s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al modelo base Qwen/Qwen3.5-2B en el mismo split: el checkpoint DPO mejora +2,20 puntos en indonesio y +1,67 en inglés. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo etiqueta explícitamente como "research artifact" y remite a los informes del estudio para delimitar su alcance.
- Riesgo de alucinación: no se documenta; al estar entrenado sobre 388 filas de un dataset de preferencias, la cobertura es limitada (0.388) y la generalización fuera de GSM8K no está evaluada.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: entrenamiento en indonesio y evaluación en inglés; no se documenta soporte para otros idiomas.
- Restricciones de licencia: el frontmatter declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia antes de uso comercial.
- Caveat de producción: no se documentan cuantizaciones, requisitos de hardware ni opciones de despliegue, y el recuento de parámetros no está verificado.
- El campo de idiomas de Hugging Face figura como no disponible, aunque la model card declara indonesio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
