# samcharles93/MiniCPM5-15B-A2.5B-MCF

## Resumen

MiniCPM5-15B-A2.5B-MCF es una cuantizacion del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB. El modelo original cuenta con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, disenado para generacion de texto y conversacion en ingles y chino bajo licencia Apache 2.0. Esta variante concreta, publicada por el usuario samcharles93, empaqueta los pesos en el formato propietario MCF (Model Container Format) para su uso con el runtime Mantle.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un MoE de 15B en hardware de consumo: la cuantizacion mixta reduce el modelo de 27,96 GiB en BF16 a 8,77 GiB, manteniendo los expertos en RAM del sistema y el tronco denso en VRAM. Segun las mediciones del autor, la perdida de calidad es moderada (KL medio de 0,0338, 89,43% de acuerdo top-1 frente al BF16) y el rendimiento en decodificacion mejora de 6,3 a 9,7 tokens por segundo en una RTX 3060.

No obstante, conviene subrayar que se trata de un artefacto de cuantizacion de terceros, no del modelo oficial, y que depende de un formato y un runtime no estandar (Mantle/MCF), lo que limita su interoperabilidad con el ecosistema habitual (llama.cpp, vLLM, Ollama, TGI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 15B (heredado del modelo base) |
| Parametros activos | 2,5B (heredado del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: `nq4-32` (expertos MoE enrutados), `q8` (tronco denso, shared experts, lm_head), `bf16` (embeddings, RMSNorms, routers), `f32` (sesgos de correccion de routers) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (`aligned64`), fichero unico `MiniCPM5-15B-A2.5B.nq4-32-q8.mcf` de 8,77 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 15B parametros totales y 2,5B activos por token. La model card de esta cuantizacion revela detalles estructurales concretos: 28 capas (0 a 27), con 160 expertos enrutados por capa en las capas 1 a 27, un experto compartido (`shared_experts`) por capa, y un router con `gate.weight` y `e_score_correction_bias` por capa. La capa 0 mantiene un MLP denso. En total, el contenedor incluye 13.269 tensores.

El proceso de cuantizacion recoge una senal de importancia de activaciones mediante `mantle probe` sobre 1.024 tokens (chunk de 256, 64 filas muestreadas de texto de codigo y agentes) para decidir la asignacion de precision. Los 12.960 tensores de expertos enrutados se cuantizan a `nq4-32` (7,12 GiB), el tronco denso a `q8` (1,12 GiB), y se preservan en `bf16` los embeddings, las 57 RMSNorms y los 27 pesos de router (527,10 MiB), con los sesgos de correccion en `f32`. No se dispone de informacion en la model card sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Generacion de codigo (la senal de importancia de la cuantizacion se recogio sobre texto de codigo y agentes, lo que sugiere uso previsto en ese dominio).
- Razonamiento general propio de un modelo de 15B con 2,5B activos.
- Capacidad de ejecucion en hardware de consumo gracias a la separacion entre tronco denso (VRAM) y expertos (RAM).
- Verificacion de integridad criptografica mediante manifiesto BLAKE3 (`integrity.v1`).
- No hay informacion disponible sobre tool calling, function calling, modo thinking, vision, audio ni capacidades de agente multi-paso en la model card proporcionada.

## Casos de uso

- Asistencia de codigo en estaciones de trabajo con GPU de gama media: el modelo puede generar y completar codigo en local en una RTX 3060, ya que el tronco denso y la cache KV caben en 1,78 GiB de VRAM y los expertos se transmiten desde RAM (7,22 GiB de RSS del host).
- Prototipado de agentes de codigo en entornos sin conexion: al ejecutarse integramente en local con Mantle, permite iterar sobre pipelines de generacion sin enviar datos a servicios externos.
- Despliegue en equipos con 16 GiB de RAM y GPU de 8-12 GiB: el contenedor de 8,77 GiB y el RSS medido de 8,39-8,99 GiB lo hacen viable en portatiles y workstations modestas.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran reproducir las metricas de calidad (KL, acuerdo top-1, PPL) frente al BF16 usando `mantle compare`.
- Generacion de texto bilingue ingles-chino en aplicaciones de documentacion tecnica o atencion al cliente en esos dos idiomas.
- Pruebas de integridad y cadena de suministro de modelos: el manifiesto BLAKE3 permite verificar que los pesos descargados no han sido alterados antes de desplegarlos.

## Benchmarks y rendimiento

Calidad de la cuantizacion medida con `mantle compare` frente al contenedor BF16 sobre 511 posiciones de siguiente token de prosa tecnica no vista (PPL de referencia 13,6245):

| Variante | KL medio | KL mediana | KL p99 | KL max | Acuerdo top-1 | PPL del modelo |
|---|---:|---:|---:|---:|---:|---:|
| `nq4-32-q8` | 0,03383 | 0,01719 | 0,26014 | 0,76212 | 89,43% | 13,4429 |

Rendimiento medido con `mantle benchmark --backend cuda --cache-type q8 --warmup 1 --runs 2 -n 64` en una NVIDIA RTX 3060 de 12 GiB con Intel Core i7-6700K (8 hilos, AVX2):

| Variante | Tamano | Prompt corto | Prompt largo (~260 tok) | Decodificacion (corto / largo) | RSS del host (corto / largo) | VRAM | Carga |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 base | 27,96 GiB | 29,6 tok/s | 75,7 tok/s | 6,31 / 6,23 tok/s | 23,79 / 27,16 GiB | 2,64 GiB | 15,32 s |
| `nq4-32-q8` | 8,77 GiB | 43,4 tok/s | 74,5 tok/s | 9,72 / 9,76 tok/s | 8,39 / 8,99 GiB | 1,78 GiB | 0,76 s |

Desglose de VRAM para `nq4-32-q8`: 1,60 GiB de pesos en GPU, 63 MiB de cache KV en q8 y 7,22 GiB de expertos MoE residentes en RAM del host. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,78 GiB en la configuracion medida (1,60 GiB de pesos + 63 MiB de cache KV q8), con 7,22 GiB de expertos en RAM del host.
- RAM del sistema: 8,39-8,99 GiB de RSS medido; se recomienda al menos 12-16 GiB para margen.
- GPU validadas: NVIDIA RTX 3060 de 12 GiB (unica configuracion reportada). No hay datos para A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: si, con el esquema de streaming de expertos desde RAM; no cabe integramente en VRAM de una GPU de 12 GiB.
- Opciones de despliegue: exclusivamente el runtime Mantle (backend `cuda` o `auto`); no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: 9,72-9,76 tok/s en decodificacion y 43,4-74,5 tok/s en prefill segun longitud de prompt, en la RTX 3060 medida. Tiempo de carga de 0,76 s.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-MCF (esta ficha) | 15B / 2,5B | no disponible | Apache 2.0 | MCF (Mantle) | Hugging Face, runtime Mantle |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face, ecosistema estandar |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos MoE de la misma categoria no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato (MCF frente a pesos estandar) y el tamano (8,77 GiB frente a 27,96 GiB en BF16), con una perdida de calidad medida de KL medio 0,0338.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no una publicacion oficial de OpenBMB; la calidad y el mantenimiento dependen del autor samcharles93.
- La perdida de calidad es medible: 89,43% de acuerdo top-1 y KL maximo de 0,76212 en algunas posiciones, lo que puede afectar a tareas sensibles a la precision (matematicas, codigo critico).
- Dependencia total del runtime Mantle y del formato MCF: no es compatible con herramientas estandar como llama.cpp, vLLM, Ollama o TGI, lo que complica su integracion en produccion.
- Solo se han validado dos idiomas (ingles y chino); no hay soporte documentado para castellano.
- No hay informacion sobre sesgos, riesgo de alucinacion, contexto maximo ni restricciones adicionales de la licencia Apache 2.0 mas alla de las habituales.
- El rendimiento medido corresponde a una unica configuracion de hardware (RTX 3060 12 GiB + i7-6700K); los numeros pueden variar sustancialmente en otros equipos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/samcharles93/MiniCPM5-15B-A2.5B-MCF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio Mantle: https://github.com/samcharles93/mantle
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
