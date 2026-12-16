# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo para lenguas con pocos recursos (serie `s01c_language_medium`). El entrenamiento se realizó con LoRA sobre el conjunto de datos `sanggusti/gsm8k-su-rft-pairs` (345 filas), orientado a mejorar el rendimiento en tareas aritméticas de GSM8K en idioma sundanés (`su`).

El modelo resuelve un problema concreto de investigación: evaluar si el ajuste de preferencias con datos nativos de una lengua de bajos recursos mejora la precisión en esa lengua sin degradar el rendimiento en inglés. Según la evaluación del autor, el checkpoint mejora la precisión en sundanés en +5,08 puntos (0,2949 frente a 0,2441 del base) y mantiene una ligera mejora en inglés (+1,74 puntos, 0,8082 frente a 0,7908).

Es relevante como artefacto de investigación reproducible: incluye hiperparámetros completos, revisiones fijadas de los datasets y datos de evaluación con intervalos de confianza de Wilson. No obstante, se trata de un checkpoint de investigación con 67 descargas y sin licencia explícita en la ficha de Hugging Face (aunque la model card declara MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); ajuste fino con LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (el recuento de parámetros de la ficha de HF no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT (según la model card); no disponible en los metadatos de la ficha de HF |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, y se ajusta mediante DPO (Direct Preference Optimization) con función de pérdida sigmoide, usando LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 5e-6, scheduler coseno con warmup del 3 %, beta de DPO 0,1, batch efectivo de 16 (batch 4 con acumulación de gradientes 4), `max_length` de 3072 y truncamiento `keep_end`. La semilla fue 88.

Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura de 0,345. El ajuste se hizo con `train_on_inputs=True`. La evaluación usa el scorer `numeric_match_locale` con temperatura de decodificación 0,0 y máximo de 2048 tokens, y compara el checkpoint contra el modelo base fijado en el mismo split.

## Capacidades

- Generación de texto en sundanés e inglés, orientada a resolución de problemas aritméticos de tipo GSM8K.
- Razonamiento matemático de varios pasos (el entrenamiento se basa en pares de preferencia derivados de GSM8K).
- Capacidad multilingüe limitada: el ajuste se centró en `su`, con evaluación de regresión en `en`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible en estudios sobre DPO con datos nativos en sundanés, gracias a los hiperparámetros y revisiones de dataset documentados.
- Evaluación de regresión multilingüe: permite medir si el ajuste en una lengua de bajos recursos degrada el rendimiento en inglés, usando el split `sanggusti/gsm8k-en@7b1298ef` con 1319 ejemplos.
- Resolución de problemas aritméticos en sundanés: el modelo puede usarse para generar soluciones paso a paso a problemas de GSM8K traducidos al sundanés, aunque con precisión moderada (0,2949).
- Generación de datos sintéticos de entrenamiento: al estar ajustado con preferencias, puede emplearse para muestrear respuestas candidatas que alimenten pipelines de RFT o DPO posteriores en sundanés.
- Reproducción de experimentos: el linaje documentado (configuración de serie, revisiones de datos, exportaciones de evaluación) permite replicar el entrenamiento en entornos de investigación.
- Línea base para comparativas de métodos de preferencia: el checkpoint DPO sigmoide puede compararse con otros métodos (por ejemplo, DPO estándar u ORPO) en la misma serie `s01c_language_medium`.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO sigmoide nativo | 0,2949 [0,271; 0,320] | 1319 | 0,2441 | +5,08 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real del modelo base Qwen3.5-2B y de la cuantización elegida, dato no documentado.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8 | No disponible | No disponible | su: 0,2949; en: 0,8082 | MIT (model card) | Hugging Face, 67 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible en la información | No disponible | su: 0,2441; en: 0,7908 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (por ejemplo, otros modelos ajustados para GSM8K en sundanés).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer el alcance.
- Precisión baja en sundanés: 0,2949 de exactitud en GSM8K-su, insuficiente para uso en producción sin validación adicional.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas aritméticas el riesgo de razonamiento incorrecto es relevante dado el rendimiento observado.
- Limitaciones de idioma: el ajuste se centró en `su`; el soporte para otros idiomas no está documentado más allá de la evaluación de regresión en inglés.
- Restricciones de licencia: la model card declara MIT, pero la ficha de Hugging Face no muestra licencia; conviene verificar antes de uso comercial.
- Datos de entrenamiento reducidos: 345 filas con cobertura de 0,345, lo que limita la generalización.
- No se documentan requisitos de hardware ni cuantizaciones soportadas, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
