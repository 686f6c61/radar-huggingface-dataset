# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-GGUF es una distribucion cuantizada en formato GGUF del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. No se trata de un modelo nuevo, sino de una conversion de los pesos originales de Mistral AI a cuantizaciones de 4 y 5 bits, acompanada de una matriz de importancia (imatrix) propia y de mediciones de calidad (KL y top-1) frente a una pasada de referencia en BF16.

El modelo base es un transformer decoder-only de 7.248.023.552 parametros (aproximadamente 7,25 mil millones), licenciado bajo Apache 2.0 y orientado a generacion de texto conversacional. La version v0.3 de Mistral Instruct amplia la ventana de contexto respecto a versiones anteriores y anade soporte de tool calling en la plantilla de chat, lo que la convierte en una opcion habitual para prototipos y despliegues en hardware modesto.

La relevancia de esta ficha concreta reside en el trabajo de cuantizacion: el autor publica cuatro variantes (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) con metricas objetivas de degradacion, ademas de una tabla de velocidad medida en una NVIDIA H200 con llama.cpp. Esto permite elegir el fichero adecuado segun VRAM disponible y tolerancia a la perdida de calidad, algo poco frecuente en repositorios de cuantizaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral 7B Instruct v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens segun la tabla de hardware del autor; ejemplo de ejecucion con `-c 8192` |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por cuantizacion), con tokenizer y chat template originales incluidos |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de Mistral AI con 7,25 mil millones de parametros. La model card de esta distribucion no detalla la composicion del dataset de entrenamiento ni las fases de alineacion (RLHF/DPO) del modelo original; esa informacion corresponde a la model card de mistralai/Mistral-7B-Instruct-v0.3, a la que el autor remite explicitamente para la citacion.

La aportacion tecnica de este repositorio es el proceso de cuantizacion. El autor genera una importance matrix propia (`Mistral-7B-Instruct-v0.3.imatrix`, 10,04 MB) y la emplea para producir la variante IQ4_XS-imat. Las metricas de calidad se calculan frente a una pasada de referencia en BF16 ejecutada en transformers, sobre 16.288 posiciones de texto en ingles y coreano. Los resultados publicados son: Q5_K_M con KL medio 0,0079 y 95,84% de coincidencia top-1; Q4_K_M con KL 0,0224 y 93,39%; IQ4_XS con KL 0,0291 y 92,14%; e IQ4_XS-imat con KL 0,0226 y 93,22%. La imatrix mejora la variante IQ4_XS en KL (de 0,0291 a 0,0226) y en top-1 (de 92,14% a 93,22%) manteniendo un tamano ligeramente inferior (3,91 GB frente a 3,95 GB).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida en el fichero GGUF.
- Razonamiento y respuesta a instrucciones, heredados del modelo Instruct v0.3.
- Soporte de tool calling a traves de la plantilla de chat (flag `--jinja` en llama.cpp).
- Ejecucion en CPU, CUDA y Metal mediante llama.cpp, sin dependencia de frameworks Python.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Contexto extenso de hasta 32K tokens segun la tabla de hardware del autor.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con Q4_K_M (4,37 GB) cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y permite desplegar un chatbot con contexto de 32K sin conexion a servicios externos.
- Prototipado de agentes con tool calling: la plantilla de chat v0.3 admite function calling, y `llama-server` expone una API compatible con endpoints, lo que facilita integrar el modelo en flujos de agentes multi-paso durante desarrollo.
- Procesamiento de documentos largos en ingles o coreano: la ventana de 32K permite resumir contratos, informes o transcripciones sin trocear en exceso, usando Q5_K_M si la precision es critica.
- Despliegue en hardware de consumo: la variante IQ4_XS (3,95 GB) o IQ4_XS-imat (3,91 GB) permite ejecutar el modelo en GPU con 8-12 GB de VRAM o en Apple Silicon con memoria unificada, manteniendo mas del 92% de coincidencia top-1 frente a BF16.
- Generacion de codigo y texto tecnico en pipelines de CI: al ser un unico fichero GGUF con llama.cpp, se puede empaquetar en contenedores y ejecutar en runners sin GPU dedicada usando CPU, a costa de menor throughput.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo de investigacion medir el impacto de la cuantizacion en su propio dominio antes de fijar una variante en produccion.
- Servicio de inferencia de alto throughput en un solo acelerador: con Q4_K_M en una H200 se miden 283,48 tok/s de generacion a profundidad 0 y 264,17 tok/s a profundidad 4096, suficiente para atender varias sesiones concurrentes con batching.

## Benchmarks y rendimiento

Calidad de cuantizacion publicada por el autor (referencia: pasada BF16 en transformers, 16.288 posiciones de ingles y coreano):

| Cuantizacion | Tamano | KL medio vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Q5_K_M | 5,14 GB | 0,0079 | 95,84% |
| Q4_K_M | 4,37 GB | 0,0224 | 93,39% |
| IQ4_XS | 3,95 GB | 0,0291 | 92,14% |
| IQ4_XS-imat | 3,91 GB | 0,0226 | 93,22% |

Velocidad medida con llama-bench b12360 (commit 2d8a325), CUDA 12.8, NVIDIA H200 de 141 GB, un solo GPU, 8 hilos de CPU, flash attention con KV en f16 y `-ngl 99`:

| Fichero | Profundidad | Throughput de generacion |
|---|---|---|
| Q4_K_M | 0 tokens | 283,48 ± 1,63 tok/s (10 repeticiones) |
| Q4_K_M | 4096 tokens | 264,17 ± 1,48 tok/s (10 repeticiones) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; estos corresponderian al modelo base y no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5,5 GB para los pesos en las cuantizaciones publicadas, mas el espacio de la cache KV segun contexto; con 32K de contexto la huella crece de forma significativa y conviene reservar memoria adicional.
- GPU recomendadas por el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 Blackwell, H200 y B200, todas con el fichero Q5_K_M y contexto de 32K.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas usando IQ4_XS-imat o Q4_K_M; el autor cita explicitamente RTX 4090 y RTX 3090 con Q5_K_M.
- Memoria unificada: soportado en Mac Studio M5 Max y M5 Ultra y en DGX Spark, segun la tabla del autor.
- Opciones de despliegue: llama.cpp (compilacion con `-DGGML_CUDA=ON` para NVIDIA) mediante `llama-cli` y `llama-server`; se requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se documentan otros runtimes en la informacion disponible.
- Latencia y throughput: 283,48 tok/s a profundidad 0 y 264,17 tok/s a profundidad 4096 en una H200 con Q4_K_M; no hay mediciones publicadas para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7,25 B | 32K | GGUF (Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat) | Apache 2.0 | Incluye imatrix propia y metricas KL/top-1 publicadas |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7,25 B | 32K | safetensors | Apache 2.0 | Pesos de referencia en BF16; requiere transformers o vLLM |
| Otras cuantizaciones GGUF de Mistral-7B-Instruct-v0.3 | 7,25 B | 32K | GGUF | Apache 2.0 | No se dispone de datos comparativos de calidad en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos de rendimiento en tareas que permitan comparar esta cuantizacion con alternativas de otros modelos de tamano similar.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce degradacion respecto a BF16: incluso Q5_K_M pierde un 4,16% de coincidencia top-1 en la medicion del autor, y las variantes de 4 bits superan el 6% de divergencia.
- Los metadatos declaran solo ingles y coreano; el rendimiento en castellano no esta documentado y puede ser inferior al de otros modelos de la familia.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad en esta distribucion.
- Sesgos conocidos del modelo original no documentados en esta model card; deben consultarse en la ficha de mistralai/Mistral-7B-Instruct-v0.3.
- Requiere una version concreta o posterior de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones anteriores pueden no interpretar correctamente la plantilla de chat o la imatrix.
- Las mediciones de velocidad se limitan a una H200; el rendimiento en GPU de consumo o CPU no esta cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la documentacion del modelo original para cualquier obligacion adicional.
- El repositorio tiene 0 likes y unas 2.185 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Licencia en el repositorio: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/LICENSE
- Repositorio de llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Organizacion del autor en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
