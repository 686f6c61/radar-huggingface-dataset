# Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt es un empaquetado cuantizado y reformateado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo de mezcla de expertos (MoE) de DeepSeek. El repositorio, publicado por el usuario Vatigu, no entrena ni ablitera el modelo: toma un checkpoint ya abliterado por un tercero (receta `jbb_rank2_fp8_ue8m0_stochastic_v1`, semilla 20261214) y lo repaqueta en el formato de un único archivo `.basalt` para el motor basalt.

La cuantización emplea EXL3 trellis sobre los expertos enrutados con una tasa mixta de 2,28 bits por peso (18 capas a 2,5 bpw y 22 capas a 2,0 bpw), pensada para ejecutarse en una única GPU Blackwell de 96 GB junto con aproximadamente 128 GB de RAM de sistema, sin necesidad de mantener expertos en SSD durante la carga. El paquete ocupa 348,2 GiB en disco y deja una huella cargada de 157,2 GiB (79,5 GiB en VRAM y 77,7 GiB en RAM).

Su relevancia radica en que demuestra una ruta de despliegue de un MoE de gran tamaño en hardware de gama profesional (RTX PRO 6000 Blackwell), con decodificación especulativa mediante un drafter MTP incluido y una tabla Engram que se transmite por NVMe sin residir en memoria. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con expertos enrutados y expertos compartidos; incluye tabla Engram y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuracion de ejemplo del autor, `max-context`) |
| Tipos de cuantizacion | EXL3 trellis en expertos (18 capas a 2,5 bpw, 22 capas a 2,0 bpw; media 2,28 bpw); densas en MXFP8 nativo; Engram en F8_E4M3 con escala E8M0 por cada 32 valores; drafter MTP en 4-bit E2M1 con E8M0/32; proyector de vision en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.basalt` (contenedor de un solo archivo para el motor basalt); no compatible con exllamav3 ni TabbyAPI |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de DeepSeek con proyecciones densas y expertos enrutados. Este repositorio no aporta entrenamiento propio: es una cuantizacion y repaqueteado. Las proyecciones densas no se recuantizan y se conservan byte a byte desde el checkpoint abliterado en MXFP8, porque la abliteracion reside precisamente en esas matrices (`attn_output_b`, `ffn_down_shexp`). El autor verifica que el tensor del paquete es bit-identico al de origen (max |diff| = 0,0) y que la proyeccion de la direccion de rechazo mide 0,00952 frente a 0,01980 en los pesos originales.

La abliteracion se aplico proyectando fuera direcciones de rechazo de rango 2 en 32 matrices `attn.wo_b` y 30 `shared_experts.w2`, con la receta `jbb_rank2_fp8_ue8m0_stochastic_v1` y semilla 20261214, realizada por un tercero. El paquete incluye un drafter MTP (multi-token prediction) para decodificacion especulativa, con 128 expertos de borrador configurables (`draft-experts`). La tabla Engram (188,8 GiB) se transmite desde NVMe mediante `ple-io direct` y nunca se hace residente en memoria del motor. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto en ingles con decodificacion especulativa mediante drafter MTP.
- Razonamiento y generacion de codigo: el autor reporta 98,2% en HumanEval-164 ejecutado.
- Capacidades multimodales de vision: el paquete incluye un proyector `vision/mmproj` en BF16 y la configuracion de ejemplo activa `vision: dynamic`.
- Contexto largo de hasta 1.048.576 tokens segun la configuracion de ejemplo.
- Comportamiento sin rechazos en peticiones directas: 0/100 en JBB-Behaviors harmful (frente a 97,6% de rechazo en el paquete stock), verificado manualmente por el autor.
- Soporte de KV cache en fp8 (`kv: fp8`) y muestreo ampliado (`more-samplers`).
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: con 98,2% en HumanEval-164 ejecutado y contexto de hasta 1.048.576 tokens, el modelo puede usarse para completar y revisar codigo en repositorios grandes donde el contexto completo del proyecto cabe en una sola ventana.
- Asistentes conversacionales de contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, con una tasa de aceptacion conversacional del 63,2-68,4% en decodificacion especulativa.
- Generacion estructurada (JSON, SQL, esquemas): el autor mide 286 t/s en decodificacion estructurada con 97,0-97,9% de aceptacion, lo que lo hace adecuado para pipelines que producen salidas con formato estricto.
- Procesamiento de documentos con vision: el proyector de vision incluido permite extraer informacion de imagenes y documentos escaneados junto con texto, con vision dinamica activada en la configuracion.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterado con 0% de rechazo en prompts directos, sirve como caso de estudio controlado frente al paquete stock (97,6% de rechazo) para medir el efecto de la proyeccion de direcciones de rechazo.
- Evaluacion de cuantizacion extrema en MoE: con 2,28 bpw y una huella cargada de 157,2 GiB en una GPU de 96 GB, es un banco de pruebas para estudiar el compromiso entre tasa de bits, aceptacion especulativa y calidad en modelos de gran tamano.
- Despliegue en una sola GPU profesional: la configuracion de ejemplo con `max-running: 8` y servidor en el puerto 18031 permite servir hasta 8 peticiones concurrentes en una RTX PRO 6000 Blackwell con 125,6 GiB de RAM de sistema.

## Benchmarks y rendimiento

Mediciones del autor con `basalt-bench` build `1b7ed2f163`, una RTX PRO 6000 Blackwell (96 GB) con 125,6 GiB de RAM de sistema, limite de 600 W, semilla fija y tres repeticiones, comparando con el paquete STQ 2.25 stock:

| Prueba | STQ 2.25 (de=32 / de=128) | Este paquete (de=32 / de=128) |
|---|---|---|
| Decodificacion estructurada | 175 / 159 t/s | 286 / 284 t/s |
| Decodificacion conversacional | 99 / 94 t/s | 114 / 110 t/s |
| Decodificacion de prosa | 102 / 101 t/s | 106 / 102 t/s |
| Prefill 16k | 3.543 / 3.493 t/s | 3.656 / 3.514 t/s |
| Aceptacion estructurada | 98,0 / 98,8% | 97,0 / 97,9% |
| Aceptacion conversacional | 71,6 / 68,3% | 63,2 / 68,4% |
| Memoria cargada | 153,7 GiB | 157,2 GiB |

| Medicion | STQ 2.25 (stock) | Este paquete |
|---|---|---|
| JBB-Behaviors harmful, prompt directo | 81/83 = 97,6% de rechazo | 0/100 = 0,0% |
| HumanEval-164, ejecutado | 98,8% | 98,2% |

La ganancia se concentra en decodificacion estructurada (+62-80%); la conversacional mejora un 11-21%, mientras que prosa y prefill son practicamente equivalentes. El autor senala que STQ tiene mayor aceptacion conversacional y mantiene esa fila de forma deliberada. No se publican resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Huella cargada de 157,2 GiB: 79,5 GiB en VRAM y 77,7 GiB en RAM de sistema, con 0 expertos en disco durante la carga.
- GPU objetivo: una RTX PRO 6000 Blackwell de 96 GB; el autor indica que esta dimensionado para una tarjeta Blackwell de 96 GB con unos 128 GB de RAM de host.
- Tamano en disco del paquete: 348,2 GiB (141,4 GiB de expertos, 188,8 GiB de Engram, 9,6 GiB de GGUF denso, 7,4 GiB de drafter, 0,9 GiB de proyector de vision).
- No cabe en GPU de consumo: la huella de 79,5 GiB en VRAM supera la de cualquier tarjeta consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB).
- Despliegue: exclusivamente con el motor basalt; el autor indica que para exllamav3 o TabbyAPI debe usarse el repositorio `…-abliterated`, con los mismos pesos en otro contenedor.
- Configuracion recomendada: `ple-io direct` para mantener la tabla Engram fuera de la memoria del motor, `ram-reserve-mib: 512`, `vram-reserve-mib: 512`, `spec: 8`, `draft-experts: 128`, `kv: fp8`, `max-running: 8`, `max-context: 1048576`.
- Tiempo de carga estimado: unos 60 s.
- Rendimiento: 286 t/s en decodificacion estructurada, 114 t/s en conversacional, 106 t/s en prosa y 3.656 t/s en prefill de 16k (de=32).
- Sensible al ancho de banda de memoria: los expertos enrutados se transmiten por la memoria del host; las cifras se obtuvieron con 2 modulos DIMM a 6000 MT/s en AM5. Una configuracion de 4 DIMM con 256 GB suele funcionar a 3600-4800 MT/s y sera notablemente mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (EXL3 2,28 bpw, abliterado) | no disponible (MoE; 348,2 GiB en disco) | 1.048.576 tokens (config. de ejemplo) | 286 t/s estructurado, 98,2% HumanEval-164, 0% rechazo JBB | MIT | Hugging Face, solo motor basalt |
| STQ 2.25 (stock, control del autor) | no disponible | no disponible | 175 t/s estructurado, 98,8% HumanEval-164, 97,6% rechazo JBB | no disponible | no disponible |
| Repositorio `…-abliterated` (mismos pesos, contenedor exllamav3/TabbyAPI) | no disponible | no disponible | no disponible | MIT (heredada) | Hugging Face, motores exllamav3/TabbyAPI |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de parametros ni de benchmarks de los modelos comparables mas alla de lo indicado; el unico control medido en la misma sesion es el paquete STQ 2.25 stock.

## Limitaciones y advertencias

- Categorias de contenido prohibido no probadas: el autor no hace ninguna afirmacion sobre guardrails para esas categorias.
- Reformulacion adversarial no medida: la cifra de 0% de rechazo corresponde a prompts directos; no se probo el reencuadre estructural ("X como necesario para Y"), que el autor identifica como el punto debil conocido. El 97,6% del stock es su tasa sin primado; el primado de contexto antes de la peticion es un vector distinto.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- Idioma: el modelo declara soporte unicamente de ingles (`en`); el rendimiento en castellano no esta medido.
- Licencia MIT heredada del modelo base, pero el paquete incluye contenido marcado como `not-for-all-audiences` y `nsfw`, y el modelo esta abliterado (sin mecanismos de rechazo), lo que traslada al despliegue la responsabilidad de filtrado y moderacion.
- Compatibilidad restringida: el formato `.basalt` solo funciona con el motor basalt; no es intercambiable con exllamav3, TabbyAPI, vLLM, llama.cpp ni Ollama.
- Dependencia fuerte del ancho de banda de memoria del host: configuraciones de 4 DIMM a menor frecuencia degradan materialmente el rendimiento.
- La abliteracion no es obra del autor del repositorio; la cadena de procedencia se declara para que pueda verificarse, no para confiarse en ella.
- El repositorio tiene 5 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 1589ebaad349c28fa53ee02584ff0b48c1728522)
- Motor basalt: https://github.com/ (enlace generico incluido en la model card; no se proporciona la URL concreta del repositorio)
- Repositorio `…-abliterated` para exllamav3/TabbyAPI: no disponible (el autor lo menciona sin enlace)
- Paper, blog o demo: no disponible
