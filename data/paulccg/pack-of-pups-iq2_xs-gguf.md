# paulccg/Pack-of-Pups-IQ2_XS-GGUF

## Resumen

Pack-of-Pups-IQ2_XS-GGUF es una cuantizacion en formato GGUF de 16,00 GB del modelo Pack-of-Pups de LoyalAI, una mezcla de expertos de 35 mil millones de parametros basada en Qwen4-35B-A3B y acompanada de una tabla de busqueda de 20,48 mil millones de entradas adicionales. La convierte el usuario paulccg en tres ficheros GGUF pensados para ejecutarse en CPU sin modificar con llama.cpp, permitiendo correr un modelo de esta escala en equipos con 16 GiB de RAM.

El problema que resuelve es concreto: hacer viable la inferencia local en maquinas de consumo sin GPU, reduciendo el peso total a 16,00 GB mediante cuantizaciones mixtas IQ2_XS, IQ2_S, Q4_K, Q5_K, Q6_K, Q8_0 y PTQ1_0. Segun las mediciones del autor, el servidor alcanza un pico de 11,48 GiB con seis peticiones cortas a 2K de contexto, lo que lo hace util para pruebas de razonamiento, generacion de texto y tool calling en entornos sin acelerador grafico.

Es relevante ahora porque demuestra que las mezclas de expertos basadas en Qwen4 pueden comprimirse por debajo de los 16 GB manteniendo calidad comparable a cuantizaciones Q2_K mas grandes (perplejidad de 10,62 frente a 10,78 en WikiText-2), lo que abre la puerta a despliegues locales economicos en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B, con tabla de busqueda adicional |
| Parametros totales | 55.518.065.792 (35B de MoE + 20,48B de entradas en la tabla de busqueda) |
| Parametros activos | No disponible |
| Longitud de contexto | 2K, 8K, 32K y 128K planeados en las tablas de memoria del autor (maximo probado en 2K) |
| Tipos de cuantizacion | IQ2_XS (gate y up de expertos), IQ2_S (down de expertos), Q4_K, Q5_K, Q6_K, Q8_0 y F32 (pesos compartidos), PTQ1_0 (tabla de busqueda) |
| Idiomas soportados | No disponible (las pruebas mencionan frances y JSON) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en tres ficheros, repartidos en 1,87 GB (cabecera, tokenizer y pesos compartidos), 9,65 GB (expertos enrutados) y 4,48 GB (tabla de busqueda) |

## Arquitectura y entrenamiento

El modelo subyacente, Pack-of-Pups de LoyalAI, es una mezcla de expertos de 35B construida sobre Qwen4-35B-A3B y ampliada con una tabla de busqueda de 20,48 mil millones de entradas. En total, los metadatos del Hub contabilizan 55.518.065.792 valores. La tabla de busqueda se cuantiza a PTQ1_0 y el autor del GGUF afirma haber invertido ese componente reproduciendo los hash SHA-256 de los 128 ficheros originales de la tabla.

El proceso de cuantizacion divide el modelo en tres partes diferenciadas: los pesos compartidos y metadatos (que conservan precision F32, Q4_K, Q5_K, Q6_K y Q8_0), los expertos enrutados (con gate y up en IQ2_XS y down en IQ2_S) y la tabla de busqueda (PTQ1_0). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO. El autor advierte que las conversiones de expertos y pesos compartidos pierden precision y que no se ha aislado el efecto de un cuantizador concreto. Tampoco se ha probado vision, MTP ni generacion de contexto largo.

## Capacidades

- Generacion de texto conversacional en modo texto (la API se lanza con `--reasoning off` y `enable_thinking=false` para desactivar etiquetas think).
- Soporte de tool calling: las pruebas de chat incluyen dos llamadas a funcion, aunque el autor indica que ninguna funcion se ejecuto realmente.
- Razonamiento y resolucion de tareas basicas: las pruebas cubren aritmetica, copia de texto, JSON y frances.
- Capacidad de generacion en contexto de hasta 128K segun las tablas de memoria, aunque solo se ha validado a 2K.
- No hay soporte documentado de vision, audio ni salida multimodal en esta cuantizacion.

## Casos de uso

- Asistente conversacional local en CPU: el modelo se ejecuta en un portatil con 16 GiB usando llama-server con 2K de contexto, gestionando conversaciones multi-turno cortas sin GPU.
- Prototipado rapido de tool calling: las pruebas del autor incluyen dos llamadas a funcion; es adecuado para validar plantillas de funcion antes de pasar a un modelo mayor.
- Generacion de JSON estructurado: las pruebas cubren salida en JSON, util para pipelines que necesiten respuestas parseables en entornos sin GPU.
- Evaluacion offline en entornos aislados: el comando de lanzamiento usa `--offline` y `127.0.0.1`, adecuado para entornos sin salida a internet.
- Pruebas de cuantizacion y reproducibilidad: los ficheros incluyen `SHA256SUMS` y `manifest.json`, lo que permite auditar la conversion y verificar resultados de perplejidad frente a Q2_K.
- Investigacion sobre tecnicas de compresion extremas: comparar IQ2_XS Mix con Q2_K a igual número de predicciones (4.096) ayuda a estudiar el impacto de cuantizadores mix en mesclas de expertos.
- Inferencia en entornos de laboratorio con restricciones de memoria: la tabla de planes de 144 configuraciones CPU (2K a 128K) permite elegir configuracion segun RAM disponible.

## Benchmarks y rendimiento

| Metrica | IQ2_XS Mix | Q2_K (referencia Hugme06) |
|---|---:|---:|
| Tamano de descarga | 16,00 GB | 18,64 GB |
| Pico de RAM del servidor en pruebas de chat | 11,48 GiB | 13,63 GiB |
| Pruebas de chat superadas | 6/6 | 6/6 |
| Perplejidad en 4.096 predicciones | 10,62 | 10,78 |
| Pasajes con menor pérdida | 9/16 | 7/16 |
| Primeras opciones correctas | 2.068 | 2.079 |

Datos adicionales: el ratio de perplejidad frente a Q2_K fue de 0,9852 (rango por pasaje de 0,854 a 1,089), la primera opcion cambio en 957 de 4.096 predicciones y la divergencia KL media fue de 0,3015 nats de Q2_K a IQ2_XS Mix y 0,3042 en sentido inverso. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 (diseno para inferencia en CPU; el autor indica `-ngl 0`).
- RAM estimada: pico medido de 11,48 GiB en seis peticiones cortas a 2K; el plan completo suma 15,03 GiB a 2K, 15,18 GiB a 8K, 15,77 GiB a 32K y 18,18 GiB a 128K (incluyendo 4,17 GiB de tabla de busqueda).
- En equipos de 16 GiB con 2 GiB reservados, a 8K caben unos 3 GiB de la tabla de busqueda en RAM; el resto se pagina bajo demanda y puede penalizar generacion.
- Cache KV en Q4_0 reduce el plan completo a 15,04 GiB, un ahorro de unos 0,14 GiB.
- GPU recomendadas: no disponible; el autor no ha probado GPU, telefonos, contexto largo, vision ni MTP.
- Opciones de despliegue: llama.cpp b13638 con llama-server; existe tambien una cuantizacion Q2_K de Hugme06 como alternativa comparada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ficheros: tres GGUFs (1,87 GB + 9,65 GB + 4,48 GB) que deben descargarse juntos y ejecutarse apuntando al primero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pack-of-Pups-IQ2_XS-GGUF (este) | 55.518.065.792 valores (35B MoE + 20,48B tabla de busqueda) | 2K validado; hasta 128K planificado | Apache 2.0 | Hub, 16,00 GB |
| Pack-of-Pups-GGUF (Hugme06, Q2_K) | Mismo modelo base | 2K validado en comparativa | Apache 2.0 | Hub, 18,64 GB |
| Pack-of-Pups original (LoyalAI) | 35B MoE + 20,48B tabla de busqueda en precision completa | No disponible | Apache 2.0 | Hub |

Los tres comparten el mismo modelo base; la diferencia principal entre este GGUF y la version Q2_K es el tamano (16,00 GB frente a 18,64 GB), el pico de RAM (11,48 GiB frente a 13,63 GiB) y la perplejidad ligeramente inferior (10,62 frente a 10,78).

## Limitaciones y advertencias

- Solo se ha validado con seis peticiones cortas a 2K de contexto; el comportamiento en contexto largo, vision y MTP no esta probado.
- La tabla de busqueda de 4,17 GiB se pagina bajo demanda; en discos lentos las lecturas repetidas pueden bloquear la generacion.
- Las pruebas de tool calling incluyen dos llamadas a funcion pero ninguna funcion llego a ejecutarse realmente.
- La conversion pierde precision en expertos y pesos compartidos; los resultados no permiten aislar el efecto de un cuantizador concreto ni predecir calidad conversacional general.
- No hay informacion sobre idiomas soportados; las pruebas mencionan frances y JSON, pero el multilingue no esta garantizado.
- Se desactiva el modo razonamiento mediante `--reasoning off` y `enable_thinking=false`; el autor recomienda no usarlo en estas pruebas.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Los sesgos conocidos no estan documentados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base LoyalAI/Pack-of-Pups.
- La version del GGUF debe usarse con llama.cpp b13638 y las banderas indicadas; otras versiones o configuraciones no han sido validadas.

## Enlaces

- Hugging Face: https://huggingface.co/paulccg/Pack-of-Pups-IQ2_XS-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Cuantizacion Q2_K de referencia: https://huggingface.co/Hugme06/Pack-of-Pups-GGUF/tree/364d0f8aa8e71092dfddc8c2fe13369fb9beda31
- Calculadora de memoria y contexto: https://paul-cch.github.io/which-gguf/pack-of-pups/
- Calculadora rapida: https://paul-cch.github.io/which-gguf/quick/#repo=paulccg/Pack-of-Pups-IQ2_XS-GGUF&quant=IQ2_XS-Mix&ctx=8192&memory=16&reserve=2&kv=q4_0&device=cpu&rev=ab9b95d4f4dea77ce902165a8088246d6373b5dd
- Repositorio de conversion: https://github.com/paul-cch/which-gguf/tree/main/tools/pups
- Repositorio de la calculadora: https://github.com/paul-cch/which-gguf
- Plan de pruebas publicado: https://github.com/paul-cch/which-gguf/blob/98a25aec8479bafbc0ddf460f8d57c0d6c1fa9dc/tools/pups/evaluation.md
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Manifest y hashes: ./manifest.json
- Resultados: ./results.json
- Predicciones por pasaje: ./predictions.csv
- Pruebas de chat: ./chat.json
- Auditoria: ./audit.json
- Planes de memoria CPU: ./server-memory.csv
