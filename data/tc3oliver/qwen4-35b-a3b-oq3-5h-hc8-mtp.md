# tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-hc8-mtp es una cuantizacion de 3 bits del modelo base Qwen4-35B-A3B, publicada por el usuario tc3oliver mediante el cuantizador oMLX oQ. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 28.484 millones de parametros reales en el checkpoint cuantizado y un presupuesto de activacion reducido (la nomenclatura A3B indica aproximadamente 3.000 millones de parametros activos por token). Esta version comprime los pesos a 3 bits con rotacion de Hadamard en los expertos enrutados y mantiene la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo original.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible servir un MoE de ~28.000 millones de parametros en una sola maquina Apple Silicon de 64 GB con latencias de decodificacion cercanas a 100 tokens por segundo y una calidad que, segun las mediciones del autor, apenas se degrada respecto al BF16 en tareas de matematicas, codigo y uso de herramientas. Por otro, ilustra un ecosistema de cuantizacion propietario: los codigos oQh que emplea son exclusivos de oMLX y no cargan en mlx-lm ni en mlx-vlm, lo que limita seriamente la portabilidad.

El checkpoint ocupa 31,8 GB en disco, se distribuye bajo licencia Apache-2.0 heredada del modelo base y fue creado el 4 de diciembre de 2026. No dispone de descargas ni valoraciones en el momento de redactar esta ficha, y la model card no documenta idiomas soportados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP y torre de vision; codigo de modelo personalizado de Qwen |
| Parametros totales | 28.484.631.187 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | Aproximadamente 3.000 millones por token (la nomenclatura A3B del modelo base lo indica; no verificado en la model card) |
| Longitud de contexto | No disponible (la model card menciona prompts de hasta 33.460 tokens en las pruebas, pero no declara el maximo) |
| Tipos de cuantizacion | oQ3.5h-hc8-mtp: 3 bits en expertos enrutados con rotacion de Hadamard; proyecciones de hiperconexion del decodificador a 8 bits, grupo 64; cabeza MTP y torre de vision preservadas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion estandar y un diseno de hiperconexiones en el decodificador (las "hyper-connection projections" que el cuantizador fija a 8 bits). Incluye una cabeza de prediccion multi-token (MTP) pensada para decodificacion especulativa y una torre de vision, lo que sugiere capacidades multimodales en el modelo original. El checkpoint cuantizado conserva ambas.

El proceso de cuantizacion, documentado con detalle inusual, emplea la herramienta `quantize_oq_streaming` de oMLX en nivel 3.5 con modo enhanced: matriz de importancia (imatrix), reajuste por minimos cuadrados y refinamiento de redondeo, aplicando rotacion de Hadamard a los expertos enrutados. La calibracion usa el conjunto `oqe_code_multilingual` de oMLX, con 128 muestras de 512 tokens y una imatrix compartida entre los brazos comparados. El autor construyo cuatro variantes oQ3.5 y selecciono esta mediante una regla de decision fijada antes de medir, basada en la divergencia KL media frente a BF16 sobre 32.704 posiciones: oQ3.5h-hc8 obtuvo 0,0630 frente a 0,0764 de oQ3.5e, 0,0660 de oQ3.5h y 0,0730 de oQ3.5e-hc8. Ademas, se aplicaron dos parches locales a oMLX (uno de ellos enviado como pull request jundot/omlx#5930) para corregir la carga del tokenizer con `trust_remote_code` y para mantener las proyecciones de hiperconexion en 8 bits, ya que el presupuesto de 3 bits dejaba 115 de 240 capas por debajo del umbral que aceptan los kernels fusionados.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matematico: la model card reporta una puntuacion de 0,980 en GSM8K sobre una muestra de 200 problemas.
- Generacion de codigo: puntuacion de 0,890 en HumanEval sobre 164 problemas.
- Uso de herramientas y function calling: puntuacion de 0,920 en el conjunto de evaluacion de herramientas del autor (n=200), lo que indica soporte solido de tool calling.
- Capacidades multimodales: la torre de vision se conserva en el checkpoint, aunque la model card no detalla tareas de vision concretas.
- Decodificacion especulativa: incluye la cabeza MTP del modelo base, activable mediante el ajuste `mtp_enabled` de oMLX (el efecto de velocidad en este checkpoint no fue medido).
- Soporte multilingue: no documentado en la model card; la calibracion se realizo sobre un conjunto llamado `oqe_code_multilingual`, lo que sugiere cobertura de varios idiomas, pero sin lista explicita.
- Modo de razonamiento extendido (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: con 0,890 en HumanEval y soporte de tool calling, el modelo puede integrarse en editores y agentes de programacion que se ejecuten en un Mac Studio o MacBook Pro con M4 Max y 64 GB, sin depender de la nube.
- Razonamiento matematico y tutoria automatizada: la puntuacion de 0,980 en GSM8K lo hace adecuado para resolver problemas aritmeticos de varios pasos y explicar el procedimiento en un chatbot educativo.
- Agentes con uso de herramientas: el 0,920 en el conjunto de herramientas permite construir flujos de agente que consulten APIs, ejecuten comandos o encadenen llamadas a funciones con contexto de hasta 33.000 tokens, segun las pruebas de latencia del autor.
- Procesamiento de documentos largos: con TTFT de 20 s para un prompt de 33.460 tokens y decodificacion de ~98 tokens/s, es viable resumir o extraer informacion de contratos, informes o bases de codigo de extension media en una sola pasada.
- Prototipado de aplicaciones multimodales: la torre de vision preservada permite experimentar con tareas imagen-texto en local, aunque la model card no detalla el rendimiento en vision.
- Servicio de inferencia privado en pequenas organizaciones: el checkpoint de 31,8 GB y el pico de RSS de 20,5 GB con offload a SSD permiten desplegar un asistente interno en una unica maquina de 64 GB, manteniendo los datos fuera de terceros.
- Investigacion en cuantizacion: la model card documenta KL, perplejidad y puntuaciones por tarea de cuatro brazos, lo que lo convierte en un caso de estudio util para quienes investigan metodos de compresion post-entrenamiento.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 y frente a la cuantizacion oQ4e (intervalos de Wilson al nivel de confianza indicado, muestras del autor):

| Metrica | oQ3.5h-hc8-mtp (este) | oQ4e-mtp | BF16 |
|---|---|---|---|
| KL media vs BF16 | 0,06303 | 0,03075 | referencia |
| KL p99 vs BF16 | 0,7798 | 0,3693 | referencia |
| Concordancia top-1 con BF16 | 0,8268 | 0,8785 | referencia |
| Perplejidad | 6,964 | 6,945 | 6,923 |
| GSM8K | 0,980 [0,950; 0,992], n=200 | 0,970 [0,936; 0,986], n=200 | no ejecutado (no cabe en la maquina de prueba) |
| HumanEval | 0,890 [0,833; 0,929], n=164 | 0,921 [0,869; 0,953], n=164 | no ejecutado |
| Herramientas | 0,920 [0,874; 0,950], n=200 | 0,955 [0,917; 0,976], n=200 | no ejecutado |

Velocidad medida en un Apple M4 Max de 64 GB (mediana de tres ejecuciones):

| Offload | Tokens de prompt | TTFT (s) | TPOT (ms) | Decodificacion (tok/s) |
|---|---|---|---|---|
| off | 1.133 | 0,72 | 9,2 | 109,1 |
| off | 8.475 | 4,98 | 9,8 | 102,1 |
| off | 33.460 | 20,00 | 10,2 | 98,3 |
| on | 1.133 | 0,72 | 9,5 | 104,9 |
| on | 8.475 | 5,00 | 10,3 | 97,2 |
| on | 33.460 | 20,01 | 10,7 | 93,6 |

## Requisitos de hardware

- VRAM/RAM estimada: el autor midio un RSS maximo del proceso servidor de 29,9 GB con la tabla de embeddings residente y 20,5 GB con `qwen4_ple_ssd_offload` activado, durante prompts en frio de 33.460 tokens. Son cotas inferiores del pico real.
- Memoria en disco: 31,8 GB para el repositorio completo.
- GPU/equipos recomendados: Apple M4 Max con 64 GB es la unica configuracion medida. El autor diseno la regla de publicacion para que quepa en un Mac de 32 GB (presupuesto de 24 GB, el 75 % de la memoria), pero no lo probo en esa maquina.
- GPU de consumo: no se han medido GPUs NVIDIA ni AMD; el formato oQh es exclusivo de oMLX y no carga en llama.cpp, mlx-lm ni mlx-vlm.
- Opciones de despliegue: oMLX en el commit `46a31ded` o posterior, con `trust_remote_code` obligatorio y, opcionalmente, `qwen4_ple_ssd_offload` y `mtp_enabled`. Otros runtimes no estan medidos.
- Latencia y throughput: TTFT de 0,72 s con prompts cortos y 20 s con 33.460 tokens; decodificacion de 93,6 a 109,1 tokens/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-hc8-mtp | 28,48 B (MoE, ~3 B activos) | no disponible | KL 0,0630 vs BF16; GSM8K 0,980; HumanEval 0,890 | Apache-2.0 | Solo oMLX |
| Qwen4-35B-A3B-oQ4e-mtp | mismo base | no disponible | KL 0,0308 vs BF16; GSM8K 0,970; HumanEval 0,921 | Apache-2.0 | oMLX (mlx-community) |
| Qwen4-35B-A3B-BF16 | mismo base | no disponible | referencia de calidad | Apache-2.0 | Requiere hardware que no cabe en la maquina de prueba del autor |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad muy restringida: los codigos oQh son exclusivos de oMLX; mlx-lm y mlx-vlm no cargan el modelo y llama.cpp no ha sido medido.
- Requiere `trust_remote_code`: el checkpoint incluye codigo de modelo personalizado de Qwen, lo que implica ejecutar codigo del repositorio.
- Mediciones limitadas a una sola maquina (Apple M4 Max, 64 GB); no hay datos para otros chips, tamanos de memoria ni GPUs.
- Las puntuaciones de tareas provienen de subconjuntos muestreados (n=164 a 200) con intervalos de Wilson, por lo que no son comparables con leaderboards publicados y las diferencias pequenas no son distinguibles.
- La KL esta truncada a la distribucion top-k de la referencia, lo que puede infraestimar divergencias en la cola.
- El efecto de velocidad de la cabeza MTP no fue medido en este checkpoint.
- La model card no documenta sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico; como toda cuantizacion agresiva a 3 bits, cabe esperar mayor degradacion en tareas fuera de la distribucion de calibracion (codigo y multilingue).
- No se ha probado en un Mac de 32 GB pese a que la regla de publicacion se diseno para ese objetivo; el consumo real podria superar el presupuesto de 24 GB.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de comparacion oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pull request de oMLX citado: https://github.com/jundot/omlx/pull/5930
