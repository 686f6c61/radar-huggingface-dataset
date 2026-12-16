# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 66). El objetivo declarado es mejorar el rendimiento en tareas de razonamiento aritmético (GSM8K) en idioma sundanés (`su`), un idioma de bajos recursos dentro de la familia de lenguas indonesias, utilizando el método RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre un conjunto de datos de 390 filas.

El modelo se presenta como un artefacto de investigación, no como un modelo listo para producción. La evaluación muestra una mejora modesta en sundanés (+2,73 puntos de precisión sobre la base) a costa de una ligera regresión en inglés (-1,74 puntos), lo que ilustra el equilibrio típico entre especialización lingüística y olvido catastrófico en ajustes finos de bajo presupuesto de datos.

Su relevancia radica en documentar de forma reproducible (con revisiones de datasets fijadas, hiperparámetros completos y métricas con intervalos de confianza) cómo el ajuste fino con LoRA sobre un modelo de 2B parámetros puede desplazar el comportamiento multilingüe hacia un idioma de bajos recursos, un área de interés creciente para investigadores que trabajan en equidad lingüística y adaptación de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el tag `qwen3_5_text` del repo) |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Sundanés (`su`) como idioma de entrenamiento; inglés evaluado como control de regresión |
| Licencia | MIT (según la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales, incluyendo módulos específicos de la arquitectura Qwen3.5 como `in_proj_z`, `in_proj_b`, `in_proj_a`, `in_proj_qkv` y `out_proj`, además de las proyecciones estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó durante 3 épocas con `batch_size=4`, tasa de aprendizaje 2e-4, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0` y `weight_decay=0.0`, con `train_on_inputs=True`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y una cobertura del 0,390. El método se denomina RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning), una técnica en la que primero se generan y filtran soluciones correctas del propio modelo base y después se ajusta sobre ellas. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto y razonamiento aritmético en sundanés, con mejora medida en GSM8K (`su`: 0,2714 frente a 0,2441 de la base).
- Razonamiento matemático de nivel escolar (GSM8K) en inglés, con rendimiento de 0,7733 (ligeramente inferior a la base, 0,7908).
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, aunque el ajuste se centra en `su`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- El checkpoint está pensado para evaluación con decodificación greedy (`temperature=0.0`) y `max_tokens=2048`.

## Casos de uso

- Investigación en adaptación lingüística de modelos pequeños: el checkpoint sirve como punto de comparación reproducible para estudiar cómo el ajuste fino con LoRA sobre 390 ejemplos afecta al rendimiento en un idioma de bajos recursos y al olvido en inglés.
- Evaluación de técnicas RFT-SFT: permite replicar el pipeline de Rejection Fine-Tuning y medir su efecto frente a SFT puro en tareas de razonamiento aritmético.
- Benchmarking de equidad lingüística: útil para cuantificar la brecha de rendimiento entre inglés (0,7733) y sundanés (0,2714) en modelos de 2B parámetros.
- Estudio de olvido catastrófico: la regresión de -1,74 puntos en inglés sirve como caso de análisis para diseñar estrategias de mitigación (mezcla de datos, regularización, etc.).
- Docencia y formación: ejemplo didáctico de model card completa con hiperparámetros, revisiones de datasets fijadas y métricas con intervalos de Wilson.
- Prototipado de asistentes educativos en sundanés: uso exploratorio para resolver problemas matemáticos escolares, siempre con supervisión humana dada la precisión del 27 %.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, decodificación a temperatura 0,0 y `max_tokens=2048`. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7733 [0,750, 0,795] | 1319 | 0,7908 | -1,74 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2714 [0,248, 0,296] | 1319 | 0,2441 | +2,73 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la reinstanciación pro1 | 0,2563 [0,233, 0,280] | 1319 | 0,2100 | +4,62 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo declara la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6` | No disponible (base Qwen3.5-2B) | No disponible | su: 0,2714; en: 0,7733 | MIT | Hugging Face (62 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre) | No disponible | su: 0,2441; en: 0,7908 | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de ajuste fino en sundanés para GSM8K.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precisión baja en sundanés: 0,2714 implica que aproximadamente 7 de cada 10 problemas no se resuelven correctamente; no es apto para uso en producción sin supervisión.
- Olvido en inglés: la regresión de -1,74 puntos en GSM8K inglés indica pérdida de capacidad en el idioma original.
- Datos de entrenamiento muy reducidos: 390 filas, lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Sesgos conocidos: no documentados, pero heredados del modelo base Qwen3.5-2B y del dataset GSM8K.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia del repositorio figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas soportados: solo se documenta `su` como idioma de entrenamiento y `en` como control; no hay evidencia de soporte para otros idiomas.
- No se documentan cuantizaciones publicadas ni requisitos de hardware, lo que dificulta el despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (su pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
