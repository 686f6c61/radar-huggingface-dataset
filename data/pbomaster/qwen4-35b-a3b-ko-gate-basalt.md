# pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt

## Resumen

Qwen4-35B-A3B-KO-Gate-Basalt es una variante ajustada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario pbomaster. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, disenado para generacion de texto. La modificacion introducida, denominada KO-Gate, actua sobre la capa de salida para reducir la mezcla involuntaria de palabras y caracteres de otros idiomas cuando el modelo responde en coreano.

El problema que resuelve es concreto: en respuestas largas en coreano, el modelo original tiende a insertar terminos en ingles u otros idiomas dentro de frases coreanas. El autor compara las senales internas del modelo al continuar texto coreano frente a situaciones de traduccion o codigo, y condensa la diferencia en un vector de 2.048 dimensiones que penaliza ciertos tokens no hangul cuando el contexto es predominantemente coreano. El calculo se integra en la capa de salida, sin necesidad de un detector de idioma externo.

La relevancia actual radica en que el ajuste se distribuye en tres ficheros `.basalt` (formato propietario del motor Basalt) con cuantizaciones Q8_0 y NVFP4, pensados para ejecutarse en una sola GPU de consumo como la RTX 5090 con 32 GB. El repositorio ocupa 143 GB e incluye tambien proyector de vision y modelo borrador MTP. La licencia es Apache 2.0 y el unico idioma declarado es el coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa de salida corregida (KO-Gate) y proyector de vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 4.096 tokens en la evaluacion publicada; longitud nativa no disponible |
| Tipos de cuantizacion | Q8_0 (expertos enrutados, matrices densas, tablas PLE, capa de salida); NVFP4 (expertos enrutados); IQ4_NL (tablas PLE); Q2_0 (expertos del borrador MTP) |
| Idiomas soportados | Coreano (unico declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (motor Basalt); Safetensors disponible en el repositorio hermano Qwen4-35B-A3B-KO-Gate |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen4-35B-A3B (revision `849378c8db0d4537b7c6731738147378729d8920`), una arquitectura MoE con 35B parametros totales y 3B activos por token. Incluye un proyector de vision y un modelo borrador MTP (multi-token prediction) para decodificacion especulativa, ambos presentes en los tres ficheros distribuidos. El autor no detalla el volumen ni la composicion del dataset de entrenamiento del modelo base en la informacion disponible.

La innovacion propia es el KO-Gate: un vector de 2.048 dimensiones calculado a partir de la diferencia entre las senales internas del modelo al continuar texto coreano y al generar traducciones o codigo. Ese vector se incorpora en la capa de salida y reduce la puntuacion de determinados tokens no hangul cuando el contexto se parece a una narracion en coreano. El ajuste se aplica sobre la capa de salida, que se mantiene en Q8_0 en los tres ficheros. Los ficheros NVFP4 se generaron directamente desde los pesos BF16 del repositorio Safetensors mediante el convertidor de Basalt, cuantizando los expertos enrutados a NVFP4 (valores E2M1, escalas UE4M3 cada 16 valores, escala FP32 por matriz) y manteniendo las matrices densas en Q8_0. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en coreano con reduccion de mezcla involuntaria de otros idiomas.
- Razonamiento y respuesta a preguntas extractivas (evaluado en KorQuAD 1.0).
- Comprension lectora y respuesta a preguntas de opcion multiple (evaluado en Belebele y KMMLU).
- Generacion de texto largo estructurado en parrafos (evaluado en KoMT-Bench con respuestas de 1.000 a 1.500 caracteres).
- Capacidades de vision mediante el proyector incluido en los ficheros `.basalt`.
- Decodificacion especulativa mediante el modelo borrador MTP incluido.
- Traduccion y generacion de codigo: el KO-Gate modula su intensidad segun el contexto, de modo que la penalizacion disminuye cuando la peticion es de traduccion o codigo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la evaluacion se realizo con el modo de inferencia desactivado; el modelo base lo soporta segun la model card, pero no se detalla su comportamiento.

## Casos de uso

- Generacion de contenido editorial en coreano: el modelo mantiene frases largas sin insertar terminos en ingles no deseados, lo que reduce la revision manual en articulos, informes y documentacion tecnica redactados integramente en coreano.
- Atencion al cliente en coreano: las respuestas multi-turno se mantienen en el idioma del usuario, evitando mezclas que degradan la percepcion de calidad en chats de soporte.
- Respuesta a preguntas sobre documentacion coreana: con 4.096 tokens de contexto y buen rendimiento en KorQuAD, es adecuado para sistemas de preguntas y respuestas extractivas sobre manuales, contratos o bases de conocimiento internas.
- Evaluacion academica automatizada en coreano: su rendimiento en KMMLU (53,11% en el subconjunto evaluado) permite usarlo como linea base en tareas de examen de opcion multiple por asignaturas.
- Traduccion asistida con control de idioma: el KO-Gate distingue contextos de traduccion y reduce la penalizacion cuando el usuario pide explicitamente una salida en otro idioma, lo que permite usarlo en pipelines de traduccion coreano-ingles.
- Despliegue en estacion de trabajo con una sola GPU: los ficheros NVFP4 (45,70 GB y 35,46 GB) y Q8_0 (61,80 GB) estan pensados para ejecutarse en una RTX 5090 de 32 GB con parte de los expertos en RAM del sistema, lo que facilita prototipado local sin infraestructura de servidor.
- Procesamiento de documentos con imagenes: el proyector de vision incluido permite extraer y resumir texto de capturas o escaneos en coreano.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos con el fichero Q8_0 en una RTX 5090 de 32 GB, con 7.380 expertos en GPU, plantilla de chat aplicada, modo de inferencia desactivado y decodificacion greedy. No verificados de forma independiente.

| Benchmark | Metrica | Qwen4-35B-A3B original Q8_0 | KO-Gate Q8_0 |
|---|---|---:|---:|
| Belebele (coreano, 900 items) | Exactitud | 802/900 (89,11%) | 802/900 (89,11%) |
| KMMLU (45 asignaturas, 20 items cada una) | Exactitud | 478/900 (53,11%) | 478/900 (53,11%) |
| KorQuAD 1.0 (subconjunto de 500 items del split de validacion) | Exact Match | 199/500 (39,80%) | 210/500 (42,00%) |
| KorQuAD 1.0 (mismo subconjunto) | F1 de caracteres | 66,80 | 68,04 |

Evaluacion de mezcla de idiomas en texto largo sobre 30 prompts de KoMT-Bench (escritura, roleplay, ciencia y tecnologia, humanidades), 60 respuestas por modelo, temperatura 0,7, top-p 0,8, top-k 20 y maximo de 2.048 tokens:

| Metrica | Original Q8_0 | KO-Gate Q8_0 |
|---|---:|---:|
| Respuestas con al menos una mezcla no intencionada | 57/60 (95,0%) | 25/60 (41,7%) |
| Segmentos de mezcla no intencionada | 1.374 | 33 |
| Mediana de segmentos de mezcla por respuesta | 4 | 0 |
| Segmentos de mezcla por 10.000 caracteres | 102,15 | 3,00 |
| Respuestas con caracteres no hangul (incluidos nombres propios y formulas) | 58/60 (96,7%) | 40/60 (66,7%) |
| Mediana de longitud de respuesta (caracteres) | 1.753,5 | 1.598 |
| Respuestas con 5 o mas parrafos | 58/60 | 57/60 |
| Respuestas truncadas por el limite de salida | 14/60 | 8/60 |

Los ficheros NVFP4 no fueron evaluados por separado; el autor no garantiza los mismos resultados.

## Requisitos de hardware

- VRAM estimada: unos 19,2 GiB de memoria de GPU con contexto de 4.096 tokens y cache KV INT8, segun la medicion del autor con los dos ficheros NVFP4 en una RTX 5090.
- GPU recomendadas: RTX 5090 de 32 GB (unica configuracion validada por el autor); no se han publicado pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con parte de los expertos en RAM del sistema. El equipo de prueba contaba con 64 GB de RAM.
- Opciones de despliegue: exclusivamente el motor Basalt (version v0.7.0 validada). No se proporcionan pesos GGUF ni instrucciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo.
- Tamano de los ficheros: Q8_0, 61,80 GB; NVFP4-Q8, 45,70 GB; NVFP4-Q8-PLE_IQ4_NL, 35,46 GB. La tabla PLE en Q8_0 ocupa unos 20 GiB y se reduce en unos 10,2 GB con IQ4_NL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento coreano | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-Basalt | 35B totales, 3B activos | 4.096 tokens evaluados | KorQuAD EM 42,00 / F1 68,04; Belebele 89,11%; KMMLU 53,11% | Apache 2.0 | `.basalt` |
| Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | KorQuAD EM 39,80 / F1 66,80; Belebele 89,11%; KMMLU 53,11% | Apache 2.0 | Safetensors, `.basalt` |
| Qwen4-35B-A3B-Basalt NVFP4 (jesdga) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | `.basalt` (34,38 GB) |

La comparativa se limita al modelo base y al empaquetado oficial de Basalt, ya que no se han publicado datos de otros modelos coreanos comparables en la informacion disponible. Frente al original, la diferencia medible se concentra en la reduccion de mezcla de idiomas (de 1.374 a 33 segmentos en 60 respuestas) y en una mejora de 11 respuestas exactas en el subconjunto de 500 items de KorQuAD, sin cambios en Belebele ni KMMLU.

## Limitaciones y advertencias

- El KO-Gate no distingue perfectamente el contexto: puede penalizar nombres propios en ingles, terminos tecnicos, codigo o expresiones de traduccion que el usuario necesita.
- Los benchmarks son declarados por el autor, no verificados de forma independiente y no se han enviado a ningun leaderboard oficial.
- La evaluacion de mezcla de idiomas se realizo con un unico evaluador de IA y sin segundo revisor independiente; el propio autor lo advierte.
- Los ficheros NVFP4 no han sido evaluados; sus resultados pueden diferir de los del Q8_0.
- La ventana de contexto evaluada es de 4.096 tokens y el rendimiento en contexto largo no se ha medido.
- El unico idioma declarado es el coreano; el comportamiento en otros idiomas no esta documentado.
- El despliegue requiere el motor Basalt, con menor adopcion que vLLM, llama.cpp u Ollama; no hay pesos GGUF en el repositorio.
- El repositorio ocupa 143 GB y el fichero Q8_0 pesa 61,80 GB, lo que exige espacio de almacenamiento y ancho de banda considerables.
- El modelo base es un checkpoint de la familia Qwen4; la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo original.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad ni de tasas de alucinacion para esta variante.
- El autor no detalla sesgos conocidos del modelo base ni del ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt
- Version Safetensors con la correccion KO-Gate: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack oficial Qwen4-35B-A3B NVFP4 de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- KorQuAD 1.0 (datos y evaluacion): https://korquad.github.io/category/1.0_KOR.html
- KoMT-Bench (LG AI Research): https://github.com/LG-AI-EXAONE/KoMT-Bench
