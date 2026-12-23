# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r2` es un checkpoint experimental de ajuste fino por preferencias publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un adaptador LoRA entrenado con el metodo DiscOpop (una combinacion de DPO con una perdida SFT adicional sobre la respuesta elegida) para mejorar el rendimiento en razonamiento matematico en indonesio, un idioma de bajos recursos.

El modelo forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`, semilla 22) y se evalua con el scorer `numeric_match_locale` sobre GSM8K en indonesio e ingles. Su relevancia es principalmente metodologica: sirve como artefacto de investigacion para medir el efecto del ajuste por preferencias en un modelo pequeno (2B) y en un idioma de bajos recursos, con datos y configuracion reproducibles.

El repositorio ocupa 3,9 GB y contiene pesos en formato safetensors compatibles con la libreria transformers. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`), con adaptador LoRA |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se debe inferir tamano de pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length` de 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`); el modelo base Qwen3.5-2B soporta varios idiomas, pero el ajuste se realizo en `id` |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre el modelo base se aplico un ajuste fino con LoRA (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05) sobre todos los modulos lineales, incluyendo proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y modulos `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`.

El metodo de entrenamiento es DiscOpop, que combina una perdida DPO (con `beta` 0,1 y `discopop_tau` 0,05) y una perdida SFT sobre la respuesta elegida, con pesos `[1.0, 1.0]`. Se entreno durante 3 epocas con `learning_rate` 5e-06, `batch_size` 4, `gradient_accumulation_steps` 4, `per_device_batch_size` 1, scheduler coseno con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `weight_decay` 0,0 y `max_grad_norm` 1,0. El dataset de entrenamiento es `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura 0,388. Se uso `train_on_inputs` a True y `truncation_mode` `keep_end`.

## Capacidades

- Generacion de texto conversacional en indonesio, orientada a problemas matematicos de tipo GSM8K.
- Razonamiento aritmetico de varios pasos sobre enunciados en indonesio.
- Ajuste por preferencias para alinear las respuestas con pares elegido/rechazado del dataset `gsm8k-id-rft-pairs`.
- Capacidad de regresion en ingles: el checkpoint mantiene el rendimiento en GSM8K en ingles (0,7976 de precision), lo que sugiere que el ajuste en indonesio no degrada gravemente la capacidad en ingles.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo base Qwen3.5-2B es multilingue, pero la evaluacion y el ajuste se centran en indonesio e ingles.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint permite reproducir el estudio `s01c_language_medium` y comparar DiscOpop frente a otros metodos de alineacion sobre el mismo modelo base y dataset.
- Evaluacion de razonamiento matematico en indonesio: sirve para medir la precision en GSM8K en indonesio (0,6725 en el checkpoint frente a 0,6619 del base) y analizar la ganancia de +1,06 puntos.
- Analisis de regresion multilingue: al incluir evaluacion en ingles (0,7976 frente a 0,7908 del base), permite estudiar si el ajuste en un idioma de bajos recursos degrada o mejora el rendimiento en otro idioma.
- Experimentos de reproducibilidad: los hiperparametros, revisiones de dataset y semilla estan documentados, lo que facilita replicar el entrenamiento y auditar resultados.
- Prototipado de tutoria matematica en indonesio: el modelo puede generar explicaciones paso a paso de problemas aritmeticos en indonesio, aunque su uso en produccion requiere validacion adicional.
- Comparacion de metodos de preferencia: el checkpoint puede usarse como linea base en estudios que comparen DPO puro, SFT y combinaciones como DiscOpop sobre modelos de 2B.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo de 2048 tokens e intervalos de confianza Wilson al 95%. La referencia base es el modelo base evaluado en el mismo split.

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7976 [0,775, 0,818] | 1319 | 0,7908 | +0,68 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DiscOpop nativo | 0,6725 [0,647, 0,697] | 1319 | 0,6619 | +1,06 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del Hub no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real del modelo base Qwen3.5-2B y del adaptador.
- Opciones de despliegue: el modelo es compatible con transformers y safetensors, y el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria. El modelo es un checkpoint de investigacion sobre Qwen/Qwen3.5-2B con ajuste LoRA DiscOpop; la referencia directa es el propio modelo base Qwen/Qwen3.5-2B, frente al que se reportan las deltas de +0,68 en ingles y +1,06 en indonesio. No se han publicado comparaciones con otros modelos de 2B ni con otros metodos de alineacion en la informacion disponible.

| Modelo | Parametros | Contexto | GSM8K id | GSM8K en | Licencia |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r2 | no disponible | no disponible | 0,6725 | 0,7976 | MIT |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0,6619 | 0,7908 | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion de alucinacion; el modelo es de 2B parametros y esta ajustado para tareas aritmeticas, por lo que no se recomienda su uso sin validacion en dominios abiertos.
- Limitaciones de contexto o idioma: el ajuste se realizo en indonesio con `max_length` 3072; no se documenta la longitud de contexto efectiva del modelo base ni el comportamiento fuera de indonesio e ingles.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero al ser un artefacto de investigacion conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B.
- Caveats para produccion: no se han publicado datos de latencia, throughput, cuantizacion ni despliegue; el recuento de parametros del Hub no esta verificado; el dataset de entrenamiento tiene solo 388 filas, lo que limita la generalizacion.
- El modelo se entreno con `train_on_inputs` a True y truncamiento `keep_end`, lo que puede afectar al comportamiento en secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
