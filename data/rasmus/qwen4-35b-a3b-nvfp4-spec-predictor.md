# RASMUS/qwen4-35b-a3b-nvfp4-spec-predictor

## Resumen

Qwen4-35B-A3B-NVFP4 Speculative Route Predictors es un conjunto de checkpoints auxiliares (no un modelo de lenguaje completo) desarrollado por el usuario RASMUS para el motor de inferencia Augur. Su funcion es predecir que expertos de la mezcla (MoE) del modelo base Qwen4-35B-A3B-NVFP4 van a ser necesarios en los siguientes pasos de decodificacion, de modo que Augur pueda gestionar de forma anticipada la memoria de los expertos y mantener el modelo en GPUs de consumo de 16 GB o mas mediante offloading selectivo.

El modelo base sobre el que operan estos predictores es Qwen4-35B-A3B-NVFP4, un transformer MoE con 40 capas y 256 expertos por capa (10.240 expertos en total) que pesa 43,7 GiB en formato NVFP4, combinado con el cabezal de decodificacion especulativa Dflash2 con k=7. Los checkpoints v3 mejoran la prediccion de rutas de expertos incorporando trayectorias de 1.024 tokens y conversaciones multi-turno de cuatro turnos, lo que reduce las copias de demanda en vivo durante builds de codigo largos.

La relevancia practica reside en que, segun los datos del autor, el predictor v3_h8_w1024 reduce las copias de demanda en vivo en un 11,8% (de 46,90 a 41,37 por paso) en una RTX 4080 de 16 GB con contexto de 24k, sin perdida de calidad (0 AL loss). El repositorio ocupa 1,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de rutas MoE sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | No disponible (los checkpoints pesan entre 367,1 MB y 380,8 MB) |
| Parametros activos | No disponible (modelo base con 3B activos segun nomenclatura A3B) |
| Longitud de contexto | 24k tokens en las pruebas del autor (contexto del modelo base: no disponible) |
| Tipos de cuantizacion | NVFP4 para los pesos del modelo base; los predictores se distribuyen en .pt (PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch); modelo base en NVFP4 |

## Arquitectura y entrenamiento

Los checkpoints son predictores de rutas de expertos para un transformer MoE de 40 capas con 256 expertos por capa. En lugar de predecir tokens, aprenden que expertos seran demandados en los proximos pasos de verificacion (future_steps=8) y con que anchura (width=1024 en v3_h8_w1024, width=512 en las variantes compactas), para que el motor Augur pueda precargarlos o desalojarlos de la GPU antes de que se necesiten. Se combinan con la decodificacion especulativa Dflash2 (k=7) del modelo base.

El entrenamiento se realizo sobre trazas de verificacion recogidas en ejecucion real: la version v3 usa 8.993 trazas y 729.644 pasos de verificacion, incluyendo trayectorias cortas, largas de 1.024 tokens y multi-turno de cuatro turnos en vivo. La version v2_h8, usada en la demo publica, se entreno con 6.000 trazas y 304.000 pasos. No se especifica si hubo RLHF, DPO ni la composicion exacta del dataset mas alla de estas trazas.

## Capacidades

- Prediccion de rutas de expertos MoE para los 8 pasos siguientes (future_steps=8).
- Eviction y admission-gating de expertos en memoria GPU (checkpoints de eviction aprendida).
- Integracion con decodificacion especulativa Dflash2 con k=7.
- Funcionamiento con offloading de expertos en GPUs de 16 GB o mas.
- Soporte de graph prediction y hybrid 3-way en el motor Augur (variables FREETOKEN_SPEC_PREDICT_GRAPH, FREETOKEN_SPEC_HYBRID_3WAY).
- Descarga automatica desde Hugging Face mediante la variable FREETOKEN_SPEC_PREDICTOR=auto.
- No es un modelo generativo: no produce texto, codigo ni respuestas; su capacidad es exclusivamente la gestion predictiva de memoria.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en GPUs de consumo: el predictor permite mantener un MoE de 43,7 GiB en una RTX 4080 de 16 GB gestionando que expertos residen en VRAM en cada paso, con 103,5-121,2 tok/s de decodificacion en demos agenticas.
- Codificacion agentica en produccion: con contexto de 24k y builds de codigo de hasta 1.024 tokens, el predictor v3 reduce las copias de demanda en vivo un 11,8%, lo que se traduce en menor latencia por paso en pipelines de generacion de codigo.
- Servidores de inferencia con presupuesto de VRAM ajustado: combinado con FREETOKEN_PIN_BUDGET_GB=44, permite fijar un presupuesto de memoria y delegar en el predictor la seleccion de expertos a mantener.
- Investigacion sobre offloading de MoE: los checkpoints sirven como referencia reproducible para estudiar politicas de eviction aprendidas frente a LRU (el autor reporta +19,5% a +21,3% de throughput frente a Plain LRU en 72 peticiones controladas).
- Evaluacion de decodificacion especulativa: permite medir el impacto de la prediccion de rutas en la tasa de aceptacion de tokens especulativos con Dflash2 k=7.
- Prototipado de asistentes multi-turno: la version v3 incorpora trazas de conversaciones de cuatro turnos, adecuada para cargas con historial conversacional largo.
- Benchmarking de hardware consumer: el autor publica resultados en RTX 4080 de 16 GB con 64 GB de RAM, utiles como referencia para validar configuraciones similares.

## Benchmarks y rendimiento

| Metrica | v2_h8 | v3_h8_w1024 | Contexto |
|---|---|---|---|
| Decodificacion en vivo (Pi Snake) | 103,5-121,2 tok/s | No disponible | RTX 4080 16 GB, 3.800 slots GPU |
| E2E Pi Snake | 101,3 tok/s en 38,3 s (vs 83,6 s con MTP offload) | No disponible | 2,21x decodificacion / 2,16x E2E |
| OpenCode (72 peticiones controladas) | 87,6 tok/s (+19,5% vs LRU) | No disponible | 3.800 slots identicos |
| Pi | 76,8 tok/s (+20,7% vs LRU) | No disponible | 3.800 slots identicos |
| Tier 1 | 108,9 tok/s (+21,3% vs LRU) | No disponible | 3.800 slots identicos |
| Fallos offline en 3.800 slots | Referencia | -4,2% a -7,8% | Suites largas y multi-turno (6/6 vs v2_h8) |
| Copias de demanda en vivo | 46,90 dc/paso | 41,37 dc/paso (-11,8%) | Builds de codigo max_tokens=1024 |

## Requisitos de hardware

- VRAM: 16 GB o mas para el modelo base completo con offloading de expertos; el autor valida en RTX 4080 de 16 GB.
- RAM del sistema: 64 GB recomendados segun la configuracion de referencia del autor.
- GPUs validadas: RTX 4080 16 GB. No se publican pruebas en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, en RTX 4080 de 16 GB con 24k de contexto y 100% lossless.
- Despliegue: motor Augur (https://github.com/R4ZZ3/Augur) con variables de entorno FREETOKEN_SPEC_*; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 103,5-121,2 tok/s de decodificacion en vivo en RTX 4080 con la configuracion indicada.
- Presupuesto de memoria configurable mediante FREETOKEN_PIN_BUDGET_GB (44 GB en el ejemplo del autor).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 Speculative Route Predictors (este) | Predictor de rutas MoE | No disponible (checkpoints de 367-381 MB) | 24k en pruebas | Apache 2.0 | Hugging Face, 0 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Modelo base MoE NVFP4 | 35B totales / 3B activos | No disponible | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Modelo base con decodificacion especulativa | 35B totales / 3B activos | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos base ni de predictores alternativos de terceros en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; solo predice rutas de expertos para el motor Augur.
- Dependencia total del motor Augur y de las variables FREETOKEN_SPEC_*; no funciona con otros runners sin adaptacion.
- Validado unicamente en RTX 4080 de 16 GB con 64 GB de RAM y 24k de contexto; el comportamiento en otras GPUs o contextos mayores no esta documentado.
- Los resultados de rendimiento proceden del autor y de demos propias; no hay evaluacion independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- Idiomas soportados no disponibles; al no ser generativo, la cobertura linguistica depende del modelo base.
- Riesgo de alucinacion no aplicable en sentido estricto, pero una prediccion de rutas erronea puede provocar fallos de cache o desalojo de expertos necesarios, con impacto en latencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor Augur tienen sus propias condiciones, no detalladas en la informacion disponible.
- Los checkpoints se distribuyen en .pt (PyTorch), lo que requiere cargarlos con torch y confiar en el codigo del repositorio; conviene verificar los SHA-256 publicados.

## Enlaces

- Hugging Face: https://huggingface.co/RASMUS/qwen4-35b-a3b-nvfp4-spec-predictor
- Motor Augur: https://github.com/R4ZZ3/Augur
- Modelo base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
