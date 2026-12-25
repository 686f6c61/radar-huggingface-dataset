# strata-engine/Hy4.1-Flash-Strata

## Resumen

Hy4.1-Flash-Strata es un repositorio de ficheros complementarios (no de pesos principales) publicado por strata-engine para ejecutar el modelo multimodal Tencent Hy4.1-Flash con el motor de inferencia Strata. El paquete contiene dos artefactos en formato GGUF: un borrador especulativo DFly2.1 cuantizado en Q8_0 (907,8 MB) y un codificador de vision en BF16 (971,8 MB) con prefijo `mmproj`. Los pesos principales cuantizados del modelo base no estan aqui, sino en el repositorio `AngelSlim/Hy4.1-flash-GGUF` (variantes IQ2_CH, IQ2_AH y Q4_K_M).

El modelo base, `tencent/Hy4.1-flash`, es un modelo de la familia Hy de Tencent con pipeline `image-text-to-text`. Los metadatos del Hub declaran 852.115.240 parametros de pesos completos y un tamano de repositorio de 1,9 GB, coherente con el total de los dos ficheros incluidos. La propuesta de este repositorio es acelerar la decodificacion de forma sin perdida (paridad de salida 100 % bit-exacta segun la model card) y anadir comprension de imagenes sobre hardware de consumo, con rutas verificadas para CUDA, HIP, Metal y SYCL.

Su relevancia radica en el despliegue local: la combinacion de decodificacion especulativa sin perdida con un codificador visual en BF16 que puede ejecutarse en CPU cuando la VRAM discreta es inferior a 22 GB reduce la barrera de hardware para un modelo multimodal. La licencia (Tencent HY License, etiquetada como `other`) y la disponibilidad de endpoints compatibles OpenAI son factores a evaluar antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base multimodal con codificador de vision BF16 y borrador especulativo DFly2.1) |
| Parametros totales | 852.115.240 (metadatos del Hub; no se especifica si incluye los ficheros complementarios) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (borrador DFly2.1), BF16 (codificador de vision), IQ2_CH, IQ2_AH y Q4_K_M en los pesos principales (repositorio AngelSlim/Hy4.1-flash-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Tencent HY License (etiquetada como `other`, `tencent-hy-license`) |
| Formato de pesos | GGUF (pesos principales, borrador especulativo y `mmproj`) |
| Tamano del repositorio | 1,9 GB |
| Pipeline | image-text-to-text |
| Compatibilidad de endpoints | `endpoints_compatible` (API compatible con OpenAI segun la documentacion de Strata) |

Ficheros incluidos:

| Fichero | Tamano | Bytes exactos | Proposito | SHA-256 |
|---|---|---|---|---|
| `Hy4.1-flash-DFly2.1-Q8_0.gguf` | 907,8 MB (0,85 GiB) | 907.787.200 | Borrador especulativo Q8_0 para generacion mas rapida sin perdida | `bfb88abf8474e5644080265ba4033d78e2c083beaf51155cb14d1c8c2d8bc48b` |
| `mmproj-Hy4.1-flash-bf16.gguf` | 971,8 MB (0,91 GiB) | 971.849.088 | Codificador de vision BF16 para comprension de imagenes | `1cd7c3b974424f76381ca7ccbf9f896adc6ee87cc0df5c2cf7c6f9e3b8cd2658` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `tencent/Hy4.1-flash`: no se especifica si es un transformer denso, un transformer con mezcla de expertos, un modelo hibrido con atencion lineal o una combinacion con capas recurrentes. Tampoco se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

Lo que si documenta este repositorio es la capa de aceleracion y multimodalidad. El fichero `Hy4.1-flash-DFly2.1-Q8_0.gguf` implementa un borrador (drafter) del metodo DFly2.1 para decodificacion especulativa: propone varios tokens candidatos que el modelo principal verifica en una sola pasada, manteniendo la salida identica bit a bit (100 % de paridad segun la model card). El fichero `mmproj-Hy4.1-flash-bf16.gguf` es el proyector y codificador de vision en BF16 que permite convertir imagenes en representaciones consumibles por el modelo de lenguaje.

Ambos ficheros se convierten directamente de la publicacion oficial `tencent/Hy4.1-flash` y conservan la misma licencia. Strata los descubre y adjunta automaticamente si se colocan en el mismo directorio que los fragmentos `Hy4.1-flash-*.gguf`, y verifica cada fichero contra su checksum SHA-256 fijado. La model card indica que la ruta de vision se ejecuta en CPU (0 VRAM) en GPUs discretas de menos de 22 GB y en GPU en tarjetas de 24 GB o mas y en sistemas de memoria unificada, con opcion de forzar el modo mediante `--vision-mode cpu|gpu`.

## Capacidades

- Generacion de texto multimodal: el pipeline es `image-text-to-text`, por lo que acepta imagenes junto con instrucciones en lenguaje natural.
- Comprension de imagenes: proporcionada por el codificador de vision BF16 incluido en este repositorio.
- Decodificacion especulativa sin perdida: genera texto mas rapido que la decodificacion autoregresiva estandar con paridad bit-exacta, gracias al borrador DFly2.1 Q8_0.
- Compatibilidad con endpoints OpenAI: etiqueta `endpoints_compatible`; la documentacion de Strata indica que expone una API compatible en `http://127.0.0.1:8080/v1` para conectar clientes como Cursor o Claude Code.
- Ejecucion multiplataforma: soporte verificado para NVIDIA (CUDA), AMD (HIP), Apple Silicon (Metal) e Intel Arc (SYCL).
- Modo de vision configurable: ejecucion en CPU o GPU segun la VRAM disponible (`--vision-mode cpu|gpu`).
- Razonamiento extendido, tool calling, uso de agentes, soporte multilingue explicito y modo de pensamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de analisis de imagenes: el modelo puede recibir una captura de pantalla o un diagrama y responder preguntas sobre el contenido. El codificador BF16 incluido permite ejecutar la parte visual en CPU en equipos con menos de 22 GB de VRAM, lo que habilita el caso en portatiles y estaciones sin GPU dedicada grande.
- Programacion asistida con contexto visual: al exponer una API compatible con OpenAI, el modelo puede conectarse como proveedor local en entornos como Cursor y recibir capturas de interfaz, errores de consola o diagramas de arquitectura para generar codigo o explicaciones.
- Generacion de descripciones y alt-text para catalogos de imagenes: el pipeline `image-text-to-text` permite procesar lotes de imagenes para producir descripciones textuales; la decodificacion especulativa reduce el coste por peticion respecto a una decodificacion autoregresiva convencional.
- Analisis de documentos escaneados y formularios: combinando imagen y texto, el modelo puede extraer campos, resumir facturas o responder preguntas sobre fotografias de documentos, ejecutandose en local para no enviar material sensible a la nube.
- Prototipado de aplicaciones multimodales en local: la API en `127.0.0.1:8080/v1` permite integrar el modelo en scripts de pruebas y validar flujos de chat con imagen sin depender de un servicio externo.
- Inferencia en Apple Silicon o Intel Arc: las rutas Metal y SYCL verificadas permiten usar el modelo en Macs y equipos con GPU Intel Arc, escenarios donde la mayoria de los stacks de inferencia no ofrecen soporte equivalente.
- Despliegue en produccion con presupuesto de VRAM ajustado: las variantes IQ2_CH, IQ2_AH y Q4_K_M de los pesos principales, junto con la ruta de vision en CPU, permiten ajustar el consumo de memoria al hardware disponible en cada nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma una paridad de salida del 100 % bit-exacta para la decodificacion especulativa DFly2.1 respecto a la decodificacion sin drafter, sin cifras de MMLU, HumanEval, GSM8K ni de ganancia de throughput (tokens por segundo).

## Requisitos de hardware

- VRAM del borrador especulativo: el fichero Q8_0 ocupa 907,8 MB y debe residir en memoria durante la generacion junto con los pesos principales.
- VRAM del codificador de vision: 971,8 MB en BF16 si se ejecuta en GPU; 0 VRAM si se ejecuta en CPU.
- Modo de vision automatico: en GPUs discretas con menos de 22 GB la model card indica ejecucion en CPU por defecto; en GPUs de 24 GB o mas y en sistemas de memoria unificada se ejecuta en GPU. Se puede forzar con `--vision-mode cpu|gpu`.
- Pesos principales: no consultados en este repositorio; deben descargarse de `AngelSlim/Hy4.1-flash-GGUF` en IQ2_CH, IQ2_AH o Q4_K_M segun el presupuesto de memoria.
- GPU recomendadas: no disponible de forma explicita. La model card cita compatibilidad verificada con NVIDIA (CUDA), AMD (HIP), Apple Silicon (Metal) e Intel Arc (SYCL). La documentacion del motor menciona ejecucion de modelos MoE de 125B o mas en hardware de consumo mediante una cache de enrutador esparso, pero esa cifra corresponde a otros modelos soportados por Strata, no a Hy4.1-Flash.
- Opciones de despliegue: motor Strata (aplicacion de escritorio y CLI) con descubrimiento automatico de los ficheros complementarios y verificacion SHA-256; exposicion de una API compatible con OpenAI en `http://127.0.0.1:8080/v1`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles. No se publican cifras de tokens por segundo ni de factor de aceleracion del borrador DFly2.1.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni un conjunto de modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene los pesos principales del modelo: sin descargar `AngelSlim/Hy4.1-flash-GGUF`, los dos ficheros incluidos no permiten ejecutar inferencia por si solos.
- Licencia: Tencent HY License (etiquetada como `other`). Es obligatorio revisar el texto en el enlace de licencia del modelo base antes de cualquier uso comercial; no se detallan aqui las restricciones concretas.
- Idiomas soportados no documentados: no hay lista de lenguas disponibles, por lo que la calidad multilingue no puede evaluarse con la informacion dada.
- Longitud de contexto no disponible: no se puede dimensionar el uso en tareas de contexto largo sin consultar la documentacion del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de error, habituales en modelos de generacion multimodal.
- Sesgos: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre mitigaciones de sesgo.
- Prestaciones no verificables: la ganancia de la decodificacion especulativa depende del hardware y del motor; no hay cifras publicadas de aceleracion.
- Modo de vision en CPU: en GPUs con menos de 22 GB de VRAM el codificador BF16 se ejecuta en CPU, lo que puede introducir latencia adicional en la codificacion de imagenes.
- Ecosistema: la ejecucion documentada es con el motor Strata; la compatibilidad con otros runners GGUF (llama.cpp, Ollama, vLLM) no esta confirmada.
- Metadatos de parametros: 852.115.240 corresponde a los metadatos del Hub y no queda claro si incluye los ficheros complementarios o solo parte del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strata-engine/Hy4.1-Flash-Strata
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Pesos cuantizados GGUF: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
- Sitio del motor Strata: https://www.stratat.com/en
- Sitio alternativo de Strata LLM: https://stratallm.org/
