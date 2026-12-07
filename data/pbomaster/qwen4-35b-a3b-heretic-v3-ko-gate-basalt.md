# pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt es un artefacto de pesos cuantizados y empaquetados para el motor de inferencia Basalt, derivado del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, que a su vez es un ajuste del Qwen4-35B-A3B del equipo Qwen. El autor de este repositorio es pbomaster y su aportacion principal no es un nuevo entrenamiento, sino la conversion del checkpoint a formato `.basalt` con tres variantes de cuantizacion (Q8_0, NVFP4-Q8 y NVFP4-Q8 con tabla PLE en IQ4_NL), verificadas en una RTX 5090 de 32 GB.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones activos por token (la nomenclatura A3B), con torre de vision y un modelo borrador MTP para decodificacion especulativa. Sobre esa base, el ajuste "Heretic" aplica la metodologia del proyecto Heretic para reducir la tendencia del modelo a rechazar peticiones, y el componente "KO-Gate" anade calibracion orientada al coreano, que es el unico idioma declarado en la model card.

La relevancia practica de este repositorio es acotada pero concreta: permite ejecutar un MoE de 35B en una GPU de consumo de 32 GB con un peso en disco de 19,7 GiB y solo 0,5 GiB de desbordamiento a RAM en la variante NVFP4, algo que la variante Q8_0 no logra con fluidez. No se han publicado benchmarks; la validacion del autor es cualitativa sobre un conjunto reducido de tareas en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), torre de vision y cabecera MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 35 000 millones (35B, segun nomenclatura del modelo base) |
| Parametros activos | 3000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | 4096 tokens en la configuracion de referencia del autor; el maximo del modelo base no esta disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (todo el modelo), NVFP4 para expertos enrutados + Q8_0 para matrices densas, y NVFP4 + Q8_0 con tabla PLE en IQ4_NL |
| Idiomas soportados | Coreano (unico idioma declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer disperso con mezcla de expertos: 35B parametros totales con 3B activos por token, lo que situa el coste computacional de cada paso en el orden de un modelo denso de 3B mientras la capacidad de almacenamiento corresponde a 35B. El checkpoint incluye ademas una torre de vision con su proyector y un modelo borrador MTP cuyos expertos se almacenan en Q2_0, lo que habilita decodificacion especulativa. La model card menciona tambien una "tabla PLE n-gram" que constituye la seccion de mayor tamano del artefacto y que el autor cuantiza de forma independiente en la variante mas comprimida.

Sobre el entrenamiento no hay informacion en la documentacion disponible: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o alguna otra fase de alineamiento. Lo unico documentado es el post-procesado: el ajuste Heretic modifica 78 matrices del modelo para reducir la tasa de rechazo de peticiones, y la calibracion KO-Gate se incorpora en la capa de salida. La conversion a `.basalt` se realizo con el conversor del propio motor (ruta Qwen4-MoE de `tools/convert/convert.py`), partiendo de pesos BF16; los expertos enrutados se cuantizaron una sola vez de BF16 a NVFP4 con valores E2M1, escalas UE4M3 cada 16 valores y escala FP32 por matriz, mientras que matrices densas, embeddings y capa de salida quedan en Q8_0. La variante Q8_0 se genero reutilizando las secciones del archivo NVFP4 byte a byte y recuantizando solo los expertos enrutados desde BF16, con verificacion byte a byte de tres expertos por capa contra una implementacion de referencia en NumPy.

## Capacidades

- Generacion de texto en coreano, unico idioma declarado y validado por el autor.
- Traduccion coreano-ingles, verificada cualitativamente en la validacion del autor.
- Explicacion y descripcion de codigo Python, segun la validacion cualitativa reportada.
- Aritmetica basica, segun la misma validacion.
- Reduccion de la tasa de rechazo de peticiones gracias al ajuste Heretic, que modifica 78 matrices del modelo.
- Capacidades de vision presentes en el checkpoint (torre de vision y proyector incluidos), aunque desactivadas en la configuracion de referencia (`"vision": "off"`).
- Decodificacion especulativa mediante cabecera MTP, con modelo borrador incluido en los tres archivos.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: la variante NVFP4-Q8 ocupa 19,7 GiB y solo 0,5 GiB de RAM en una RTX 5090 de 32 GB, lo que permite ejecutar un MoE de 35B en una unica GPU de gama alta para escritorio sin servidor dedicado.
- Prototipado de asistentes en coreano: al ser el unico idioma declarado y validado, es adecuado para experimentos de generacion y traduccion coreano-ingles en entornos de investigacion, no para produccion multilingue.
- Evaluacion de la metodologia Heretic: el repositorio permite comparar directamente el modelo con rechazo reducido frente a la variante sin Heretic (pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt), util para estudiar el efecto del ajuste sobre el comportamiento de rechazo.
- Pruebas de cuantizacion mixta NVFP4/Q8_0: los tres archivos con sus checksums SHA-256 y el `build-info.json` permiten reproducir y auditar el pipeline de cuantizacion del conversor de Basalt sobre un MoE con vision y MTP.
- Despliegue de un endpoint HTTP local: la configuracion de referencia levanta un servidor en `127.0.0.1:8080` con cache KV INT8, suficiente para integrar el modelo en un flujo de pruebas interno sin infraestructura de servido.
- Investigacion sobre decodificacion especulativa en MoE: el modelo borrador MTP incluido en los pesos permite medir el impacto del speculative decoding en latencia dentro del motor Basalt.
- Analisis de codigo Python en un entorno aislado: la validacion del autor confirma respuestas correctas a peticiones de explicacion de codigo, lo que sirve para tareas de asistencia acotadas y no sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no realizo evaluacion de benchmarks y que la validacion fue cualitativa: carga y generacion corta en coreano con Basalt v0.7.0 sobre RTX 5090 de 32 GB, cache KV INT8, contexto de 4096 tokens, MTP y vision desactivados y decodificacion voraz.

Los unicos datos medidos son de carga y uso de memoria:

| Archivo | Tamano en disco | Carga en GPU | RAM | Observacion |
|---|---:|---:|---:|---|
| Q8_0 | 61,80 GB | 28,4 GiB | 6,3 GiB | Parte de los expertos cae en RAM; generacion mucho mas lenta |
| NVFP4-Q8 | 45,70 GB | 19,2 GiB | 0,5 GiB | Sin desbordamiento relevante a RAM |
| NVFP4-Q8-PLE_IQ4_NL | 35,46 GB | 19,2 GiB | 0,5 GiB | Misma carga que NVFP4-Q8, menor descarga |

No se proporcionan cifras de latencia (tokens por segundo) ni de throughput para ningun archivo.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,2 GiB con las variantes NVFP4; 28,4 GiB en GPU mas 6,3 GiB en RAM con la variante Q8_0, segun las mediciones del autor en RTX 5090.
- GPU recomendadas: RTX 5090 de 32 GB es la unica verificada por el autor. Las variantes NVFP4 dejan margen suficiente para caber tambien en GPUs de 24 GB, aunque esto no esta verificado en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 con las tres variantes; en la de 32 GB la Q8_0 desborda a RAM y pierde velocidad de forma notable.
- Opciones de despliegue: exclusivamente Basalt v0.7.0 o superior, mediante `bin/basalt serve --config basalt_config.json` (o `bin\basalt.exe` en Windows). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.basalt` es propio del motor.
- Cache KV: la configuracion de referencia usa `"kv": "int8"`; no se documentan otras opciones.
- Latencia y throughput: no disponibles. El autor solo senala cualitativamente que Q8_0 es "significativamente mas lento" que las variantes NVFP4 por el desbordamiento de expertos a RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt (este) | 35B | 3B | 4096 en config. de referencia | Apache-2.0 | `.basalt` | Cuantizado, rechazo reducido, solo coreano |
| pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt | 35B | 3B | no disponible | Apache-2.0 | `.basalt` | Misma configuracion sin el ajuste Heretic; sirve de control |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate | 35B | 3B | no disponible | Apache-2.0 | no disponible | Checkpoint fuente en BF16 antes de la conversion |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache-2.0 | no disponible | Modelo base original del equipo Qwen, multilingue |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada, y no se aportan datos de rendimiento que permitan situar este modelo frente a ellos.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni ninguna otra metrica publicada; la validacion es cualitativa y sobre cinco tipos de tarea.
- Cobertura linguistica minima: solo se declara coreano. El comportamiento en castellano, ingles general u otros idiomas no esta documentado ni verificado, por lo que no debe asumirse.
- Contexto limitado en la configuracion de referencia: 4096 tokens, muy por debajo de lo habitual en modelos de esta categoria; el maximo real del modelo base no se especifica.
- Riesgo de alucinacion: no cuantificado ni evaluado; al no haber benchmarks de fidelidad, debe tratarse como no verificado.
- Efecto del ajuste Heretic: reducir la tasa de rechazo implica por diseno un modelo mas permisivo ante peticiones sensibles; el autor declara el modelo exclusivamente para fines de investigacion y traslada al usuario toda la responsabilidad legal sobre el uso y la distribucion de las salidas.
- Dependencia de un unico motor: el formato `.basalt` solo se carga con Basalt, lo que limita la portabilidad y ata el despliegue al mantenimiento de ese proyecto.
- La variante Q8_0 no es practica en GPUs de 32 GB: el desbordamiento de expertos a RAM degrada la velocidad de forma acusada.
- La variante PLE_IQ4_NL aplica a la tabla PLE una regla de redondeo IQ4_NL originalmente pensada para tablas FP8, aplicada directamente sobre valores BF16; es una aproximacion del autor, no una ruta soportada de forma nativa por el conversor.
- Licencia Apache-2.0 permite uso comercial, pero la model card restringe el proposito a investigacion; conviene revisar esa tension antes de un despliegue productivo.
- Sin garantias de soporte: 0 descargas y 1 like en el momento de la consulta, autor individual y sin historial de mantenimiento documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt
- Modelo fuente (checkpoint BF16 con Heretic): https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Variante sin Heretic para comparacion: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia y conversor Basalt: https://github.com/jesdga95/basalt
- Metodologia Heretic: https://github.com/p-e-w/heretic
- Informacion de build del repositorio: `./build-info.json` (relativa al repositorio de Hugging Face)
