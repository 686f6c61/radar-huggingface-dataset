# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8` es un adaptador LoRA obtenido mediante ajuste por preferencias con KTO (Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario de Hugging Face `sanggusti` como parte de un estudio de ajuste por preferencias en idiomas de bajos recursos, concretamente el idioma min (etiqueta `min`, asociada al indonesio en los tags del repositorio). El problema que aborda es la mejora del rendimiento aritmético en ese idioma sin degradar en exceso el rendimiento en inglés.

El checkpoint se entrenó con 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs` durante 3 épocas, con rango LoRA 16 y alpha 32 sobre todos los módulos lineales. La evaluación reportada por el autor muestra una mejora de +6,29 puntos porcentuales en precisión sobre el split `gsm8k-min` (de 0,2775 a 0,3404) y una caída de -2,35 puntos en el split `gsm8k-en` (de 0,7908 a 0,7672). Es un artefacto de investigación, no un modelo de producción, y su relevancia actual es acotada: sirve como evidencia empírica de cómo el ajuste por preferencias con datos escasos puede mejorar un idioma de bajos recursos a costa de un pequeño retroceso en el idioma dominante del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `Qwen/Qwen3.5-2B`), con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; el tamaño del repo es de 3,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó `max_length` de 3072 |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | `min` (etiqueta declarada en la model card); el modelo base soporta multilingüe, aunque no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, que es un transformer decoder-only de la familia Qwen 3.5. El adaptador se entrenó con KTO (`loss_type: kto`) con `beta` 0.1, rango LoRA 16, `lora_alpha` 32, `lora_dropout` 0.05 y módulos objetivo que cubren todas las proyecciones lineales del bloque (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de entrada `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El optimizador usó `learning_rate` 5e-6, `lr_scheduler_type` coseno con 0.5 ciclos, `warmup_ratio` 0.03, `max_grad_norm` 1.0 y `weight_decay` 0.0. El entrenamiento duró 3 épocas con `batch_size` 4 y `gradient_accumulation_steps` 2 (`per_device_batch_size` 2), y `train_on_inputs` activado.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0.329. El estudio se identifica como `s01c_language_medium` con semilla 88. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación con temperatura 0.0 y `max_tokens` 2048, con intervalos de confianza de Wilson al 95 %. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de tipo GSM8K en el idioma `min`.
- Ajuste por preferencias con KTO, que en este caso se ha aplicado para mejorar la precisión numérica en el idioma objetivo.
- Capacidades heredadas del modelo base `Qwen/Qwen3.5-2B`: generación de texto conversacional y multilingüe.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: el modelo base es multilingüe, pero el adaptador está entrenado específicamente para `min`; el impacto en otros idiomas no se detalla salvo la regresión en inglés medida.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la información proporcionada.

## Casos de uso

- Evaluación de investigación sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, configuración documentada) para medir cómo KTO con 329 filas afecta a la precisión aritmética en `min` frente al modelo base.
- Estudio de compromiso entre idiomas (trade-off): permite cuantificar la pérdida de rendimiento en inglés (-2,35 puntos) frente a la ganancia en `min` (+6,29 puntos), útil para diseñar estrategias de ajuste multilingüe con datos escasos.
- Generación de respuestas numéricas en `min` para problemas de matemáticas básicas: el modelo puede usarse en pipelines de evaluación con decodificación determinista (temperatura 0.0) para obtener respuestas numéricas comparables con el scorer `numeric_match_locale`.
- Reproducción de experimentos: el linaje documentado (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`) permite replicar el entrenamiento y la evaluación en un entorno de investigación.
- Punto de partida para ajustes adicionales: al ser un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, puede combinarse o continuarse con otros adaptadores en estudios de composición de LoRA.
- Análisis de calibración y confianza: los intervalos de Wilson al 95 % publicados permiten comparar la estabilidad de la mejora entre semillas y configuraciones del estudio.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0.7672 [0.744, 0.789] | 1319 | 0.7908 | -2.35 | `sanggusti/gsm8k-en@7b1298ef` |
| min | KTO nativo | 0.3404 [0.315, 0.366] | 1319 | 0.2775 | +6.29 | `sanggusti/gsm8k-min@d468efb6` |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura 0.0 y `max_tokens` 2048. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 3,9 GB y el recuento de parámetros no está verificado, por lo que no se puede inferir con fiabilidad.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo declara `transformers` y `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8` | No disponible (adaptador LoRA sobre Qwen3.5-2B) | No disponible | 0.3404 en `min`, 0.7672 en `en` | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible en la información | No disponible | 0.2775 en `min`, 0.7908 en `en` | No disponible en la información | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`) | No disponible | No disponible | No disponible | MIT (según la serie) | No disponible en la información |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo base es un LLM y hereda ese riesgo.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: el adaptador está entrenado para `min` y provoca una regresión de -2,35 puntos en inglés; el comportamiento en otros idiomas no se ha medido.
- Restricciones de licencia: licencia MIT, que permite uso comercial, aunque el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse por separado.
- Caveat para producción: el tamaño del repo (3,9 GB) y la ausencia de cuantizaciones documentadas dificultan el despliegue en entornos con recursos limitados; además, el recuento de parámetros no está verificado.
- Cobertura de datos limitada: solo 329 filas de entrenamiento con cobertura 0.329, lo que restringe la generalización.
- Evaluación con un único scorer (`numeric_match_locale`) y decodificación determinista (temperatura 0.0); no se reportan métricas de calidad textual ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
