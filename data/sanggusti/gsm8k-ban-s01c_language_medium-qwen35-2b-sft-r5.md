# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

El modelo `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r5` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo para lenguas de bajos recursos. Su objetivo es mejorar el razonamiento aritmetico en balines (codigo de idioma `ban`), evaluado sobre el conjunto de datos GSM8K traducido a ese idioma.

El checkpoint se entrena con RFT-SFT (LoRA) sobre el dataset `sanggusti/gsm8k-ban-rft` (418 filas, revision `a9eb6632bc4a022062cccc1dab1c0c42678154cc`), con semilla 55 y configuracion `s01c_language_medium`. Es un artefacto de investigacion orientado a medir el efecto del ajuste fino en un idioma de bajos recursos frente al modelo base, sin pretensiones de uso generalista en produccion.

La relevancia del modelo radica en que documenta de forma reproducible una mejora de +8,34 puntos porcentuales de precision en balines respecto al base (0,2661 frente a 0,1827 sobre 1.319 ejemplos), a costa de una regresion de -2,27 puntos en ingles (0,7680 frente a 0,7908), lo que ilustra el clasico compromiso entre especializacion linguistica y olvido catastrofico en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balines (`ban`); evaluado tambien en ingles (`en`) como control de olvido |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05) aplicado sobre el modelo base `Qwen/Qwen3.5-2B`, con modulos entrenables `all-linear` y `target_modules` que incluyen `gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, `in_proj_qkv`, `in_proj_b`, `in_proj_a` e `in_proj_z`. El entrenamiento usa `batch_size` = 4, `learning_rate` = 0,0002, `n_epochs` = 3, `lr_scheduler_type` = cosine (`scheduler_num_cycles` = 0,5, `warmup_ratio` = 0,03, `min_lr_ratio` = 0,0), `max_grad_norm` = 1,0, `weight_decay` = 0,0 y `train_on_inputs` = True.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-ban-rft` (418 filas, cobertura 0,418), un conjunto de razonamiento aritmetico en balines derivado de GSM8K. El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT) dentro del estudio `s01c_language_medium`. No se dispone de informacion sobre el volumen total de tokens de entrenamiento, la composicion completa del dataset ni sobre el uso de RLHF o DPO en este checkpoint concreto. La evaluacion emplea el scorer `numeric_match_locale` con decodificacion a temperatura 0,0 y `max_tokens` = 2048, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en balines (`ban`) y en menor medida en ingles.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K en balines.
- Ajuste fino especifico para tareas de preferencia nativa en lenguas de bajos recursos.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Capacidad de function calling y tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al balines y al ingles de control; no se documentan otros idiomas.

## Casos de uso

- Investigacion sobre olvido catastrofico en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir cuanto se degrada el rendimiento en ingles (-2,27 puntos) al especializar un modelo de 2B en balines, util para disenar estrategias de mitigacion como mezcla de datos o regularizacion.
- Evaluacion de metodos de preference tuning nativo: el modelo forma parte de la serie `s01c_language_medium` y permite replicar el protocolo RFT-SFT con semilla 55 sobre el dataset `gsm8k-ban-rft`, comparando contra otros checkpoints de la misma serie.
- Tutoria matematica basica en balines: con una precision del 26,61 % en GSM8K-balines, el modelo puede emplearse en entornos educativos experimentales para generar explicaciones paso a paso de problemas aritmeticos elementales, siempre con supervision humana.
- Generacion de datos sinteticos en balines: el modelo puede producir borradores de problemas y soluciones en balines que luego se filtran manualmente para ampliar corpus de entrenamiento de lenguas de bajos recursos.
- Benchmarking de cuantizacion y despliegue en hardware modesto: al derivar de un modelo de 2B, permite probar pipelines de inferencia (transformers, vLLM, llama.cpp) en GPU de consumo y medir latencia y throughput en tareas de razonamiento corto.
- Analisis de sesgos y calidad linguistica: util para estudiar como un ajuste fino con 418 filas afecta a la fluidez y correccion gramatical en balines frente al modelo base, mediante evaluacion cualitativa de muestras generadas.
- Prototipado de asistentes conversacionales en balines: aunque limitado, el modelo puede integrarse en demos de chat para validar la viabilidad de asistentes en esa lengua antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` = 2048, intervalos de Wilson al 95 %; delta en puntos de precision respecto al base):

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2661 [0,243; 0,291] | 1319 | 0,1827 | +8,34 | `sanggusti/gsm8k-ban@cfd6043c` |
| ban (pro1) | nativo sobre la reinstanciacion pro1 | 0,2472 [0,225; 0,271] | 1319 | 0,1676 | +7,96 | `sanggusti/gsm8k-ban-pro1@8a707c5e` |
| en | regresion en ingles (control de olvido) | 0,7680 [0,744; 0,790] | 1319 | 0,7908 | -2,27 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es `Qwen/Qwen3.5-2B` y el repo ocupa 3,9 GB, pero el recuento de parametros no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada; al tratarse de un adaptador sobre un modelo de 2B, es plausible su ejecucion en GPU de consumo, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; no se dispone de mediciones.
- Opciones de despliegue: `transformers` (libreria declarada) y `endpoints_compatible` segun las etiquetas del repo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-ban | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r5` (este) | No disponible (base 2B) | No disponible | 0,2661 (nativo) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,1827 (nativo) | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun este repo) | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (razonamiento aritmetico en balines) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Precision baja en la tarea objetivo: 26,61 % en GSM8K-balines, lo que implica que aproximadamente tres de cada cuatro problemas se resuelven incorrectamente.
- Olvido catastrofico en ingles: la precision en ingles cae 2,27 puntos respecto al base, lo que desaconseja su uso en tareas en ingles sin evaluacion previa.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; en un modelo de 2B ajustado con 418 filas, el riesgo es relevante y debe asumirse.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Cobertura limitada del dataset de entrenamiento: 418 filas con cobertura 0,418, lo que restringe la generalizacion a dominios distintos de GSM8K.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no obstante, el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas ni de entradas extensas.
- Ausencia de datos de cuantizacion y despliegue: no se documentan formatos GGUF ni recetas de cuantizacion, lo que complica el despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Dataset de evaluacion (ban): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion (ban pro1): https://huggingface.co/datasets/sanggusti/gsm8k-ban-pro1
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
