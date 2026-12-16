# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

Checkpoint de ajuste fino con KTO (Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de preferencia nativa denominado s01c_language_medium. El objetivo es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en una lengua de bajos recursos identificada como `su` (sundanés), partiendo de un conjunto de 345 pares de preferencia generados mediante RFT.

El modelo se entrenó con LoRA (r=16, alpha=32, todos los módulos lineales) durante 3 épocas, con una longitud máxima de 3072 tokens y una tasa de aprendizaje de 5e-06. La evaluación reportada muestra una mejora de +8,72 puntos porcentuales en GSM8K en `su` (0,3313 frente a 0,2441 del base) y un ligero incremento de +0,83 puntos en inglés (0,7991 frente a 0,7908), lo que sugiere que el ajuste no degrada significativamente el rendimiento en inglés.

Se trata de un artefacto de investigación con 53 descargas y sin likes, orientado a validar metodologías de preference tuning en lenguas de bajos recursos más que a un uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, segun tag `qwen3_5_text`) |
| Parametros totales | 2B (heredados del base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `su` (sundanés) segun la model card; ingles heredado del base |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA usando KTO (Kahneman-Tversky Optimization) como función de pérdida, con `beta=0.1`, `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y todos los módulos lineales como objetivos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El entrenamiento usó `batch_size=4` (2 por dispositivo con acumulación de 2), `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, 3 épocas y semilla 66.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`), con 345 filas y una cobertura de 0,345. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación a temperatura 0,0 y `max_tokens=2048`, con intervalos de confianza de Wilson al 95%. El estudio de preferencia nativa se enmarca en la serie `s01c_language_medium` y se documenta en el ledger de experimentos del autor.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de tipo GSM8K.
- Resolución de problemas aritméticos de varios pasos en lengua `su` y en inglés.
- Capacidad multilingüe limitada: entrenado específicamente para `su` y evaluado también en inglés.
- Ajuste por preferencias que favorece respuestas correctas frente a incorrectas en el dominio matemático.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades heredadas del base Qwen3.5-2B no verificadas en esta ficha.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el modelo sirve como punto de comparación reproducible (semilla 66, hiperparámetros fijados) para medir el efecto de KTO frente a otros métodos en un dominio acotado.
- Evaluación de regresión en inglés tras el ajuste: útil para comprobar que el entrenamiento en `su` no degrada el rendimiento en inglés, dado el delta de +0,83 puntos reportado.
- Experimentos de razonamiento matemático en `su`: base para estudiar la transferencia de capacidades aritméticas desde un modelo entrenado principalmente en inglés hacia una lengua de bajos recursos.
- Generación de líneas base para benchmarks GSM8K localizados: el checkpoint puede usarse como referencia en comparaciones con otros métodos de preference tuning (DPO, ORPO, etc.) sobre el mismo dataset.
- Estudio de cobertura de datos: con 345 filas y cobertura de 0,345, es útil para analizar cómo la cantidad y selección de pares de preferencia afecta la precisión final.
- Prototipado de pipelines de evaluación con `numeric_match_locale` y decodificación determinista (temperatura 0,0), que puede replicarse en otros modelos de la misma serie.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Eval data |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7991 [0,777, 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@7b1298ef` |
| su | KTO nativo | 0,3313 [0,306, 0,357] | 1319 | 0,2441 | +8,72 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95%. El delta se expresa en puntos de precisión respecto al modelo base evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 3,9 GB, lo que sugiere pesos en precisión alta o múltiples ficheros, pero no se confirma el tamaño efectivo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 2B en fp16 requiere aproximadamente 4 GB de VRAM más overhead, pero este dato no está verificado en la ficha.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6 | 2B | 3072 | 0,7991 (en) / 0,3313 (su) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,7908 (en) / 0,2441 (su) | no disponible | Hugging Face |
| Alternativas de 2B para matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Cobertura de datos baja: 345 filas con cobertura de 0,345, lo que limita la generalización fuera del dominio GSM8K y de la lengua `su`.
- Precisión absoluta baja en `su`: 0,3313, lejos de los 0,7991 en inglés, por lo que no es adecuado para producción en tareas matemáticas en sundanés sin verificación humana.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no documentados; el modelo hereda los sesgos del base Qwen/Qwen3.5-2B.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se declara `su`; el soporte multilingüe más allá de inglés no está verificado.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento explícito.
- No se han publicado datos de cuantización ni de despliegue en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
