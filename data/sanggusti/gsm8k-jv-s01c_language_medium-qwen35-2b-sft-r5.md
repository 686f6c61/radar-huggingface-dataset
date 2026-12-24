# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino tipo LoRA publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un artefacto de investigación enmarcado en un estudio de ajuste con preferencias nativas (configuración de serie `s01c_language_medium`) cuyo objetivo es mejorar el razonamiento matemático en javanés (`jv`), un idioma de bajos recursos, mediante la técnica RFT-SFT (rejection fine-tuning combinado con supervisión) partiendo del conjunto de datos `sanggusti/gsm8k-jv-rft`.

El modelo no es un lanzamiento generalista, sino un experimento controlado de un único idioma y una única tarea (GSM8K en javanés). Su relevancia radica en que documenta de forma pública y reproducible los hiperparámetros, las revisiones exactas de los datasets y un protocolo de evaluación con intervalos de confianza de Wilson, lo que permite estudiar el intercambio entre mejora en un idioma de bajos recursos y olvido catastrófico en inglés.

El resultado principal declarado es una ganancia de +5,69 puntos de exactitud en javanés (de 0,2350 a 0,2919) con una pérdida de solo -0,45 puntos en inglés (de 0,7908 a 0,7862), medidos sobre 1319 ejemplos por condición con decodificación codiciosa (temperatura 0,0) y 2048 tokens máximos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (tag `qwen3_5_text`); no se detalla el número de capas ni de cabezas |
| Parametros totales | 2B (según el modelo base `Qwen/Qwen3.5-2B`); recuento no verificado. Tamaño del repo: 3,9 GB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación usa 2048 tokens máximos de generación) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | Javanés (`jv`) como idioma diana del ajuste; el modelo base Qwen3.5-2B es multilingüe, pero el alcance real no está documentado |
| Licencia | MIT |
| Formato de pesos | safetensors (`transformers`) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | LoRA + RFT-SFT |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), 395 filas |
| Semilla | 55 |
| Pipeline | text-generation |

Hiperparámetros de LoRA declarados: `lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05, módulos entrenables `all-linear` con proyecciones `['gate_proj', 'k_proj', 'in_proj_qkv', 'in_proj_b', 'down_proj', 'in_proj_z', 'q_proj', 'in_proj_a', 'v_proj', 'o_proj', 'up_proj', 'out_proj']`. Entrenamiento: `batch_size` = 4, `learning_rate` = 0,0002, `n_epochs` = 3, scheduler coseno con `scheduler_num_cycles` = 0,5, `warmup_ratio` = 0,03, `weight_decay` = 0,0, `max_grad_norm` = 1,0, `min_lr_ratio` = 0,0, `train_on_inputs` = True.

## Arquitectura y entrenamiento

La arquitectura corresponde a la de `Qwen/Qwen3.5-2B`, un transformer de 2B parámetros con soporte textual; la model card no aporta detalles sobre número de capas, tipo de atención, ventana de contexto original ni composición del corpus de preentrenamiento del modelo base. Los módulos LoRA trabajados incluso incluyen proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que sugiere bloques con proyecciones de entrada separadas típicas de atención/estado lineal en la familia Qwen, aunque la model card no lo explica.

El ajuste se realiza con RFT-SFT (rejection fine-tuning seguido de supervisión de respuestas filtradas) sobre un único dataset de 395 filas y una única semilla (55), con 3 épocas. El conjunto `sanggusti/gsm8k-jv-rft` cubre una fracción de 0,395 indicada como *coverage*. No se documenta el proceso de rechazo, ni si se usó DPO/RLHF, ni el número total de tokens de entrenamiento. La única innovación metodológica destacable es la reproducibilidad: fijado por revisión de dataset, semilla, configuración de scheduler y evaluación con intervalos de Wilson del 95 %. La decodificación en evaluación es codiciosa (temperatura 0,0) con un máximo de 2048 tokens y el scorer `numeric_match_locale`.

## Capacidades

- Generación de texto en javanés y en inglés, heredada del modelo base de 2B parámetros.
- Razonamiento matemático de tipo GSM8K: resolución de problemas aritméticos con respuesta numérica final, evaluada con `numeric_match_locale`.
- Evaluación conversacional (los tags incluyen `conversational` y `text-generation`), orientada a diálogo de un solo turno o de varios según lo permita el formato del dataset de entrenamiento.
- Ajuste específico para un idioma de bajos recursos (`jv`) con formato de entrenamiento supervisado.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso extenso, visión, audio ni modo de pensamiento; tampoco se menciona soporte específico de etiquetas *think*.
- El resto de capacidades multilingües del base existe por herencia, pero no está evaluado ni garantizado por la model card.

## Casos de uso

- Investigación sobre ajuste de modelos pequeños en idiomas de bajos recursos: punto de partida reproducible (semilla 55, revisión de dataset fijada) para replicar el experimento y medir la relación entre cobertura del dataset (0,395) y mejora en exactitud (+5,69 puntos).
- Evaluación de olvido catastrófico: permiten comparar lado a lado los resultados en inglés (0,7862) frente al base (0,7908), útil para diseñar experimentos de balanceo entre idiomas.
- Generación de datos sintéticos en javanés: los razonamientos GSM8K producidos por el modelo pueden filtrarse y servir como material de entrenamiento adicional para subidas posteriores de cobertura.
- Tutoría matemática para hablantes de javanés: dado su dominio de la tarea GSM8K, puede utilizarse como base para asistencia de resolución de problemas aritméticos, con verificación de la respuesta numérica final.
- Punto de partida para experimentos de destilación: el modelo base de 2B parámetros es manejable como teacher o como student en cadenas de cuantización y destilación hacia modelos más pequeños.
- Pruebas de infraestructura de despliegue: al ser un checkpoint de 2B parámetros y 3,9 GB por repositorio, sirve para validar pipelines de `transformers` y endpoints con coste de cómputo bajo.
- Análisis de atribución de errores en evaluación numérica: al usar `numeric_match_locale`, es útil para estudiar fallos de formato y de extracción de respuestas en idiomas con separadores numéricos distintos del inglés.

## Benchmarks y rendimiento

Evaluación declarada por el autor con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048, intervalos de Wilson al 95 % y 1319 ejemplos por condición (`n` = 1319):

| Eval | Condicion | Accuracy | n | Base | Delta | Eval data |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7862 [0,763, 0,807] | 1319 | 0,7908 | -0,45 | `sanggusti/gsm8k-en@675872dd` |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2919 [0,268, 0,317] | 1319 | 0,2350 | +5,69 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativo sobre la reinstanciación pro1 | 0,2654 [0,242, 0,290] | 1319 | 0,2085 | +5,69 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

No se han publicado resultados de MMLU, HumanEval ni de otros benchmarks en la información disponible. Los deltas están calculados sobre el base anclado evaluado en el mismo split.

## Requisitos de hardware

- Tamaño de pesos: repositorio de 3,9 GB en safetensors, coherente con un modelo de 2B parámetros en precisión de entrenamiento (fp16/bf16 ≈ 4 GB). No hay pesos cuantizados publicados en el repositorio.
- VRAM estimada para inferencia: el tamaño de pesos es la única referencia directa disponible; el autor no publica requisitos de VRAM y la estimación por parámetros no debe inferirse del recuento sin verificar.
- GPU recomendadas: no disponible en la información proporcionada. De forma genérica, un modelo de 2B parámetros suele ejecutarse en GPU de consumo, pero esta afirmación no está respaldada por datos del autor.
- Opciones de despliegue: el repositorio es compatible con `transformers` y aparece con el tag `endpoints_compatible`. No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.
- Consumo de memoria en entrenamiento: no disponible; los hiperparámetros LoRA (`lora_r` = 16, `batch_size` = 4) son los únicos indicios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5`) | 2B | No disponible | GSM8K jv: 0,2919; GSM8K en: 0,7862 | MIT | Hugging Face, 98 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | GSM8K jv: 0,2350; GSM8K en: 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la misma serie (`s01c_language_medium`, otras semillas) | 2B | No disponible | No disponibles (la model card referencia la serie, pero no publica sus métricas) | MIT | Hugging Face |
| Modelos comparables de 2B ajustados a javanés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información proporcionada alternativas externas equivalentes para GSM8K en javanés; la comparación significativa es contra el propio base y contra la variante `pro1` de la re-instanciación del conjunto de evaluación (0,2654 frente a 0,2085).

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No debe tratarse como un modelo listo para producción.
- Exactitud absoluta baja en javanés: 0,2919 (IC 95 %: 0,268-0,317) sobre GSM8K, lejos del 0,7862 en inglés; el uso como tutor matemático en producción requeriría verificación externa.
- Datos de entrenamiento muy limitados: 395 filas con cobertura 0,395 y una sola semilla (55), lo que hace sensible el resultado a la varianza del split.
- Riesgo de dependencia del conjunto de evaluación: la diferencia entre la evaluación nativa (0,2919) y la re-instanciación `pro1` (0,2654) muestra sensibilidad al formato exacto de los datos de prueba.
- Olvido ligero pero no nulo en inglés (-0,45 puntos), dentro del intervalo de confianza y por tanto estadísticamente poco concluyente con `n` = 1319.
- Sesgos y alucinaciones: no se documentan análisis de sesgo ni de tasa de alucinación; al ser un ajuste de 3 épocas sobre 395 filas, no hay evidencia de que se hayan mitigado los del modelo base.
- Licencia MIT: permite uso comercial y modificación sin restricciones adicionales, pero el uso de un checkpoint de investigación no garantiza calidad.
- Longitud de contexto y comportamiento multilingüe fuera de `jv` e `en` no verificados.
- No se publican pesos cuantizados, por lo que el despliegue en hardware restringido exige cuantizar por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Referencias internas del estudio (rutas citadas en la model card, sin URL pública): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` sección 3
