# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 77). El objetivo concreto es mejorar el rendimiento en razonamiento aritmético en el idioma `min` (minangkabau, bahasa Minangkabau), un idioma de bajos recursos, usando pares de preferencia derivados del dataset GSM8K traducido.

El modelo se distribuye como adaptador LoRA fusionado o como checkpoint completo en formato `safetensors` (repo de 3.9 GB), con licencia MIT y pipeline `text-generation`. Su relevancia es metodológica: documenta de forma reproducible cómo el ajuste por preferencias con KTO sobre un modelo pequeño (2B) puede mejorar la precisión en un idioma de bajos recursos (+6,22 puntos en `min`) a costa de una regresión moderada en inglés (-2,27 puntos), lo que lo convierte en un caso de estudio sobre compromisos multilingües en modelos pequeños.

No es un modelo de propósito general listo para producción: la propia model card lo declara "research artifact" y remite a los informes del estudio para conocer su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length` 3072) |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se publican versiones GGUF) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de aproximadamente 2B parámetros con arquitectura transformer decoder-only (el tag `qwen3_5_text` indica que es la variante de texto). Sobre él se aplicó un ajuste fino con LoRA (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05, `lora_trainable_modules` all-linear) cubriendo los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` (módulos de proyección de atención lineal/Gated DeltaNet propios de la arquitectura Qwen3.5).

El método de alineación es KTO (Kahneman-Tversky Optimization), una variante de optimización por preferencias que no requiere pares emparejados, con `beta` 0.1 y `loss_type` kto. Se entrenó durante 3 épocas con `learning_rate` 5e-06, scheduler coseno (`scheduler_num_cycles` 0.5), `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, batch efectivo de 8 (`batch_size` 4 × `gradient_accumulation_steps` 2, con `per_device_batch_size` 2) y `max_length` 3072, con `train_on_inputs` activado.

Los datos provienen de `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0.329. Es decir, el ajuste se realizó sobre un subconjunto pequeño de pares de preferencia generados a partir de GSM8K en minangkabau, lo que explica tanto la mejora específica en esa tarea como el riesgo de sobreajuste y de regresión en otras capacidades.

## Capacidades

- Generación de texto conversacional en minangkabau (`min`) e inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de varios pasos) en `min`, con una precisión medida de 0.3397 sobre 1319 ejemplos.
- Razonamiento aritmético en inglés, con precisión de 0.7680 sobre 1319 ejemplos (ligeramente inferior al base).
- Capacidad multilingüe limitada: la model card solo declara `min` como idioma, aunque el base soporta más idiomas; no hay evaluación de otros.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Formato conversacional (tag `conversational`), apto para plantillas de chat de la familia Qwen.

## Casos de uso

- Investigación sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, configuración `s01c_language_medium`) para medir el efecto de KTO frente a otros métodos (DPO, RFT) sobre el mismo base y dataset.
- Evaluación de compromisos multilingües: permite cuantificar el intercambio entre mejora en `min` (+6,22 puntos) y regresión en inglés (-2,27 puntos) al ajustar un modelo de 2B, útil para diseñar estrategias de alineación que preserven capacidades.
- Educación matemática en minangkabau: el modelo puede resolver problemas verbales sencillos de aritmética en `min` con una precisión cercana al 34 %, adecuado para prototipos de tutores o generadores de ejercicios con revisión humana.
- Generación de datos sintéticos en `min`: al estar ajustado sobre pares de preferencia de GSM8K, puede emplearse para producir borradores de soluciones matemáticas en ese idioma que luego se filtran y validan.
- Estudio de adaptadores LoRA en arquitecturas híbridas: los módulos entrenados incluyen proyecciones de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que lo hace útil para analizar cómo se comporta el ajuste fino en esas capas.
- Línea base para experimentos de destilación o currículo: con 329 filas de entrenamiento y 3 épocas, es un punto de partida barato para probar variaciones de hiperparámetros (beta, r, lr) antes de escalar a modelos mayores.
- Reproducción de pipelines de evaluación: el checkpoint viene acompañado de referencias a exportaciones de evaluación (`logs/<series>/<benchmark>/<lang>/<condition>/`) y a un ledger de experimentos, útil para replicar el flujo completo.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0.0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado sobre el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0.7680 [0.744, 0.790] | 1319 | 0.7908 | -2.27 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint KTO nativo | 0.3397 [0.315, 0.366] | 1319 | 0.2775 | +6.22 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros no está confirmado y no se debe inferir del tamaño del repo (3.9 GB, que incluye el adaptador y artefactos). Como referencia cualitativa, un modelo de la familia Qwen3.5-2B en `safetensors` en precisión nativa (bf16/fp16) ocupa del orden de 4 GB de pesos, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; no se publican requisitos ni versiones cuantizadas.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7` | No disponible (base ~2B) | No disponible | GSM8K `min`: 0.3397; `en`: 0.7680 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | ~2B (familia) | No disponible en esta ficha | GSM8K `min`: 0.2775; `en`: 0.7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`, otras semillas/métodos) | No disponible | No disponible | No disponible | MIT (según este repo) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (ajuste por preferencias en minangkabau sobre modelos de ~2B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente ("Research artifact; see the study reports for scope"). No está validado para uso en producción.
- Regresión en inglés: -2,27 puntos de precisión en GSM8K en inglés respecto al base (0.7680 frente a 0.7908), lo que indica pérdida de capacidades fuera del idioma objetivo.
- Precisión baja en `min`: 0.3397 sobre 1319 ejemplos; dos de cada tres problemas evaluados no se resuelven correctamente.
- Riesgo de alucinación en razonamiento matemático: al ser un ajuste por preferencias sobre un subconjunto pequeño (329 filas, cobertura 0.329), puede generar cadenas de razonamiento plausibles pero incorrectas en problemas fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre GSM8K traducido a `min`, hereda los sesgos y la distribución del dataset original y de la traducción.
- Cobertura idiomática limitada: solo se declara `min`; no hay evaluación de otros idiomas distintos de inglés.
- Sin datos de contexto máximo efectivo, cuantizaciones ni requisitos de hardware publicados, lo que dificulta planificar su despliegue.
- Licencia MIT: permite uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene revisar la licencia del modelo base antes de redistribuir o comercializar.
- Etiquetas `think`: la información disponible no documenta si el modelo emite o interpreta etiquetas think; no se asume soporte de modo de razonamiento explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
