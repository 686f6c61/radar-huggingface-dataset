# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio denominado "native-preference-tuning" (configuración de serie `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma `min` (minangkabau). El entrenamiento se realizó con LoRA sobre módulos lineales y datos derivados del conjunto `sanggusti/gsm8k-min-rft-pairs` (329 filas, cobertura 0,329).

El modelo resuelve un problema muy acotado: mejorar el rendimiento aritmético en minangkabau (evaluado sobre GSM8K traducido) manteniendo razonablemente el rendimiento en inglés. Según la model card, el checkpoint gana +6,29 puntos de precisión en `min` (0,3404 frente a 0,2775 del base) a costa de una regresión de -2,35 puntos en inglés (0,7672 frente a 0,7908). Es relevante como artefacto de investigación reproducible sobre ajuste por preferencias en lenguas de bajos recursos, no como modelo de propósito general.

El repositorio ocupa 3,9 GB en formato safetensors y la librería declarada es transformers. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura `qwen3_5_text`; se trata de un ajuste LoRA sobre Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card solo indica `max_length` de entrenamiento: 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `min` (minangkabau) según la model card; el resto, no disponible |
| Licencia | MIT (según frontmatter de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante KTO (Kahneman-Tversky Optimization), un método de ajuste por preferencias, aplicado como LoRA sobre el modelo base Qwen/Qwen3.5-2B. Los módulos entrenables son todos los lineales (`all-linear`), con `lora_r` 16, `lora_alpha` 32 y `lora_dropout` 0,05. La lista de `target_modules` incluye proyecciones estándar de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de módulos `in_proj_*` y `out_proj`, lo que sugiere componentes adicionales en el bloque del transformer base; la model card no detalla la arquitectura interna.

Hiperparámetros destacados: `learning_rate` 5e-06, `batch_size` 4 con `per_device_batch_size` 2 y `gradient_accumulation_steps` 2, 3 épocas, scheduler coseno con `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0, `beta` 0,1 y `train_on_inputs` verdadero. Los datos provienen de `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. No se especifica el número total de tokens de entrenamiento ni si hubo otras fases (SFT, RLHF) además del ajuste KTO.

## Capacidades

- Generación de texto y resolución de problemas aritméticos de estilo GSM8K, con mejora medida en minangkabau (+6,29 puntos sobre el base).
- Razonamiento matemático elemental en inglés con rendimiento ligeramente inferior al base (-2,35 puntos).
- Capacidad multilingüe limitada al par inglés/minangkabau evaluado; no hay datos de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso más allá del propio formato de cadena de pensamiento de GSM8K.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- No se documenta decodificación especulativa ni optimizaciones de inferencia específicas.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, configuración `s01c_language_medium`) para medir el compromiso entre mejora en `min` y regresión en inglés.
- Evaluación de métodos KTO frente a otros métodos de preferencia: al compartir base y datos con otros checkpoints de la serie, permite aislar el efecto del método y de los hiperparámetros.
- Experimentos de LoRA sobre modelos pequeños: los módulos objetivo y los hiperparámetros documentados permiten replicar el entrenamiento con presupuesto reducido.
- Benchmarking de GSM8K traducido: útil para validar pipelines de evaluación con `numeric_match_locale` y decodificación a temperatura 0,0.
- Estudio de transferencia cross-lingüe: cuantifica cuánto se degrada el inglés al optimizar preferencias en minangkabau, dato relevante para decidir si conviene un ajuste multi-idioma.
- Docencia y formación en ajuste fino: ejemplo completo de model card con hiperparámetros, revisión de dataset y métricas con intervalos de Wilson.
- No se recomienda su uso en producción como asistente general: su alcance es de artefacto de investigación.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7672 [0,744, 0,789] | 1319 | 0,7908 | -2,35 | `sanggusti/gsm8k-en@7b1298ef` |
| min | KTO nativo | 0,3404 [0,315, 0,366] | 1319 | 0,2775 | +6,29 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y la model card no ofrece datos de pesos ni de cuantización; no debe inferirse a partir del tamaño del repo (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8 | no disponible (base Qwen/Qwen3.5-2B) | no disponible | GSM8K en: 0,7672; min: 0,3404 | MIT (según model card) | Hugging Face, 78 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | GSM8K en: 0,7908; min: 0,2775 | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Regresión en inglés de -2,35 puntos de precisión (de 0,7908 a 0,7672), lo que desaconseja sustituir al base en tareas en inglés sin evaluar.
- Precisión absoluta baja en minangkabau (0,3404), insuficiente para aplicaciones de producción sensibles a la exactitud.
- Cobertura de datos reducida: 329 filas con cobertura 0,329, lo que limita la generalización fuera del dominio GSM8K.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; el dominio matemático de GSM8K es propenso a errores de cálculo y a respuestas plausibles pero incorrectas.
- Limitaciones de contexto: no se documenta la longitud de contexto del modelo; solo `max_length` de entrenamiento (3072).
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- No se documentan cuantizaciones ni formatos GGUF, lo que dificulta el despliegue en entornos con recursos limitados.
- El recuento de parámetros no está verificado; no deben extraerse conclusiones de tamaño o VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `7b1298ef`)
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min (revisión `d468efb6`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
