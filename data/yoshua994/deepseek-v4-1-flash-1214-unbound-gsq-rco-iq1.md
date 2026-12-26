# yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 es una cuantizacion comunitaria en formato GGUF y Basalt del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario yoshua994 el 23 de diciembre de 2026. Se trata de una variante "Unbound" (superposicion que modifica el comportamiento de rechazo del modelo base) cuantizada a IQ1 mediante el esquema GSQ-RCO, pensada para desplegar un modelo MoE de gran tamano en dos GPU consumer de 16 GB (RTX 5070 Ti Blackwell) apoyandose en 64 GB de RAM del sistema y un SSD NVMe local.

El modelo es multimodal (pipeline image-text-to-text), incorpora una tabla Engram cuantizada a IQ4_NL, un proyector de vision en BF16 y un drafter de decodificacion especulativa DSpark en MXFP8/MXFP4 para acelerar la generacion. El repositorio ocupa 474,5 GB e incluye dos formatos excluyentes: un pack Basalt de dos ficheros (237,20 GB) y ficheros GGUF de seis shards mas dos acompanantes (237,28 GB).

Su relevancia radica en que demuestra inferencia practica de un MoE de ~748.000 millones de parametros con vision y contexto configurado de 262.144 tokens sobre hardware de consumo, a costa de cuantizacion con perdida (IQ1) y trafico continuo de disco durante la generacion. La licencia es "other" con nombre mit-and-apache-2-0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (mixture-of-experts), multimodal (vision), decodificacion especulativa DSpark y tabla Engram |
| Parametros totales | 748.494.643.824 (~748,5 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado en el servidor Basalt; el ejemplo de llama.cpp usa 4.096) |
| Tipos de cuantizacion | IQ1 (backbone, esquema GSQ-RCO), IQ4_NL (tabla Engram), BF16 (proyector de vision), MXFP8 y MXFP4 (drafter DSpark), KV en FP8/FP4 comprimido |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: mit-and-apache-2-0) |
| Formato de pesos | GGUF (6 shards + mmproj BF16 + drafter DSpark) y Basalt (pack de 2 ficheros) |

## Arquitectura y entrenamiento

La model card describe el modelo como un mixture-of-experts derivado de DeepSeek-V4.1-Flash-1214, con una superposicion comunitaria "Unbound" de nokeep.ai que modifica el comportamiento de rechazo del modelo base. Sobre esa base, ISTA-DASLab publico tensores pre-cuantizados en esquema GSQ-RCO y esta ficha aplica una cuantizacion IQ1 adicional, combinando tensores pre-cuantizados con ediciones nativas codificadas por separado. El modelo incluye vision (proyector BF16, modo dinamico en el servidor Basalt), una tabla Engram separada de 103 GiB en IQ4_NL y un drafter de decodificacion especulativa DSpark en MXFP8/MXFP4 que, segun el pack Basalt, ocupa el menor consumo de memoria GPU de las tres variantes probadas.

Los detalles de preentrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. En cuanto al despliegue, el servidor Basalt en modo peer reparte capas entre dos GPU y memoria: en una prueba verificada, cada capa colocaba 53 expertos en la GPU 1, 172 en RAM y 159 en SSD, con 19 copias extra en cache por capa en la GPU 0; de 102,44 GiB de pesos de expertos, 42,4 GiB permanecian respaldados en SSD junto a la tabla Engram de 103 GiB. El motor usa filas nativas FP8 de ventana deslizante y FP4 comprimido para KV, enrutamiento completo del objetivo y DSpark verificado; el ajuste de 32 expertos aplica solo al drafter. No se activaron opciones adicionales con perdida en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 262.144 tokens de contexto configurado.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante proyector de vision BF16 en modo dinamico.
- Razonamiento extendido con opcion de modo de razonamiento (parametro `--reasoning` en llama-server; etiquetas think segun la practica habitual de la familia).
- Decodificacion especulativa integrada con drafter DSpark (ajustes de 64 expertos en el drafter o 32 expertos configurados).
- Cache de conversaciones en disco y reutilizacion de prefijos: una continuacion tras interrupcion reutilizo 16.554 tokens y produjo el primer token en 0,47 segundos.
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Asistente local con contexto muy largo: con 262.144 tokens configurados y cache de conversaciones, el modelo permite mantener sesiones extensas en local sin depender de servicios en la nube, redistribuyendo expertos entre GPU, RAM y SSD.
- Analisis de documentos extensos con imagenes: el soporte image-text-to-text permite combinar capturas, diagramas o escaneos con texto largo en una misma ventana, util para resumenes de informes tecnicos.
- Investigacion y evaluacion de cuantizaciones IQ1: la ficha documenta perplejidad en WikiText-2 inferior para la variante UD frente a GSQ-RCO, por lo que sirve como punto de partida para comparar esquemas de cuantizacion extrema en MoE grandes.
- Despliegue en estaciones de trabajo con dos GPU de 16 GB: configuracion orientada a dos RTX 5070 Ti con 64 GB de RAM y NVMe, util para laboratorios con hardware consumer que quieren probar modelos de ~748.000 millones de parametros.
- Experimentos con comportamiento de rechazo modificado: la superposicion Unbound permite estudiar el efecto de eliminar rechazos, util en investigacion de seguridad y alineamiento, siempre con evaluacion previa antes de exponerlo a usuarios.
- Procesamiento por lotes de prompts largos: las pruebas miden prefills sin cache de 15.435 tokens a 1.263-1.275 tokens/s, adecuado para tareas offline de resumen o extraccion sobre corpus extensos.
- Desarrollo de servidores de inferencia con decodificacion especulativa: los datos de DSpark (MXFP8 frente a Q8_0, rendimiento y memoria) sirven de referencia para elegir drafter en despliegues propios.

## Benchmarks y rendimiento

La model card incluye mediciones de servidor, no benchmarks academicos. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Medicion | Valor | Condiciones |
|---|---|---|
| Throughput en chat (Basalt, dos RTX 5070 Ti a 300 W) | 46,98 tokens/s | Prueba de comparacion GSQ-RCO IQ1 frente a UD IQ1 |
| Throughput en dos ejecuciones locales de chat | 43,5 y 45,8 tokens/s | A 300 W por tarjeta |
| Tiempo al primer token tras prompt de 16.384 tokens | 12,58 s | Basalt con drafter MXFP8 |
| Tiempo al primer token tras chat de 16.525 tokens | 13,07 s | Ejecucion local |
| Prefill sin cache de 15.435 tokens | 1.263 y 1.275 tokens/s | Dos ejecuciones |
| Primer token tras interrupcion (reutilizacion de 16.554 tokens) | 0,47 s | Cache de conversacion |
| Longitud maxima de chat alcanzada | 16.573 tokens | Prueba inicial |
| Perplejidad WikiText-2 | no disponible (inferior en UD que en GSQ-RCO segun la model card) | — |

En comparacion GSQ-RCO IQ1 frente a UD IQ1, GSQ-RCO fue la opcion mas rapida al servir: las dos ejecuciones GSQ superaron a las dos UD en las seis metricas estandar de throughput. En la prueba de tres vias DSpark, MXFP8 y Q8_0 fueron proximos en throughput y MXFP8 uso la menor memoria GPU.

## Requisitos de hardware

- VRAM: no se publica estimacion exacta, pero el despliegue validado usa dos GPU Blackwell de 16 GB (RTX 5070 Ti) en modo peer. Reserva de peer de 640 MiB, junto con 46 GiB de presupuesto residente y 3.072 MiB de reserva de RAM (`--ram-reserve-mib`), dejaron al menos 515 MiB libres en la GPU 1 y 4,27 GiB disponibles en RAM. Con reserva de 320 MiB, la GPU 1 bajo a 41 MiB libres en una conversacion larga.
- GPU recomendadas: dos RTX 5070 Ti de 16 GB para el pack Basalt. No hay datos para A100, H100 u otras GPU en la informacion disponible.
- Memoria del sistema: 64 GB de RAM junto con SSD NVMe local; durante la generacion continua el trafico de SSD (42,4 GiB de pesos de expertos respaldados en disco y tabla Engram de 103 GiB).
- Despliegue: servidor Basalt en modo peer (`--gpu 0,1 --gpu-mode peer --kv fp8 --max-context 262144 --spec 6 --draft-experts 32`), y llama-server con llama.cpp (commit cbe12fcefd) usando `--spec-type draft-dspark`, `--mmproj` y `--model-draft`. En llama.cpp se usan `mmap`, `--lazy-mode auto`, `-t 14 -tb 16 -c 4096 -b 1024 -ub 1024`.
- Riesgo de memoria: el servicio debe correr con swap desactivado y sin OOM kills; procesos ajenos al cgroup pueden seguir usando swap. Entregable de 237,20 GB (Basalt) o 237,28 GB (GGUF) exige almacenamiento rapido local y verificacion SHA256SUM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento servido |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 (esta ficha) | ~748,5 mil millones | 262.144 tokens configurados | IQ1 + IQ4_NL (Engram) + BF16 vision + DSpark MXFP8/MXFP4 | other (mit-and-apache-2-0) | 43,5-46,98 tokens/s en chat; 1.263-1.275 tokens/s en prefill |
| DeepSeek-V4.1-Flash-1214-Unbound UD IQ1 | no disponible | no disponible | IQ1 (variante UD) | no disponible | Inferior a GSQ-RCO en las seis metricas estandar; menor perplejidad WikiText-2 |
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | no disponible | no disponible | Pesos sin cuantizar | no disponible | no disponible |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO pre-cuantizado | no disponible | no disponible (origen de los tensores) |

## Limitaciones y advertencias

- La superposicion Unbound modifica el comportamiento de rechazo del modelo y el autor recomienda evaluarlo antes de exponerlo a usuarios; no debe desplegarse en produccion sin una auditoria de seguridad propia.
- La cuantizacion IQ1 es con perdida y afecta a la calidad; la perplejidad WikiText-2 es peor que en la variante UD IQ1.
- La cuantizacion IQ1 va asociada a gestores de expertos con trafico continuo de SSD, lo que puede degradar latencia y throughput con discos lentos o bajo carga.
- La instalacion exige almacenamiento NVMe rapido: 474,5 GB de repositorio y 237 GB por formato descargado; los dos formatos son excluyentes.
- La reserva de memoria debe calibrarse: con reservas pequenas se llego a 41 MiB libres en GPU 1; procesos fuera del cgroup pueden usar swap aunque el servicio no lo haga.
- Las pruebas son cortas y sin garantia para otros prompts o discos; los negocios deben medir su propio hardware.
- La licencia "other" con nombre mit-and-apache-2-0 puede implicar condiciones adicionales; revisar el fichero LICENSE completo antes de uso comercial.
- No hay datos sobre idiomas, sesgos ni capacidades de tool calling en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1
- DeepSeek-V4.1-Flash-1214 (base): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash-1214-Unbound (nokeep): https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound y https://nokeep.ai
- ISTA-DASLab GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Repositorio de modelos citado en la model card (mismo pack, otra cuenta): https://huggingface.co/keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/main/Basalt y .../tree/main/GGUF
- Commit concreto de los bytes GGUF: https://huggingface.co/keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/955c94692f1bdb36c7ea3a12a224b28583a16c07/GGUF
- Servidor Basalt: https://github.com/jesdga95/basalt/tree/cf65943e99c8f5b2316f374c3ab88b12bdcaf0d5
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4
