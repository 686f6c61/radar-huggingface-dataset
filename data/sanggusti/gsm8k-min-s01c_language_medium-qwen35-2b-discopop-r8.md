# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

Checkpoint de ajuste fino supervisado y por preferencias sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de «native preference tuning» (configuración s01c_language_medium, semilla 88). El objetivo declarado es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en minangkabau (código de idioma `min`), un idioma de Indonesia con pocos recursos, mediante el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El modelo se distribuye como un adaptador LoRA (rango 16, alpha 32, módulos lineales) entrenado sobre 329 pares de preferencia del dataset sanggusti/gsm8k-min-rft-pairs durante 3 épocas, con una longitud máxima de 3072 tokens. Es un artefacto de investigación orientado a evaluar metodologías de ajuste por preferencias en idiomas de bajos recursos, no un modelo listo para producción.

La relevancia actual radica en que documenta de forma reproducible (revisiones fijadas de datasets, hiperparámetros completos y evaluación con intervalos de confianza de Wilson) un caso concreto de transferencia de capacidades matemáticas a un idioma de bajos recursos, mostrando una mejora de +1,52 puntos en minangkabau sin degradación apreciable en inglés (+0,08 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, según el tag `qwen3_5_text` del repo); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; la longitud máxima de entrenamiento fue de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Minangkabau (`min`) como idioma de entrenamiento; evaluación de regresión en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B con módulos objetivo `all-linear` (down_proj, up_proj, gate_proj, q_proj, k_proj, v_proj, o_proj, out_proj y las proyecciones específicas de Qwen3.5 in_proj_qkv, in_proj_z, in_proj_b, in_proj_a), rango 16, alpha 32 y dropout 0,05. El método de entrenamiento es DiscOpop, que suma una pérdida DPO (beta 0,1, tau 0,05) y una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenó durante 3 épocas con learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, batch efectivo de 16 (batch_size 4, gradient_accumulation_steps 4, per_device_batch_size 1), max_grad_norm 1,0, weight_decay 0,0, truncation_mode `keep_end` y `train_on_inputs=True`.

Los datos de entrenamiento son 329 filas del dataset sanggusti/gsm8k-min-rft-pairs (revisión 1294e188107fd28a43e02ba1e38356f1cab8009e), con una cobertura de 0,329. La evaluación se realizó con el scorer `numeric_match_locale` a temperatura 0,0 y máximo de 2048 tokens generados. No se documenta en la model card el número de tokens de entrenamiento ni la composición completa del dataset más allá del número de filas y la cobertura.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en minangkabau e inglés.
- Ajuste por preferencias (DPO + SFT) para alinear las respuestas con pares elegidos/rechazados.
- Conversación multi-turno (tag `conversational` del repo).
- Soporte de generación con `transformers` y compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe limitada al par minangkabau/inglés evaluado; no se documentan otros idiomas.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, hiperparámetros fijados) para medir el efecto de DiscOpop frente a DPO puro o SFT en minangkabau.
- Evaluación de transferencia lingüística: permite cuantificar si el ajuste en minangkabau degrada el rendimiento en inglés (regresión medida en +0,08 puntos, prácticamente nula) y en qué magnitud mejora el idioma objetivo (+1,52 puntos).
- Generación de soluciones matemáticas en minangkabau: para conjuntos de problemas aritméticos escolares (GSM8K) donde se necesite una respuesta numérica con formato local, con una precisión de referencia del 29,26 %.
- Reproducción de experimentos: los datos de revisión, hiperparámetros y exportaciones de evaluación permiten replicar el entrenamiento y verificar los resultados con el scorer `numeric_match_locale`.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede fusionarse o combinarse con otros adaptadores en estudios de composición de LoRA.
- Docencia y divulgación técnica: ejemplo completo y trazable de un pipeline de preference tuning con evaluación estadística (intervalos de Wilson al 95 %).
- No se recomienda su uso en producción para atención al cliente, generación de código o agentes, dado que no hay evidencia de esas capacidades en la información disponible.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 |
| min | Checkpoint DiscOpop nativo | 0,2926 [0,269; 0,318] | 1319 | 0,2775 | +1,52 |

Datos de evaluación: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-min@d468efb6`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K min | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r8 | No disponible (base Qwen3.5-2B) | No disponible (entrenamiento a 3072) | 0,2926 | 0,7915 | MIT | Hugging Face (74 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (según el nombre del modelo) | No disponible | 0,2775 | 0,7908 | No disponible | Hugging Face |
| Otros checkpoints de la misma serie s01c_language_medium | No disponible | No disponible | No disponible | No disponible | MIT (según este repo) | No disponible |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica «Research artifact; see the study reports for scope». No está validado para producción.
- Precisión baja en el idioma objetivo: 29,26 % en GSM8K minangkabau, insuficiente para aplicaciones reales sin verificación humana.
- Riesgo de alucinación: no se documenta ninguna mitigación; el entrenamiento con 329 filas y 3 épocas puede favorecer el sobreajuste a los pares de preferencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: solo se evalúan minangkabau e inglés; el comportamiento en otros idiomas no está documentado.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que no se detalla en esta ficha.
- El recuento de parámetros del repo no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repo.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni formatos alternativos a safetensors.
- La fecha de creación indicada (2026-12-15) y el modelo base Qwen3.5-2B deben verificarse en la fuente original antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
