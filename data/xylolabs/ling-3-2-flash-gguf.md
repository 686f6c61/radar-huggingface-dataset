# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es la distribucion cuantizada en formato GGUF del modelo inclusionAI/Ling-3.2-flash, publicada por Xylolabs para su uso con llama.cpp (build b13072 o superior). El modelo base es un transformer de gran escala con 563.946.483.520 parametros totales (unos 564 B) y una ventana de contexto de 1 millon de tokens, con soporte de entradas de texto, imagen y video. La model card del modelo base indica ademas soporte de decodificacion especulativa mediante sidecars MTP (multi-token prediction) de capa 72.

La relevancia de esta publicacion es practica: ofrece cuantizaciones GGUF verificadas (de Q8_0 a IQ3_M) con metricas de calidad KL frente al modelo original, junto con sidecars MTP que aceleran la decodificacion entre un 1,01x y un 1,25x segun hardware. El repositorio ocupa 2.590,4 GB en total y esta pensado para despliegues con offload parcial de expertos en CPU y RAM del host, con GPUs de 24 GB hasta B300.

La licencia es MIT, lo que permite uso comercial sin restricciones adicionales. El modelo esta etiquetado como conversacional y es compatible con endpoints compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MoE, inferido por el offload de expertos en `-ot 'exps=CPU'`); detalles de atencion no disponibles |
| Parametros totales | 563.946.483.520 (aprox. 564 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) segun la model card del modelo base |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M (todas en GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards multiples; mantener todos los shards juntos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 564 B de parametros con ventana de contexto de 1M tokens y capacidad multimodal de entrada (texto, imagen y video). La model card de la cuantizacion confirma que se trata de una arquitectura de mezcla de expertos (MoE): el comando de referencia de llama.cpp usa `-ot 'exps=CPU'` para mantener las capas no expertas en GPU y los expertos enrutados en RAM del host. No se dispone de informacion sobre el numero de expertos, parametros activos, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; todos esos datos figuran como no disponibles en la informacion proporcionada.

La innovacion tecnica destacable en esta publicacion son los sidecars MTP (multi-token prediction) de capa 72, que habilitan decodificacion especulativa con `--spec-type draft-mtp`. El sidecar Q4_K_M (6,20 GB) alcanza un 58,0 % de aceptacion y 1,25x de aceleracion en CPU con IQ3_M (4,03 a 5,03 tok/s) y 58,8 % de aceptacion y 1,05x en NVIDIA H200 con B200-RAM192 (14,35 a 15,07 tok/s). El sidecar Q8_0 (10,07 GB) logra un 58,6 % de aceptacion y 1,24x en CPU, y 60,8 % y 1,01x en H200.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` y `pipeline_tag: text-generation`).
- Entrada multimodal: texto, imagen y video, segun la model card del modelo base.
- Ventana de contexto de 1M tokens, apta para documentos extensos y conversaciones largas.
- Decodificacion especulativa con sidecars MTP para reducir latencia en inferencia.
- Compatibilidad con endpoints compatibles con la API de OpenAI (`endpoints_compatible`).
- Soporte de `llama-cli` y `llama-server` de llama.cpp con modo conversacional (`-cnv`).
- Soporte de tool calling, agentes, razonamiento multi-paso, thinking mode o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de larga duracion gracias a su ventana de 1M tokens, evitando truncar el historial y manteniendo coherencia en sesiones extensas.
- Analisis de documentos extensos: informes tecnicos, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada sin chunking ni recuperacion externa.
- Procesamiento de video e imagen en pipelines de inspeccion: la entrada multimodal permite describir o clasificar contenido audiovisual en tareas de moderacion, etiquetado o generacion de resumenes.
- Servicio de inferencia self-hosted compatible con OpenAI: el despliegue con `llama-server` expone una API compatible con clientes existentes, lo que facilita migrar aplicaciones sin cambiar el codigo cliente.
- Despliegue en hardware mixto (GPU + RAM): las cuantizaciones IQ3_M y Q3_K_M permiten ejecutar el modelo con offload parcial de expertos en CPU, util en entornos con GPUs de 24-80 GB y 192-256 GB de RAM.
- Aceleracion de generacion en produccion: los sidecars MTP reducen la latencia de decodificacion hasta 1,25x en CPU y 1,05x en H200, util para servicios interactivos con requisitos de tiempo de respuesta.
- Evaluacion de calidad de cuantizaciones: las metricas KL y de respuestas (Answers 38-39/40) facilitan elegir el compromiso tamano-calidad segun el presupuesto de memoria del host.

## Benchmarks y rendimiento

La publicacion proporciona metricas de fidelidad de cuantizacion (KL frente al modelo original) y de repeticion, no benchmarks academicos (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | Bits/peso | Mean KL | Answers | Repeticiones (16K/32K) |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 599,64 GB | 8,51 | 0,08702 | 39/40 | 0 loops |
| Q5_K_M | 415,23 GB | 5,89 | 0,09418 | 38/40 | 0 loops |
| Q4_K_M | 345,84 GB | 4,91 | 0,11193 | 39/40 | 0 loops |
| IQ4_XS | 317,92 GB | 4,51 | 0,11812 | 39/40 | 0 loops |
| Q3_K_M* | 286,54 GB | 4,06 | 0,16271 | 39/40 | 0 loops |
| IQ3_M* | 264,06 GB | 3,75 | 0,19750 | 38/40 | 0 loops |

\* Por debajo de 4,5 bits por peso; pensadas para hosts con memoria limitada.

Rendimiento de decodificacion especulativa con sidecars MTP:

| Sidecar | Tamano | IQ3_M en CPU (b13361) | B200-RAM192 en NVIDIA H200 (b13072) |
|---|---:|---|---|
| mtp-Ling-3.2-flash-Q4_K_M.gguf | 6,20 GB | 58,0 % aceptacion, 1,25x (4,03 -> 5,03) | 58,8 % aceptacion, 1,05x (14,35 -> 15,07) |
| mtp-Ling-3.2-flash-Q8_0.gguf | 10,07 GB | 58,6 % aceptacion, 1,24x (4,03 -> 4,99) | 60,8 % aceptacion, 1,01x (14,35 -> 14,48) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo completo en IQ3_M ocupa 264,06 GB (245,9 GiB); Q4_K_M, 345,84 GB; Q8_0, 599,64 GB. Hay que sumar espacio para KV cache y sidecar MTP.
- GPU de 24 GB: solo es viable con IQ3_M y offload parcial, acompanado de 256 GB o mas de RAM del host.
- NVIDIA H100 (80 GB): IQ3_M con 192 GB de RAM y offload parcial.
- NVIDIA H200 (141 GB): IQ3_M con 192 GB de RAM y offload parcial.
- B200 (180 GB): configuracion B200-RAM192 con 344,88 GB en total y 192 GB de RAM para contexto de 32K.
- B300 (288 GB): IQ3_M en una sola GPU.
- Host con 128 GB de RAM: IQ3_M emparejado con B200 o B300.
- Host con 192 GB de RAM: IQ3_M emparejado con NVIDIA H200 o superior.
- Host con 256 GB de RAM: IQ3_M (245,9 GiB), muy justo en CPU.
- Despliegue: llama.cpp (build b13072+), con `llama-cli` o `llama-server`; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en CPU con IQ3_M, 4,03 tok/s en decodificacion simple y 5,03 tok/s con MTP; en NVIDIA H200 con B200-RAM192, 14,35 tok/s simple y 15,07 tok/s con MTP.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada; la ficha solo incluye el modelo base inclusionAI/Ling-3.2-flash como referencia directa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-GGUF | 563,9 B (total) | 1M tokens | MIT | GGUF | Hugging Face, 24.457 descargas, 3 likes |
| inclusionAI/Ling-3.2-flash | no disponible | 1M tokens | MIT | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El modelo base es de 564 B de parametros; incluso la cuantizacion mas agresiva (IQ3_M) ocupa 264 GB, lo que descarta su ejecucion en GPUs de consumo sin offload masivo a RAM.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M y Q3_K_M) muestran un aumento claro de la divergencia KL (0,19750 y 0,16271 frente a 0,08702 en Q8_0) y pueden degradar la calidad en tareas exigentes.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni idiomas soportados; la model card no detalla la composicion del dataset de entrenamiento.
- La ventana de 1M tokens requiere memoria adicional para KV cache no cuantificada en las tablas de tamano; los tamanos indicados no la incluyen.
- Es imprescindible mantener todos los shards del GGUF juntos; la falta de un shard invalida la carga.
- La decodificacion especulativa con MTP solo esta disponible en builds de llama.cpp b13072+ (y b13361 para las pruebas en CPU); versiones anteriores no soportan `--spec-type draft-mtp`.
- El soporte multimodal (imagen y video) proviene del modelo base; la publicacion GGUF no detalla si las capacidades de vision estan operativas en llama.cpp.
- La licencia MIT permite uso comercial sin restricciones, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/MANIFEST
- B200-RAM192-FIT.json: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/B200-RAM192-FIT.json
- COMMAND-B200-RAM192.txt: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/COMMAND-B200-RAM192.txt
- LICENSE: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/NOTICE
