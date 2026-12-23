# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de ajuste fino supervisado con preferencias desarrollado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Se enmarca en un estudio de investigación sobre ajuste con preferencias nativo (serie `s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el javanés (`jv`), y emplea el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El modelo parte de una arquitectura de la familia Qwen 3.5 en su variante de 2.000 millones de parámetros y se adapta mediante LoRA (rango 16, alpha 32, todos los módulos lineales) entrenado durante 3 épocas sobre el conjunto `sanggusti/gsm8k-jv-rft-pairs` (325 filas). Su relevancia es acotada y de carácter investigador: sirve como punto de comparación reproducible dentro de un estudio sobre cómo el ajuste con preferencias afecta al rendimiento en tareas aritméticas (GSM8K) en javanés frente al inglés.

No es un modelo de producción generalista: es un artefacto de investigación con licencia MIT, descargas muy limitadas (79) y sin métricas de rendimiento destacadas más allá de la evaluación numérica incluida en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tipo `qwen3_5_text`); detalles internos no disponibles |
| Parámetros totales | 2B en el modelo base (`Qwen/Qwen3.5-2B`); no se especifica el número exacto de parámetros entrenables del adaptador LoRA |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (la model card solo indica `max_length` de entrenamiento de 3072 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; inglés como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 de tipo texto (`qwen3_5_text`) con 2.000 millones de parámetros. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que abarcan todas las proyecciones lineales de la atención y del MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `down_proj`, `up_proj`, `out_proj`, además de las proyecciones internas `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`).

El método de ajuste es DiscOpop, una variante de preferencia que suma una pérdida DPO (beta 0,1, tau 0,05) y una pérdida SFT sobre la respuesta elegida, con pesos [1,0, 1,0]. Hiperparámetros destacados: learning rate 5e-6, batch efectivo 4 (per_device 1 con acumulación de 4), 3 épocas, scheduler coseno con warmup del 3 %, `max_length` 3072, truncado por el final (`keep_end`) y `train_on_inputs=True`. El conjunto de entrenamiento es `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a...`), con 325 filas y cobertura 0,325.

## Capacidades

- Generación de texto en javanés e inglés, orientada a la resolución de problemas aritméticos de tipo GSM8K.
- Razonamiento numérico de varios pasos (el nombre del checkpoint y el dataset de evaluación lo sitúan en el dominio GSM8K).
- Ajuste con preferencias para alinear respuestas con pares de preferencia en javanés.
- Capacidad multilingüe limitada: el entrenamiento se centra en `jv`, con inglés evaluado como regresión.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre ajuste con preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible dentro de la serie `s01c_language_medium` para medir cómo DPO + SFT afecta al rendimiento en javanés frente al inglés.
- Evaluación de regresión multilingüe: permite cuantificar cuánto degrada (o mejora) el ajuste en `jv` el rendimiento en inglés sobre GSM8K, con una caída observada de -0,23 puntos en `jv` y una mejora de +0,68 en `en`.
- Reproducción de experimentos de preferencia: los hiperparámetros y las revisiones de dataset están fijados en la model card, lo que facilita replicar el entrenamiento y comparar variantes de la serie.
- Estudio de métodos DPO alternativos: DiscOpop (DPO + SFT sobre la respuesta elegida) puede compararse con DPO estándar o SFT puro usando el mismo conjunto de 325 pares.
- Prototipado de asistentes aritméticos en javanés: aunque con precisión baja (23,28 % en `jv`), el modelo puede usarse como base para experimentos de ajuste posterior o para estudiar errores típicos en este dominio.
- Análisis de alineación en modelos pequeños: con 2B parámetros y LoRA de rango 16, es un banco de pruebas económico para estudiar el efecto de la pérdida de preferencia en modelos compactos.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048 e intervalos de confianza Wilson al 95 %.

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 |
| jv | Checkpoint DiscOpop nativo | 0,2328 [0,211; 0,256] | 1319 | 0,2350 | -0,23 |

Datos de evaluación: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-jv@2b92d78b`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,9 GB, lo que da una referencia aproximada del espacio en disco de los pesos en safetensors.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (2B), cabría esperar ejecución en GPU de consumo, pero no se aportan datos específicos.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r1` | 2B (base) | No disponible | GSM8K jv 23,28 %; en 79,76 % | MIT | Hugging Face (79 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | GSM8K jv 23,50 %; en 79,08 % | No disponible en la ficha | Hugging Face |
| Alternativas de 2B para GSM8K en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es con el modelo base `Qwen/Qwen3.5-2B`, sobre el que el checkpoint mejora +0,68 puntos en inglés y pierde -0,23 puntos en javanés. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para delimitar su alcance.
- Precisión baja en javanés: 23,28 % en GSM8K `jv`, ligeramente por debajo del modelo base (23,50 %), lo que indica que el ajuste no mejora el rendimiento en la tarea objetivo.
- Riesgo de alucinación: no se documenta, pero al tratarse de un modelo de 2B con ajuste ligero sobre 325 pares, el riesgo en razonamiento numérico es alto.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: el entrenamiento usa `max_length` 3072; no se especifica la ventana de contexto efectiva del modelo base. El soporte multilingüe se limita a `jv` e inglés según la evaluación.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias no reflejadas en esta ficha.
- Caveat para producción: sin benchmarks adicionales, sin datos de cuantización ni de despliegue, y con métricas pobres en el idioma objetivo, no se recomienda su uso en producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
