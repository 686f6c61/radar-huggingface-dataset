# Xylolabs/Hy4-flash-GGUF

## Resumen

Hy4-flash-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Hy4-flash de Tencent, publicada por Xylolabs. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El checkpoint base tiene 218.938.353.741 parametros totales segun los metadatos del Hub y esta disponible en ingles y chino.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo y estaciones de trabajo mediante llama.cpp, con un rango muy amplio de cuantizaciones (desde IQ2_XXS-E4 de 83 GB hasta Q8_0 de 228,9 GB) y con una tabla de precision (KL media frente a BF16) publicada para cada una. El repo suma 127.630 descargas y esta orientado a despliegues locales y self-hosted.

La model card documenta el uso de un build especifico de llama.cpp con soporte para los flags de Engram, ademas de un proyector de vision Q8_0 o BF16 servido por separado para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), con componente Engram |
| Parametros totales | 218.938.353.741 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q4M-E5, Q4M-E4, Q3_K_M-E4, IQ2_XXS-E4, IQ2_M-E4, IQ3_XXS-E4, IQ3_M-E4, IQ4_XS-E4, NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (dos shards de texto) + proyector de vision mmproj en Q8_0 o BF16 |
| Modelo base | tencent/Hy4-flash (checkpoint FP8: tencent/Hy4-flash-FP8) |
| Libreria | gguf / llama-cpp |
| Tamano del repo | 1277,8 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent orientado a tareas de imagen-texto-a-texto. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esa informacion corresponde a la model card del modelo base, que no forma parte de la informacion disponible.

El rasgo tecnico mas destacable de esta distribucion es la inclusion de un componente Engram (embeddings por capa, `per_layer_token_embd.weight`) que puede mantenerse en memoria de host mientras el resto de las capas se descargan a GPU mediante `--override-tensor`. La cuantizacion se ha realizado con imatrix y se publican variantes con sufijo `-E4`/`-E5` que reducen el peso del modulo Engram. Ademas, se ofrece un proyector de vision independiente (Q8_0 o BF16) para el pipeline multimodal mediante `llama-mtmd-cli`.

## Capacidades

- Generacion de texto conversacional y multimodal (imagen + texto como entrada).
- Procesamiento de imagenes mediante el proyector de vision incluido por separado (`mmproj-Hy4-flash-Q8_0.gguf`).
- Soporte multilingue limitado a ingles y chino.
- Compatible con plantillas de chat via `--jinja` en llama.cpp.
- Ejecucion local con llama.cpp y llama-mtmd-cli, con offload parcial o total a GPU.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Asistente multimodal local en estaciones de trabajo: el modelo puede recibir imagenes y texto y responder en ingles o chino, ejecutandose con llama.cpp y el proyector Q8_0 en maquinas con 128 GB de RAM unificada o GPU de 80 GB o superior.
- Analisis de documentos con imagenes en entornos con requisitos de privacidad: al ejecutarse localmente con pesos GGUF, permite procesar capturas, diagramas o paginas escaneadas sin enviar datos a servicios externos.
- Despliegue en servidor con una sola GPU de gama alta: las variantes Q4M-E4 (133,45 GB) y Q4_K_M (161,17 GB) caben en una H200 o B200, lo que habilita servir el modelo con llama.cpp en infraestructura propia.
- Prototipado y evaluacion en hardware de consumo: con IQ2_XXS-E4 (83,07 GB) y offload parcial a una GPU de 24 GB mas 96 GB de RAM de host, es posible probar el modelo en equipos de desarrollo antes de escalar.
- Investigacion sobre cuantizacion de modelos MoE: la publicacion incluye una tabla completa de KL media frente a BF16 por cuantizacion, util para estudiar el impacto de la compresion en modelos de este tamano.
- Generacion de respuestas en aplicaciones bilingues ingles-chino: el soporte nativo de ambos idiomas lo hace adecuado para productos o contenidos dirigidos a esos mercados.
- Integracion en pipelines de inferencia compatibles con endpoints: el repo esta etiquetado como `endpoints_compatible`, lo que facilita su exposicion mediante servidores compatibles con la API de chat de llama.cpp.

## Benchmarks y rendimiento

La model card publica una tabla de fidelidad de cuantizacion (KL media frente a BF16 con Engram en FP8, medida en WikiText-2, chat y texto reservado). No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | KL media | Respuestas correctas |
|---|---:|---:|---:|
| Q8_0 | 228,9 GB | 0,1661 | 5/5 |
| Q6_K | 193,3 GB | 0,1647 | 5/5 |
| Q5_K_M | 176,7 GB | 0,1832 | 5/5 |
| Q4_K_M | 161,2 GB | 0,2257 | 5/5 |
| Q4_K_S | 155,5 GB | 0,2396 | 5/5 |
| Q4M-E5 | 141,4 GB | 0,2412 | 5/5 |
| Q4M-E4 | 133,5 GB | 0,2467 | 5/5 |
| Q3_K_M-E4 | 114,2 GB | 0,3677 | 5/5 |
| IQ2_XXS-E4 | 83,1 GB | 0,8635 | 5/5 |
| NVFP4 | 154,9 GB | 0,2756 | 5/5 |
| IQ2_M-E4 | 91,9 GB | 0,6572 | 5/5 |
| IQ3_XXS-E4 | 100,5 GB | 0,4863 | 5/5 |
| IQ3_M-E4 | 108,1 GB | 0,4266 | 5/5 |
| IQ4_XS-E4 | 122,6 GB | 0,2580 | 5/5 |

## Requisitos de hardware

- GPU de 24 GB: IQ2_XXS-E4 (83,07 GB) con offload parcial y 96 GB de RAM de host.
- H100 (80 GB): IQ3_XXS-E4 (100,53 GB) con Engram en RAM de host.
- 128 GB de RAM unificada (DGX Spark, Mac Studio): Q3_K_M-E4 (114,22 GB).
- 192 GB de RAM unificada (Mac Studio): Q4_K_M (161,17 GB).
- 256 GB de RAM unificada (Mac Studio): Q6_K (193,25 GB).
- NVIDIA H200 (141 GB): Q4M-E4 (133,45 GB) en una sola GPU.
- NVIDIA B200 (180 GB): Q4_K_M (161,17 GB) en una sola GPU.
- NVIDIA B300 (288 GB): Q8_0 (228,86 GB) en una sola GPU.
- Los tamanos suman los dos shards de texto; hay que reservar espacio para la cache KV, buffers y el proyector de vision Q8_0 de 0,8 GB.
- Opciones de despliegue: llama.cpp (build especifico del PR 32517), llama-cli, llama-mtmd-cli para imagenes, con `--override-tensor`, `--load-mode mmap`, `--lazy-mode on`, `-ngl 99`, `--jinja`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (MoE multimodal de ~219.000 millones de parametros). Los unicos puntos de referencia son el checkpoint original tencent/Hy4-flash y su version FP8 (tencent/Hy4-flash-FP8), frente a los cuales esta publicacion ofrece cuantizaciones GGUF de menor tamano y ejecucion local, pero no se incluyen metricas comparativas de rendimiento.

## Limitaciones y advertencias

- La licencia es Tencent Hy License, Version 1.0 (licencia "other"), no una licencia open source estandar; es necesario revisar el archivo LICENSE y el NOTICE antes de cualquier uso comercial.
- Solo se soportan ingles y chino; no hay soporte documentado de espanol.
- La longitud de contexto no esta especificada en la model card; el ejemplo de ejecucion usa 8192 tokens.
- Las cuantizaciones agresivas (IQ2_XXS-E4, IQ2_M-E4) presentan una degradacion notable de fidelidad (KL media de 0,86 y 0,66 frente a 0,17 en Q8_0).
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de tareas de razonamiento.
- El despliegue requiere un build especifico de llama.cpp (PR 32517) y mantener juntos los dos shards de texto.
- El proyector de vision se distribuye por separado; sin el, el modelo no procesa imagenes.
- El tamano del repo (1277,8 GB) implica un coste de almacenamiento considerable para descargar las variantes.
- Los metadatos del Hub no desglosan parametros activos ni arquitectura interna detallada, lo que dificulta estimar costes de inferencia por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Checkpoint FP8: https://huggingface.co/tencent/Hy4-flash-FP8
- Pull request de llama.cpp con soporte Hy4-flash: https://github.com/ggml-org/llama.cpp/pull/32517
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy4-flash-gguf/
- Benchmarks: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/NOTICE
