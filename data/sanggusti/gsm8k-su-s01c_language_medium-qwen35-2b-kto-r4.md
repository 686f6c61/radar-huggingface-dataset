# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un experimento de investigación dentro de un estudio denominado `s01c_language_medium`, centrado en el ajuste nativo de preferencias para un idioma de bajos recursos (`su`, identificado en la model card como indonesian-languages). El método empleado es KTO (Kahneman-Tversky Optimisation) aplicado mediante LoRA sobre el modelo base.

El modelo resuelve un problema acotado: mejorar el rendimiento aritmético en el conjunto GSM8K traducido al idioma `su` sin degradar el rendimiento en inglés. Según la evaluación reportada por el autor, el checkpoint eleva la precisión en `su` de 0,2441 a 0,3093 (+6,52 puntos) manteniendo prácticamente intacta la precisión en inglés (0,7930 frente a 0,7908 del base, +0,23 puntos). Es relevante como artefacto reproducible de investigación sobre preferencia y multilingüismo de bajos recursos, no como modelo listo para producción.

El repositorio ocupa 3,9 GB y se distribuye en formato `safetensors` bajo la librería `transformers`, con licencia MIT declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia `qwen3_5_text`), ajuste LoRA sobre el base |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; `max_length` de entrenamiento: 3072 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `su` (idioma objetivo de entrenamiento); inglés como referencia de regresión |
| Licencia | MIT (según model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`all-linear`), incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de las capas recurrentes/lineales del backbone (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que indica que el base incorpora componentes de atención lineal junto con atención estándar. El método de optimización es KTO con `beta=0.1` y `loss_type=kto`.

El entrenamiento usa el dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0…`), con 345 filas y cobertura 0,345. Hiperparámetros destacados: `learning_rate=5e-06`, `n_epochs=3`, `batch_size=4`, `gradient_accumulation_steps=2`, `per_device_batch_size=2`, `max_length=3072`, `warmup_ratio=0.03`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True`, semilla 44. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y `max_tokens=2048`, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generación de texto y resolución de problemas aritméticos de tipo GSM8K en el idioma `su`.
- Razonamiento matemático de varios pasos (el dataset de entrenamiento son pares RFT de GSM8K).
- Mantenimiento de capacidades en inglés, verificado mediante evaluación de regresión.
- Ajuste por preferencias (KTO) para alinear respuestas en el idioma objetivo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingües más allá de `su` e inglés: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 44, hiperparámetros y dataset fijados por revisión) para estudiar el efecto de KTO frente a otros métodos como DPO o SFT en el idioma `su`.
- Evaluación de regresión multilingüe: al incluir métricas en inglés y en `su` con intervalos de confianza Wilson, permite medir el compromiso entre mejora en el idioma objetivo y degradación en el idioma dominante del modelo base.
- Generación de datos sintéticos de razonamiento matemático en `su`: el modelo puede producir cadenas de razonamiento para problemas aritméticos que después se filtran con el scorer `numeric_match_locale` para construir nuevos pares de entrenamiento.
- Estudio de transferencia de conocimiento desde inglés hacia `su`: con 345 filas de entrenamiento y una mejora de +6,52 puntos en `su`, es un caso de referencia para analizar cuánto conocimiento aritmético se transfiere con pocos ejemplos.
- Reproducción de experimentos de alineación: los hiperparámetros LoRA y KTO están documentados de forma completa, lo que permite replicar el ajuste sobre el mismo base y dataset.
- Análisis de calibración y formato de respuesta numérica: el scorer `numeric_match_locale` y la decodificación a temperatura 0,0 hacen del checkpoint un banco de pruebas para estudiar el formato de salida numérica en contextos localizados.
- Validación de pipelines de evaluación con `transformers`: el repositorio se carga con la librería estándar y puede integrarse en scripts de evaluación automatizada con `max_tokens=2048`.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint KTO nativo | 0,3093 [0,285; 0,335] | 1319 | 0,2441 | +6,52 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son Wilson al 95 %; el delta está expresado en puntos de precisión respecto al base fijado evaluado sobre el mismo split. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros del Hub no está verificado y no debe inferirse el tamaño de los pesos a partir de él; el tamaño del repositorio (3,9 GB) incluye el checkpoint y no permite derivar con fiabilidad la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio declara `library_name: transformers` y formato `safetensors`, por lo que la carga estándar es mediante `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4` | no disponible | no disponible (entrenamiento con `max_length=3072`) | 0,3093 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | no disponible | no disponible | 0,2441 | no disponible | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos verificables en la información proporcionada es frente al modelo base `Qwen/Qwen3.5-2B`, que obtiene 0,2441 en `su` y 0,7908 en `en` sobre los mismos splits. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Precisión baja en el idioma objetivo: 0,3093 en GSM8K `su` implica que aproximadamente siete de cada diez problemas se resuelven de forma incorrecta.
- Dataset de entrenamiento muy pequeño: 345 filas con cobertura 0,345, lo que limita la generalización más allá de la distribución de GSM8K traducido.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; al ser un ajuste sobre un modelo de 2B, el riesgo no está cuantificado.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: solo se documenta evaluación en `su` e inglés; el comportamiento en otros idiomas no está medido. La longitud de contexto efectiva del modelo no está especificada.
- Restricciones de licencia: la model card declara MIT, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no está indicada en la información disponible y debe verificarse antes de cualquier uso comercial.
- Recuento de parámetros sin verificar: el Hub advierte explícitamente de que no se infiera el tamaño de los pesos ni la VRAM a partir del recuento de parámetros.
- Licencia e idiomas del Hub sin metadatos: el campo de licencia y los idiomas aparecen como no disponibles en los metadatos del repositorio, aunque la model card declare MIT y `su`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
