# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

El modelo `sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino con LoRA y SFT (RFT-SFT) derivado de `Qwen/Qwen3.5-2B`, entrenado por el usuario sanggusti como parte de un estudio de preference tuning nativo sobre el idioma su (sundanes). El objetivo es mejorar el rendimiento del modelo base en tareas aritmeticas (GSM8K) planteadas en sundanes, un idioma de bajos recursos dentro de los idiomas de Indonesia.

El checkpoint se entrenó sobre el dataset `sanggusti/gsm8k-su-rft` (390 filas, revisión fijada) durante 3 epocas con LoRA de rango 16 y alpha 32 sobre todos los modulos lineales, y se evalua frente al modelo base anclado en los splits en inglés y en sundanes. En la evaluacion principal en sundanes alcanza una exactitud de 0.2904 (IC Wilson 95 % [0.267, 0.315]), una mejora de +4,62 puntos sobre el base, con una perdida de -1,21 puntos en inglés (0.7786 frente a 0.7908), lo que indica una transferencia limitada pero medible con un olvido controlado.

Es relevante ahora porque documenta, con intervalos de confianza y condiciones de evaluacion reproducibles (temperatura 0.0, max tokens 2048), el efecto de aplicar SFT-LoRA sobre un idioma de bajos recursos dentro de un estudio comparativo con re-instanciaciones (`pro1`), donde la mejora sube a +6,90 puntos. El repositorio ocupa 3.9 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); checkpoints en transformers |
| Parametros totales | no disponible (modelo base `Qwen/Qwen3.5-2B`; sin recuento verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sundanes (`su`), con datos de evaluacion en inglés (`en`) para control de olvido |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen3.5-2B` mediante un adaptador LoRA entrenado y publicado como checkpoint de transformers. La configuracion de LoRA es r=16, alpha=32, dropout=0.05 y modulos objetivo `all-linear`, aplicados sobre `up_proj`, `in_proj_z`, `o_proj`, `gate_proj`, `out_proj`, `in_proj_qkv`, `in_proj_b`, `down_proj`, `k_proj`, `q_proj`, `in_proj_a` y `v_proj`. El entrenamiento usa RFT-SFT con batch_size 4, learning rate 2e-4, 3 epocas, scheduler coseno con `scheduler_num_cycles` 0.5, warmup_ratio 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0 y `train_on_inputs` activado; la semilla fue 33.

Los datos consisten exclusivamente en 390 filas de `sanggusti/gsm8k-su-rft` (revision `aea949aa550a4a515552406caf98c40807848b02`), lo que fija en 390 el numero de ejemplos vistos por epoca. No hay informacion sobre composicion adicional del dataset, numero total de tokens ni uso de RLHF o DPO. La evaluacion se realiza con el scorer `numeric_match_locale` a temperatura 0.0 y 2048 tokens maximos, con intervalos de Wilson al 95 % y comparacion contra el base anclado sobre el mismo split.

## Capacidades

- Generacion de texto conversacional mediante el pipeline `text-generation` y la libreria transformers.
- Resolucion de problemas aritmeticos de tipo GSM8K en sundanes, con evaluacion numerica por coincidencia exacta localizada (`numeric_match_locale`).
- Inferencia determinista a temperatura 0.0 para evaluacion reproducible.
- Compatible con `endpoints_compatible`, segun los tags del repositorio.
- Capacidades multilingues derivadas del base: se mide rendimiento en ingles como control de olvido.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion sobre idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible frente al base y a la re-instanciacion `pro1` para medir el efecto del SFT-LoRA en sundanes, con IC Wilson y delta de exactitud ya calculados.
- Clasificacion academica de problemas aritmeticos en sundanes: el modelo puede resolver problemas GSM8K traducidos y devolver una respuesta numerica evaluable con `numeric_match_locale`, util en estudios de localizacion de matematicas.
- Prototipado de tutoria matematica elemental en sundanes: con 2B parametros y respuesta determinista, permite integrar explicaciones paso a paso en demos educativas antes de invertir en modelos mayores.
- Pruebas de regresion de olvido linguistico: el par de evaluaciones en `en` y `su` permite monitorizar en pipelines de investigacion cuanto rendimiento en ingles se pierde al adaptar al sundanes.
- Control de calidad de datasets de preferencia/SFT: al re-entrenar con distintas semillas o configuraciones se puede medir la varianza de la mejora observada en `su` (0.2441 base a 0.2904 final).
- Experimentos de aoR inferior coste: al ser un adaptador LoRA sobre 2B, se puede desplegar en entornos de desarrollo con GPU modestas para generar respuestas de referencia en sundanes dentro de pipelines de destilacion.
- Generacion de datos sinteticos de aritmetica en sundanes para ampliar datasets de entrenamiento de otros modelos, dado que el checkpoint es de licencia MIT.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, n=1319 en todos los casos. Los intervalos son Wilson al 95 %; el delta se expresa en puntos de exactitud respecto al base anclado.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Control de regresion en ingles (olvido) | 0.7786 [0.755, 0.800] | 1319 | 0.7908 | -1.21 |
| su | Nativo (idioma de entrenamiento y evaluacion coincide) | 0.2904 [0.267, 0.315] | 1319 | 0.2441 | +4.62 |
| su (pro1) | Nativo sobre la re-instanciacion pro1 | 0.2790 [0.255, 0.304] | 1319 | 0.2100 | +6.90 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 3.9 GB y el modelo base es `Qwen/Qwen3.5-2B`, por lo que la inferencia en precision completa o bf16 queda en un orden de magnitud de varios GB; debe comprobarse con los pesos reales antes de planificar despliegue.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el tamano del repo (3.9 GB) sugiere que puede encajar en GPU de consumo con memoria suficiente, pero no se especifica una configuracion concreta.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sundanes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3 (este) | no disponible (base 2B) | no disponible | 0.2904 exactitud en su (n=1319) | MIT | Hugging Face, 137 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | no disponible | 0.2441 exactitud en su (n=1319) | no disponible | Hugging Face |
| Re-instanciacion su-pro1 del base | no disponible | no disponible | 0.2100 exactitud de referencia en su-pro1 | no disponible | Box `sanggusti/gsm8k-su-pro1` |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que debe consultarse el informe del estudio para entender su alcance.
- Exactitud absoluta baja en sundanes: 0.2904 con IC 95 % [0.267, 0.315], lejos de uso en produccion sin verificacion humana.
- Olvido en ingles: -1,21 puntos de exactitud en el control de regresion (`0.7908` a `0.7786`).
- Dependencia de la instancia de evaluacion: los resultados varian entre la version nativa y `pro1` (0.2790 frente a 0.2904), por lo que la comparacion con otros modelos exige el mismo split y scorer.
- Volumen de datos reducido: solo 390 filas, lo que limita la generalizacion a dominios externos a GSM8K.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; al ser un modelo de 2B ajustado para aritmetica, existe riesgo de respuestas plausibles pero incorrectas.
- Limitaciones de contexto e idioma: no se especifica longitud de contexto ni cobertura multilingue completa; solo se reportan datos de `su` y `en`.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el autor no detalla condiciones adicionales.
- Riesgo para produccion: checkpoint sin validacion fuera del entorno del estudio, con evaluacion limitada a un unico benchmark y sin pruebas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
