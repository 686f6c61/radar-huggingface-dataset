# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp es una cuantizacion MLX del modelo ukisai/Swift-Qwen4-35B-A3B, a su vez un fine-tune de Qwen/Qwen4-35B-A3B, publicada por VeryBoringDataCo. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, orientado a inferencia local en Apple silicon.

La ficha destaca porque combina tres elementos poco habituales: cuantizacion mixta oQ3e con matriz de importancia, preservacion de la cabeza de prediccion multi-token (MTP) y una tabla n-gram almacenada sin cuantizar a precision de origen. Esto permite mantener capacidad de decodificacion especulativa y aceleracion por n-gram en un checkpoint de 59,0 GB en disco.

El modelo es relevante ahora por su enfoque de despliegue en Mac Studio: segun las mediciones del autor, alcanza 318 tokens/s de salida con 4 peticiones paralelas sobre prompts de 8K con un pico de memoria de 23,6 GB. No obstante, no se han publicado evaluaciones para este nivel de cuantizacion concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con cabeza de prediccion multi-token (MTP) y tabla n-gram |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la model card (evaluado hasta 64K en pruebas de velocidad) |
| Tipos de cuantizacion | oQ3e (oQ nivel 3, variante enhanced con matriz de importancia); grupo 64; MTP preservado; tabla n-gram sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (custom tokenizer y processor; requiere trust_remote_code) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion de solo pesos: no se ha reentrenado ni modificado el modelo base. Hereda la arquitectura MoE del Qwen4-35B-A3B con 35B parametros totales y 3B activos, una cabeza MTP para prediccion multi-token y una tabla n-gram que, segun el autor, ocupa aproximadamente 26 GB de cada build y puede mapearse en memoria desde disco.

La cuantizacion se realizo con oMLX v0.8.6rc2 en modo oQ3e, que usa una matriz de importancia para decidir la precision por tensor. El calibrado empleo el conjunto `oqe_code_multilingual` de oMLX con muestras de 512 tokens (128 solicitadas, extendidas en pasos de 128 hasta 1.024 para cubrir todos los expertos) y semilla 4002, compartida por todos los niveles oQ. La asignacion de bits por tensor esta registrada en `config.json`. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think activables.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Capacidad de codigo, segun el limite inferior observado en LiveCodeBench v6 (57,1% en el nivel oQ4e).
- Decodificacion especulativa mediante la cabeza MTP preservada.
- Aceleracion mediante tabla n-gram almacenada a precision de origen.
- Soporte multilingue no detallado, aunque el calibrado usa el conjunto `oqe_code_multilingual`.
- Tool calling y capacidades de agente: no documentadas de forma explicita en la model card.
- Ventana de contexto: no declarada; las pruebas de rendimiento llegan a prompts de 64K.

## Casos de uso

- Asistente de razonamiento local en Mac Studio: gracias a los 3B parametros activos y a la cuantizacion oQ3e, el modelo cabe en 23-45 GB de memoria segun contexto y puede servirse con oMLX para consultas de razonamiento complejo (GPQA Diamond 84,3% en el nivel oQ4e).
- Analisis de imagenes y documentos con texto: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en entornos con datos sensibles que no deben salir del equipo.
- Asistencia de programacion en local: los resultados de LiveCodeBench v6 (57,1%) y el prompt de codigo de 8K-32K a 139-318 tokens/s hacen viable un asistente de autocompletado y revision de codigo sobre Apple silicon.
- Procesamiento por lotes de contexto largo: con 4-8 peticiones paralelas sobre prompts de 16K-64K, el modelo sostiene 96-263 tokens/s, util para resumenes y extraccion estructurada de documentos extensos.
- Evaluacion y fine-tuning downstream: al estar bajo Apache 2.0 y conservar los pesos a 3 bits con MTP, sirve como punto de partida para investigacion sobre cuantizacion mixta y decodificacion especulativa.
- Demos de investigacion multimodal con requisitos de privacidad: al no depender de API externas y ejecutarse con oMLX, es adecuado para prototipos de laboratorio.
- Aplicaciones de busqueda y QA con generacion de codigo: el nivel oQ3e sirve cuando la latencia importa mas que la precision exacta, dado el bajo SimpleQA (9,0% en oQ4e).

## Benchmarks y rendimiento

Datos publicados por el autor para el nivel **oQ4e-ngram-mtp**, con thinking activado, temperatura 0, limite de 250.000 tokens de salida, 4 peticiones en paralelo sobre Mac Studio M5 Ultra de 256 GB con oMLX v0.8.6rc2. No se han publicado resultados para el nivel oQ3e de esta ficha.

| Benchmark | Resultado | Cortes por limite | Duracion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 min | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 min | 77,5 GB | 7.295.033 |
| SimpleQA (300 preguntas) | 9,0% | 15 de 300 | 156 min | 80,0 GB | 4.231.457 |

Velocidad medida en Mac Studio M5 Ultra (256 GB), oMLX v0.8.6rc2, con tabla n-gram mapeada desde disco; cada peticion envia un prompt del tamano indicado y genera 1.024 tokens. La velocidad de salida incluye el procesamiento del prompt.

| Prompt | Peticiones | Prefill (tok/s) | Salida (tok/s) | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 8.992 | 202 | 5,1 s | 22,2 GB |
| 8K | 4 | 7.669 | 318 | 12,9 s | 23,6 GB |
| 16K | 4 | 8.059 | 251 | 16,3 s | 25,2 GB |
| 32K | 4 | 8.102 | 163 | 25,2 s | 27,9 GB |
| 64K | 1 | 9.514 | 91 | 11,3 s | 26,4 GB |
| 64K | 4 | 8.200 | 98 | 41,8 s | 35,9 GB |

## Requisitos de hardware

- VRAM/memoria unificada: pico de 22,2-44,0 GB segun prompt (8K-64K) y numero de peticiones, medido en un Mac Studio M5 Ultra de 256 GB con oMLX.
- El modelo esta pensado para Apple silicon con MLX; no hay datos de ejecucion en GPU NVIDIA (A100, H100, RTX 4090).
- No cabe en consumer GPU convencionales con 24 GB si se procesan contextos largos o batallas de 4-8 peticiones; si cabe en memoria unificada desde 64 GB con margen reducido, o 128 GB en contextos de 64K.
- Opcion de despliegue: oMLX v0.8.6rc2 o superior, con `trust_remote_code` activado y, opcionalmente, offload de la tabla n-gram a SSD. Otros runtimes MLX no han sido probados.
- Latencia y throughput: entre 202 y 366 tokens/s de salida para prompts de 8K y entre 91 y 169 tokens/s para prompts de 64K, con 1-8 peticiones en paralelo.
- Memoria en disco: 59,0 GB para el nivel oQ3e.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp (este) | 35B totales, 3B activos | No disponible | Sin evaluacion publicada para oQ3e | Apache 2.0 | MLX safetensors |
| VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp | 35B totales, 3B activos | No disponible | GPQA Diamond 84,3%; LiveCodeBench v6 57,1% | Apache 2.0 | MLX safetensors (63,4 GB) |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 (heredada) | Safetensors |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | Safetensors |

La comparativa con modelos de otros proveedores del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con oMLX (probado con v0.8.6rc2); otros runtimes MLX no han sido validados y el checkpoint no es compatible con llama.cpp, vLLM ni TGI.
- La tabla n-gram ocupa ~26 GB por build; si se mantiene en memoria en lugar de hacer offload a SSD, el pico de memoria crece sustancialmente.
- Los benchmarks publicados corresponden al nivel oQ4e, no a oQ3e; los resultados de este nivel no han sido evaluados de forma oficial.
- El autor advierte que repeticiones de builds comparables difieren varios puntos, por lo que diferencias pequenas deben tratarse como ruido.
- SimpleQA de 9,0% indica un riesgo alto de alucinacion en preguntas factuales abiertas sin herramientas.
- La cuantizacion a 3 bits con grupo 64 puede degradar tareas sensibles a la precision numerica; no se ha cuantificado la perdida frente al modelo base.
- La ventana de contexto declarada no esta disponible; las pruebas de rendimiento llegan a 64K, pero no se garantiza estabilidad mas alla.
- Requiere `trust_remote_code` por el tokenizer y el processor personalizados, lo que implica ejecutar codigo del repositorio y revisar el origen de las fuentes.
- Uso comercial permitido bajo Apache 2.0 con las obligaciones de atribucion y redistribucion de la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX: https://github.com/jundot/omlx
- Otros niveles oQ del mismo base: https://huggingface.co/VeryBoringDataCo (repos oQ2e, oQ2.5e, oQ2.7e, oQ3.5e, oQ4e, oQ5e, oQ6e, oQ8e)
- Licencia: LICENSE en el repositorio del modelo
