# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r6` es un checkpoint de ajuste fino publicado por el usuario `sanggusti`, derivado del modelo base `Qwen/Qwen3.5-2B` mediante un estudio de ajuste por preferencias nativo (denominado `s01c_language_medium`, semilla 66). El modelo está orientado a la resolución de problemas matemáticos de primaria (GSM8K) en idioma sundanés (`su`), un idioma de bajos recursos dentro de las lenguas de Indonesia.

El método de entrenamiento empleado es DiscOpop, una combinación de DPO con una pérdida de SFT adicional sobre la respuesta elegida. Se entrenó sobre el conjunto `sanggusti/gsm8k-su-rft-pairs` (345 filas) con adaptadores LoRA de rango 16 sobre todos los módulos lineales. Se trata de un artefacto de investigación, no de un modelo de producción.

Su relevancia radica en que documenta una mejora medible en la tarea nativa (sundanés) de +1,97 puntos de precisión respecto al modelo base, con una degradación mínima en inglés (-0,45 puntos), lo que ilustra el compromiso entre especialización lingüística y regresión en el idioma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre `Qwen/Qwen3.5-2B` (arquitectura del base: no disponible en detalle) |
| Parametros totales | 2B (según el modelo base `Qwen/Qwen3.5-2B`; el recuento del repo figura como no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés); el modelo base soporta multilingüe (no detallado) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA de rango 16 (`lora_alpha` 32, `lora_dropout` 0,05) sobre todos los módulos lineales, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones internas del bloque (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que sugiere una arquitectura base con componentes de atención lineal o híbridos. El entrenamiento se realizó durante 3 épocas con `batch_size` 4, acumulación de gradientes 4, tasa de aprendizaje 5e-06, scheduler coseno con 0,5 ciclos, `warmup_ratio` 0,03 y `weight_decay` 0,0.

El método DiscOpop combina dos pérdidas con pesos iguales (1,0 y 1,0): una pérdida DPO con `beta` 0,1 y un parámetro `discopop_tau` de 0,05, junto con una pérdida SFT sobre la respuesta elegida. El conjunto de datos es `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e...`), con 345 filas y cobertura 0,345. El modelo se entrenó con `train_on_inputs=True` y truncamiento `keep_end`. No se mencionan fases de RLHF adicionales ni datos de visión o audio.

## Capacidades

- Generación de texto y razonamiento matemático de primaria (GSM8K) en sundanés.
- Resolución de problemas numéricos con evaluación mediante `numeric_match_locale`.
- Ajuste por preferencias (DPO + SFT) para alinear respuestas en el idioma objetivo.
- Capacidad conversacional básica (etiqueta `conversational` en los tags).
- Capacidades multilingües heredadas del modelo base (no detalladas en la información disponible).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, configuración `s01c_language_medium`) en estudios sobre DPO y SFT combinados.
- Evaluación de regresión multilingüe: permite medir cuánto degrada el ajuste en sundanés el rendimiento en inglés (delta documentado de -0,45 puntos), útil para diseñar estrategias de mitigación.
- Tutoría matemática en sundanés: el modelo puede resolver problemas aritméticos de primaria en `su`, escenario realista para herramientas educativas locales en Indonesia.
- Generación de conjuntos de datos sintéticos en sundanés: a partir de problemas GSM8K, el modelo puede producir soluciones candidatas para aumentar corpus de entrenamiento en el idioma.
- Línea base para comparativas de métodos de preferencia: al ser un artefacto de investigación con hiperparámetros públicos, se usa como referencia en experimentos de ablación (beta, tau, rango LoRA).
- Prototipado de asistentes conversacionales en sundanés: aunque limitado, el modelo puede integrarse en demos de chat para validar flujos de conversación multi-turno en el idioma.
- Validación de pipelines de evaluación numérica localizada: el scorer `numeric_match_locale` y los datos de evaluación (`sanggusti/gsm8k-su@f1708e79`) permiten reproducir el protocolo de medida.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7862 [0,763, 0,807] | 1319 | 0,7908 | -0,45 |
| su | Nativo DiscOpop, checkpoint | 0,2638 [0,241, 0,288] | 1319 | 0,2441 | +1,97 |

Los intervalos son Wilson al 95 %. La decodificación se realizó con temperatura 0,0 y máximo de 2048 tokens. La referencia base es el modelo base evaluado sobre el mismo split.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros figura como no verificado y no debe inferirse de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y el pipeline `text-generation`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r6` | 2B (base) | No disponible | GSM8K su: 0,2638; en: 0,7862 | MIT | Hugging Face (66 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | GSM8K su: 0,2441; en: 0,7908 | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 2B (base) | No disponible | No disponible | MIT | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como tal y remite a los informes del estudio para conocer su alcance.
- Precisión nativa baja: 0,2638 en GSM8K sundanés, lo que limita su uso en producción sin validación adicional.
- Regresión en inglés: el ajuste reduce la precisión en inglés en 0,45 puntos respecto al base.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 2B ajustado sobre un corpus pequeño (345 filas), el riesgo es relevante y no se ha medido.
- Limitaciones de contexto e idioma: el idioma de entrenamiento es únicamente `su`; el soporte multilingüe depende del base y no está verificado.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias no detalladas aquí.
- Caveat para producción: el recuento de parámetros no está verificado y no se deben inferir requisitos de VRAM a partir del tamaño del repositorio (3,9 GB).

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
