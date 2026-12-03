# shefowl/SenseNova-Loop-9B-Polish-LoRA

## Resumen

SenseNova-Loop-9B Polish LoRA es un adaptador LoRA (PEFT) que especializa el modelo base SenseNova-Loop-9B, un transformer con bucles de 9.000 millones de parametros desarrollado por SenseNova, para la generacion de texto en polaco. El adaptador corrige el principal defecto del modelo base en este idioma: aunque razona bien, sus respuestas en polaco suenan a traduccion, con errores de casos, concordancia de genero, calcos del ingles y apariciones puntuales de caracteres cirilicos. Tras el ajuste, el modelo conserva el razonamiento del original y mejora la calidad linguistica de la respuesta final.

El adaptador lo publica el usuario shefowl bajo licencia Apache 2.0, entrena solo 80,2 millones de parametros (0,9 % del total del modelo) y se distribuye como `adapter_model.safetensors` en BF16 (306 MiB). Esta pensado para combinarse con el modelo base mediante PEFT y fusionarse con `merge_and_unload()` para inferencia rapida; tambien existen versiones GGUF ya fusionadas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en un repositorio aparte.

Su relevancia es doble: por un lado, demuestra que un ajuste LoRA de rango 32 sobre todas las capas lineales del modelo de lenguaje basta para reducir entre un quinto y dos tercios los errores en polaco segun el juez; por otro, preserva intactas las capacidades del modelo base (torre de vision, embeddings, cabecera de salida y compuertas de bucle no se entrenan), por lo que el resultado sigue siendo un modelo multimodal con razonamiento de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con bucles (looped transformer) SenseNova-Loop-9B |
| Parametros totales | 80,2 M entrenables en el adaptador (0,9 % del modelo base de 9B) |
| Parametros activos | no disponible (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el adaptador; GGUF Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio fusionado |
| Idiomas soportados | polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 306 MiB); GGUF en el repo fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SenseNova-Loop-9B, un transformer con bucles que combina atencion completa y atencion lineal. El LoRA usa rango 32, alpha 64 y dropout 0, y se entrena sobre todas las capas lineales del modelo de lenguaje: `q_proj`, `k_proj`, `v_proj`, `o_proj` (atencion completa), `in_proj_qkv`, `in_proj_z`, `out_proj` (atencion lineal) y `gate_proj`, `up_proj`, `down_proj` (MLP). No se entrenan los embeddings, la cabecera de salida, la torre de vision ni las compuertas del bucle, lo que explica que el adaptador ocupe solo 306 MiB y que las capacidades multimodales del base se mantengan teoricamente intactas.

La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, pero si indica que el conjunto de evaluacion (102 tareas en 13 categorias) no contiene prompts similares a los de entrenamiento. La comparacion con Bielik-11B-v3.2-Instruct aparece etiquetada como "teacher", lo que sugiere destilacion o generacion de datos de entrenamiento a partir de ese modelo, aunque el proceso concreto de RLHF o DPO no se describe. El ajuste se evalua con decodificacion greedy y modo thinking activado.

## Capacidades

- Generacion de texto en polaco con correccion gramatical mejorada: casos, concordancia de genero y reduccion de calcos.
- Razonamiento multi-paso heredado del modelo base mediante modo thinking (etiquetas think).
- Generacion de texto en ingles, con calidad similar a la del modelo base.
- Entrada de imagen: la torre de vision no se entrena, por lo que deberia funcionar como en el base (no probado segun el autor).
- Soporte de plantilla de chat (`apply_chat_template`) con opcion `enable_thinking` para desactivar el razonamiento.
- Capacidades de traduccion EN→PL y PL→EN evaluadas en el conjunto de pruebas.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Redaccion de correos formales e informales en polaco: el adaptador corrige los errores de caso y concordancia tipicos del modelo base, por lo que es adecuado para comunicaciones profesionales y vecinales sin revision posterior exhaustiva.
- Atencion al cliente en polaco: el modelo mantiene el razonamiento del base y produce respuestas mas naturales, util para respuestas multi-turno en centros de soporte.
- Correccion y proofreading de textos en polaco: el conjunto de evaluacion incluye tareas de proofreading y el adaptador reduce errores por cada 100 palabras, lo que lo hace util como primera pasada de revision.
- Traduccion EN→PL y PL→EN: evaluado en ambas direcciones dentro del conjunto de 102 tareas; adecuado para traduccion de documentacion tecnica o marketing con revision humana.
- Generacion de contenido creativo y marketing en polaco: las categorias de escritura creativa y marketing estan cubiertas en la evaluacion, con mejor fluidez que el base.
- Explicaciones y how-tos en polaco: el modo thinking permite respuestas razonadas y el adaptador mejora la naturalidad del texto final, util para documentacion o tutoriales.
- Procesamiento de imagenes con salida en polaco: al conservar la torre de vision, podria usarse para describir o responder preguntas sobre imagenes en polaco, aunque el autor no lo ha probado.

## Benchmarks y rendimiento

Evaluacion sobre 102 tareas en polaco (13 categorias), decodificacion greedy, modelo fusionado en Q8_0 GGUF con llama.cpp. Dos jueces: Mistral Medium y Claude Haiku 5.5.

| Modelo | Errores / 100 palabras (Medium / Haiku) | Fluidez (Medium / Haiku) | Tarea (Medium / Haiku) |
|---|---|---|---|
| SenseNova-Loop-9B (base) | 5,33 / 4,68 | 3,20 / 3,05 | 3,70 / 3,73 |
| SenseNova-Loop-9B Polish LoRA | 4,13 / 1,68 | 3,82 / 4,06 | 3,97 / 3,96 |
| Bielik-11B-v3.2-Instruct (teacher) | 2,95 / 0,64 | 4,35 / 4,71 | 4,65 / 4,48 |

Comparacion pareada contra el base (intervalos bootstrap al 95 %):

| Metrica | Medium | Haiku |
|---|---|---|
| Errores / 100 palabras | −1,20 [−2,08…−0,28] | −3,00 [−3,68…−2,30] |
| Fluidez | +0,63 [+0,39…+0,86] | +1,01 [+0,78…+1,23] |
| Tarea | +0,27 [−0,04…+0,58] | +0,24 [−0,03…+0,49] |

Errores por 100 palabras en varios idiomas (Medium / Haiku):

| Modelo | Ingles | Aleman | Frances | Polaco |
|---|---|---|---|---|
| SenseNova-Loop-9B (base) | 2,25 / 0,46 | 4,27 / 2,59 | 3,49 / 1,86 | 5,33 / 4,68 |
| Tras el LoRA | 1,76 / 0,50 | 4,19 / 1,82 | 2,93 / 1,66 | 4,13 / 1,68 |
| DeepSeek V4.1 Flash | 1,77 / 0,31 | 2,71 / 0,46 | 2,44 / 0,38 | 3,22 / 0,61 |

## Requisitos de hardware

- VRAM estimada: el adaptador en BF16 ocupa unos 306 MiB adicionales sobre el modelo base de 9B. El base en BF16 requiere aproximadamente 18 GB; en Q8_0 GGUF ronda los 10 GB; en Q4_K_M, unos 5,5-6 GB (estimacion orientativa, no publicada en la model card).
- GPU recomendadas: A100 o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 o Q8_0; RTX 3090/4080 (16-24 GB) para Q8_0; GPUs de 8 GB para Q4_K_M.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF Q4_K_M o Q5_K_M en tarjetas de 8-12 GB.
- Despliegue: PEFT + Transformers (con `trust_remote_code=True` y `AutoModelForImageTextToText`), llama.cpp mediante los GGUF fusionados (el soporte de SenseNova-Loop esta en el PR abierto ggml-org/llama.cpp#32588, aun sin fusionar), y potencialmente vLLM o TGI si admiten el modelo base, aunque no se documenta.
- Latencia y throughput: no disponibles. La model card advierte que aproximadamente una de cada diez tareas agota el presupuesto de 8.000 tokens de razonamiento y devuelve respuesta vacia, lo que afecta a la latencia efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Errores PL / 100 palabras (Haiku) | Fluidez PL (Haiku) | Licencia |
|---|---|---|---|---|---|
| SenseNova-Loop-9B Polish LoRA | 9B (80,2 M entrenables) | no disponible | 1,68 | 4,06 | Apache 2.0 |
| SenseNova-Loop-9B (base) | 9B | no disponible | 4,68 | 3,05 | Apache 2.0 |
| Bielik-11B-v3.2-Instruct | 11B | no disponible | 0,64 | 4,71 | no disponible en la informacion |
| DeepSeek V4.1 Flash (API) | no disponible | no disponible | 0,61 | 4,79 | propietaria |

El adaptador mejora claramente al base pero queda por detras de Bielik-11B-v3.2-Instruct y de DeepSeek V4.1 Flash en calidad de polaco. Su ventaja es el tamano reducido del adaptador y la conservacion de las capacidades multimodales y de razonamiento del base.

## Limitaciones y advertencias

- El polaco sigue siendo inferior al de modelos especializados como Bielik-11B-v3.2-Instruct: 1,68 frente a 0,64 errores por 100 palabras con el juez Haiku.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base.
- Riesgo de alucinacion: no evaluado especificamente; el modelo base puede alucinar y el adaptador no lo corrige.
- Aproximadamente una de cada diez tareas agota el presupuesto de 8.000 tokens de razonamiento y devuelve respuesta vacia; requiere reintento con thinking desactivado.
- El uso de decodificacion con temperatura 0,6 aumenta los errores; se recomienda greedy (temperatura 0).
- El soporte en llama.cpp para SenseNova-Loop esta en un PR abierto y no fusionado, lo que limita el despliegue en produccion con esa herramienta.
- La entrada de imagen no ha sido probada por el autor tras el ajuste.
- Solo se evaluan polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base SenseNova-Loop-9B antes de desplegar.

## Enlaces

- Adaptador LoRA: https://huggingface.co/shefowl/SenseNova-Loop-9B-Polish-LoRA
- GGUF fusionado: https://huggingface.co/shefowl/SenseNova-Loop-9B-Polish-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32588
