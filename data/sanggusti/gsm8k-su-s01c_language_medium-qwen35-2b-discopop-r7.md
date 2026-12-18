# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r7` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`), en el que se aplica el método DiscOpop —una combinación de DPO con una pérdida de SFT sobre la respuesta elegida— con semilla 77 y un adaptador LoRA. El objetivo es mejorar el razonamiento aritmético en tareas de tipo GSM8K para el idioma `su` (sondanés), un recurso lingüístico de bajos recursos.

El modelo se presenta como un artefacto de investigación, no como un producto listo para producción. El entrenamiento se realizó sobre el conjunto `sanggusti/gsm8k-su-rft-pairs` (345 filas) y se evaluó con el scorer `numeric_match_locale` sobre 1319 ejemplos en inglés y 1319 en `su`. Los deltas de precisión frente al base son pequeños (+0,30 puntos en inglés y +0,23 en `su`), lo que indica un ajuste conservador.

Su relevancia radica en documentar de forma reproducible una metodología de alineamiento para lenguas de bajos recursos sobre un modelo compacto de 2B, con hiperparámetros, revisiones de datos y particiones de evaluación fijadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante de texto `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sondanés) declarado en la model card; evaluación también en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con variante de texto (`qwen3_5_text`). El ajuste se realiza mediante LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a todos los módulos lineales (`all-linear`), incluyendo las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que sugiere componentes de atención lineal o híbrida en la arquitectura base. El método de alineamiento es DiscOpop, que combina una pérdida DPO (beta 0,1, tau 0,05) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0.

El entrenamiento usó el dataset `sanggusti/gsm8k-su-rft-pairs` en su revisión `3dd765e0` (345 filas, cobertura 0,345), durante 3 épocas, con learning rate 5e-06, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, batch efectivo de 16 (batch 4 × acumulación 4 × 1 por dispositivo), `max_length` 3072, truncación `keep_end` y `train_on_inputs` activado. La evaluación se realizó con temperatura 0,0, `max_tokens` 2048 y scorer `numeric_match_locale`, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en formato de chat (etiqueta `conversational`).
- Razonamiento aritmético de tipo GSM8K, con evaluación numérica mediante `numeric_match_locale`.
- Capacidad multilingüe limitada al par `su` (sondanés) e inglés, según los conjuntos de evaluación disponibles.
- Ajuste por preferencias (DPO + SFT sobre la respuesta elegida) orientado a mejorar la calidad de las respuestas en tareas de matemáticas.
- Compatibilidad con `transformers` y endpoints compatibles (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en alineamiento de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar métodos de preferencia (DPO, DiscOpop) sobre el mismo modelo base y el mismo dataset.
- Evaluación de razonamiento aritmético en sondanés: permite medir la precisión en GSM8K-`su` frente al base y estudiar la transferencia de capacidades matemáticas a una lengua con pocos datos.
- Control de regresión en inglés: al incluir una evaluación paralela en `sanggusti/gsm8k-en`, el modelo se usa para verificar que el ajuste en `su` no degrada el rendimiento en inglés.
- Experimentos de ablación de hiperparámetros: los valores de `beta`, `tau`, rango LoRA y pesos de pérdida están fijados y documentados, lo que facilita reproducir y variar condiciones.
- Prototipado de asistentes conversacionales en sondanés sobre hardware modesto, aprovechando el tamaño de 2B y la licencia MIT.
- Referencia para estudios de escalado de datos: la cobertura de 0,345 y las 345 filas permiten analizar el efecto de la cantidad de datos en el ajuste por preferencias.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7938 [0,771; 0,815] | 1319 | 0,7908 | +0,30 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DiscOpop nativo | 0,2464 [0,224; 0,270] | 1319 | 0,2441 | +0,23 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95 % y el delta se expresa en puntos de precisión respecto al modelo base fijado. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r7` | No disponible (base Qwen3.5-2B) | No disponible | GSM8K en 0,7938; GSM8K su 0,2464 | MIT | Hugging Face, 66 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | GSM8K en 0,7908; GSM8K su 0,2441 | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que es un `research artifact` y remite a los informes del estudio para el alcance.
- Precisión baja en `su`: 0,2464 sobre 1319 ejemplos, lo que limita su uso en producción para tareas matemáticas en sondanés.
- Mejora marginal: los deltas frente al base (+0,30 en inglés y +0,23 en `su`) están dentro o cerca del margen de los intervalos de confianza, por lo que la ganancia práctica es pequeña.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Cobertura de datos reducida: 345 filas con cobertura 0,345, lo que restringe la generalización.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- Idiomas: solo se declara `su` y se evalúa inglés; no hay evidencia de soporte para otros idiomas.
- Recuento de parámetros no verificado: no se debe inferir el tamaño de los pesos ni los requisitos de VRAM a partir del tamaño del repo.
- Longitud de contexto: no disponible; el entrenamiento usó `max_length` 3072, pero no se confirma el contexto máximo de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
