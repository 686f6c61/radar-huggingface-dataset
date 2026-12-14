# vycecrash/minicpm5-15b-a2.5b-iq2-vyce

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. Esta ficha concreta, publicada por el usuario vycecrash, es una cuantizacion GGUF en formato IQ2_S (2,84 bits por peso) que reproduce la publicada originalmente en el repositorio materion/MiniCPM5-15B-A2.5B-GGUF, empaquetada para su instalacion directa mediante la herramienta vyce y su uso con llama.cpp.

El interes de esta publicacion es practico: reduce un modelo de 15B a un unico fichero de 5,33 GB, lo que permite ejecutarlo en equipos sin GPU dedicada o con VRAM muy limitada. El autor documenta mediciones de rendimiento en CPU (Intel i5-1145G7) y advierte de que las re-cuantizaciones de menor precision (IQ2_XXS, ~2,06 bpw) fueron descartadas por generar texto incoherente.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks en la documentacion proporcionada; esta ficha se limita a los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.500 millones (~2,5B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_S (2,84 bpw); el autor menciona haber evaluado y descartado IQ2_XXS (~2,06 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `MiniCPM5-15B-A2.5B-IQ2_S-2.84bpw.gguf`, 5,33 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 15B parametros totales con aproximadamente 2,5B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento, por lo que esos datos no estan disponibles. Tampoco se documenta si hubo fases de RLHF o DPO.

La innovacion relevante de esta publicacion no esta en el modelo sino en el empaquetado: la cuantizacion IQ2_S con imatrix (tag `imatrix` en el repositorio) y las notas de rendimiento del autor. Segun sus mediciones, la decodificacion de este MoE esta limitada por el enrutamiento y el computo mas que por el ancho de banda de memoria, de modo que el uso de todos los nucleos logicos (SMT) mejora el throughput: en un Intel i5-1145G7 (4C/8T, DDR4) pasa de ~6,9 t/s con 4 hilos a ~7,6 t/s con 8 hilos (+10%). El procesamiento de prompt en esa misma maquina es de ~31 t/s.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se detallan en la informacion disponible.
- Compatibilidad con llama.cpp mediante `llama-server` y flag `--jinja`, lo que habilita plantillas de chat y, previsiblemente, tool calling si la plantilla del modelo base lo soporta (no confirmado en la documentacion).
- Uso como agente a traves del comando `vyce agent`, segun la model card.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local sin GPU: con 5,33 GB en disco y el modo de decodificacion descrito, el modelo puede ejecutarse en portatiles con CPU de 4 nucleos y 8 hilos, cubriendo chat multi-turno con contexto moderado (8192 tokens en el ejemplo del autor).
- Prototipado de agentes en estaciones de trabajo modestas: el comando `vyce agent` y la integracion con `llama-server --jinja` permiten montar bucles de razonamiento multi-paso sin infraestructura cloud.
- Evaluacion de modelos MoE en entornos con restricciones de memoria: util para investigadores que quieran comparar el comportamiento de un MoE de 15B/2,5B activos frente a modelos densos de 7-8B en el mismo hardware.
- Generacion de codigo asistida en equipos de desarrollo con recursos limitados: el formato GGUF y la compatibilidad con llama.cpp permiten integrarlo en editores o scripts locales, aunque la precision de la cuantizacion IQ2_S debe validarse en cada caso.
- Despliegue en entornos air-gapped: al ser un unico fichero GGUF con licencia Apache-2.0, puede distribuirse e instalarse en maquinas sin acceso a internet ni a servicios de inferencia externos.
- Servicio de texto de baja concurrencia: con ~7,6 t/s de decodificacion en CPU, es adecuado para uso individual o pocos usuarios simultaneos, no para cargas de produccion de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento documentados son mediciones de inferencia del autor en CPU:

| Metrica | Valor | Hardware |
|---|---|---|
| Decodificacion (4 hilos) | ~6,9 t/s | Intel i5-1145G7 (4C/8T, DDR4) |
| Decodificacion (8 hilos) | ~7,6 t/s | Intel i5-1145G7 (4C/8T, DDR4) |
| Procesamiento de prompt | ~31 t/s | Intel i5-1145G7 (4C/8T, DDR4) |
| Tamano del fichero | 5,33 GB (2,84 bpw) | — |

## Requisitos de hardware

- VRAM/RAM estimada: al menos ~6 GB libres para cargar el fichero de 5,33 GB mas el contexto y las cachés KV. Con `-ctk q8_0 -ctv q8_0` y `-c 8192` (configuracion del ejemplo) el consumo adicional de caché es reducido.
- GPU recomendadas: no especificadas en la informacion disponible. El autor documenta principalmente ejecucion en CPU.
- GPU de consumo: con 5,33 GB, el modelo cabe en GPUs de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), aunque no hay mediciones publicadas de rendimiento en GPU para esta cuantizacion.
- Opciones de despliegue: llama.cpp (`llama-server`), la herramienta vyce (`vyce chat`, `vyce agent`) y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la documentacion.
- Latencia y throughput: ~6,9-7,6 t/s de decodificacion y ~31 t/s de prompt en CPU Intel i5-1145G7; sin datos para GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de esta cuantizacion, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (IQ2_S, esta ficha) | 15B / ~2,5B | No disponible | Apache-2.0 | GGUF |
| MiniCPM5-15B-A2.5B (base, openbmb) | 15B / ~2,5B | No disponible | Apache-2.0 | No disponible en la informacion |
| Modelos densos de 7-8B | 7-8B / 7-8B | Variable | Variable | Multiples |

La comparacion con alternativas concretas (por ejemplo, modelos MoE de tamano similar de otros fabricantes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_S (2,84 bpw) es agresiva; el propio autor descarta precisiones menores por producir texto incoherente, lo que sugiere que la calidad puede degradarse frente al modelo base en tareas sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la documentacion.
- Idiomas soportados no documentados; no se puede garantizar un buen rendimiento en castellano sin evaluacion previa.
- Longitud de contexto maxima no confirmada; el ejemplo usa 8192 tokens, pero el limite real del modelo base no se especifica.
- Rendimiento en CPU modesto (~7,6 t/s), insuficiente para aplicaciones interactivas de alta concurrencia o generacion larga en tiempo real.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los terminos del repositorio original de OpenBMB.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y sin validacion comunitaria.
- No hay datos de benchmarks que permitan verificar la calidad frente al modelo sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vycecrash/minicpm5-15b-a2.5b-iq2-vyce
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio GGUF original (maternion): https://huggingface.co/maternion/MiniCPM5-15B-A2.5B-GGUF
- Herramienta vyce: https://github.com/vycecrash
