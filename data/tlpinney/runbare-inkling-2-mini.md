# tlpinney/runbare-inkling-2-mini

## Resumen

runbare-inkling-2-mini es un empaquetado del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones de parametros unicos activos por token, distribuidos en 128 expertos con enrutamiento top-8. El autor del empaquetado es tlpinney, que lo publica como imagen "bare-metal" hardware-nativa para su propio motor de inferencia runbare (binarios `bare` y `bared`), orientada a ejecutarse en Macs Apple Silicon de 16 GB de RAM y en GPUs NVIDIA como la L4.

El modelo base lo desarrolla Thinking Machines Lab y se distribuye bajo licencia Apache 2.0. La innovacion del empaquetado no esta en los pesos sino en el formato: un unico binario alineado a paginas de 16 KB que contiene atencion, embeddings y LM-head en Q4M3, los 128 expertos MoE en Q2M3/Q3M3, los controladores de bucle en FP16 sin perdida y un drafter MTP (DSpark) en Q4M3, todo mapeado con MAP_SHARED en una arena de 8,944 GiB sin duplicacion de pesos.

Es relevante ahora porque demuestra que un MoE de 26.400 millones de parametros puede servirse a velocidades utiles (30,4 tok/s de decodificacion en un M4 de 16 GB y 60,8 tok/s en una L4) sin superar el limite de memoria de hardware de consumo, con una API compatible con OpenAI y arranque en decenas de milisegundos en caliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de iteracion (inkling2_loop), 48 capas, 128 expertos top-8 |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones unicos activos por token (3,4B), con 48 pasadas en bucle |
| Longitud de contexto | no disponible (los benchmarks cubren prefill de 512 y 2048 tokens) |
| Tipos de cuantizacion | Q4M3 (atencion, embeddings, LM-head), Q2M3 y Q3M3 (expertos MoE), FP16 (controladores de bucle), Q4M3 (drafter DSpark MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario `INK2M3V1` (arena MAP_SHARED de 8,944 GiB), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas y un esquema de bucle (loop) que aplica 48 pasadas de computo sobre 3.400 millones de parametros unicos activos, lo que permite que un modelo de 26,4B totales tenga un coste de inferencia por token mucho menor que un denso equivalente. El enrutamiento es top-8 sobre 128 expertos. El empaquetado conserva los controladores de bucle en FP16 sin perdida y cuantiza el resto de forma mixta para encajar en 16 GB.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo RLHF o DPO, ya que la model card del empaquetado no lo detalla. La innovacion tecnica destacable del empaquetado es el motor de inferencia: prefill con `simdgroup_matrix<half, 8, 8>` en trozos B <= 128 con tiles de stride 72 sin conflictos de banco, binning CSR de expertos top-8 con 128 hilos, controladores de bucle con MMA y FlashSDPA por tiles con BQ=8 y BKV=32. En CUDA, el motor v4 usa decodificacion con cudaGraph de 48 capas, prefill denso con FP8 e4m3 cublasLt (242 TFLOPS), MoE Expert-Grouped con WMMA 16x16x16 y MAX_B=512, cache KV Q8_0 por cabeza y FlashDecoding con GQA-3 y Split-K4.

## Capacidades

- Generacion de texto autoregresiva mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento multi-paso gracias al esquema de bucle de 48 pasadas sobre los parametros activos.
- Decodificacion especulativa opcional con el drafter DSpark MTP integrado (modos K=1 y K=2).
- Servicio con arranque bajo demanda (scale-to-zero auto-boot) a traves del demonio `bared`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en una arena de 8,944 GiB y arranca en 30-70 ms en caliente, lo que permite tener un asistente de chat privado en un M4 Mac mini sin conexion a la nube.
- Servicio de chat con API OpenAI en estacion de trabajo: `bared` expone `http://127.0.0.1:8080/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI (SDKs, LangChain, Continue) puede apuntar al endpoint local sin cambios de codigo.
- Inferencia por lotes en GPU de gama media: en una NVIDIA L4 de 24 GiB el modelo ocupa 9,68 GiB de VRAM y alcanza 1.099,5 tok/s de prefill a 512 tokens, adecuado para procesar documentos en servidores con GPUs modestas.
- Generacion de codigo en CLI: el benchmark "Code CLI" reporta 62,13 tok/s en L4 con el modo plano y 64,73 tok/s con DSpark K=2 (tau=2,52, 77,2% de aceptacion), lo que lo hace viable para autocompletado de codigo en terminal.
- Prototipado de agentes con contexto medio: con prefill de 2048 tokens a 172,6 tok/s en M4 y 898,4 tok/s en L4, se pueden encadenar conversaciones multi-turno y tool loops sin penalizacion excesiva.
- Evaluacion comparativa de motores de inferencia: al publicar resultados apples-to-apples frente a llama.cpp, oMLX y MTPLX, sirve como banco de pruebas reproducible para medir latencia y throughput en hardware de consumo.
- Despliegue embebido en entornos con poca memoria: la ausencia de duplicacion de pesos y la carga 1-shot en VRAM (2,80 s en L4) facilitan el arranque rapido de contenedores o servicios efimeros.

## Benchmarks y rendimiento

Resultados en Apple M4 Mac mini de 16 GiB (suite OpenAI HTTP, temperature=0.0):

| Motor | Disco/Memoria | Arranque | TTFT corto | Decodificacion c1 (tok/s) | Prefill 512 (tok/s) | Prefill 2048 (tok/s) | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| runbare (Q2M3 + MMA/FlashSDPA) | 8,94 GiB | 2,6 s (~30 ms boot) | 289,4 ms | 30,41 | 199,6 | 172,6 | Sin OOM |
| runbare (Q2M3 + DSpark K=1) | 8,94 GiB | 2,6 s | 281,2 ms | 26,83 | 141,4 | 134,0 | Sin OOM |
| oMLX 0.8.4 (oQ2.5e-mtp) | 10,77 GiB | 2,7 s | 624,2 ms | 25,02 | OOM | OOM | OOM en prefill 512 |
| llama.cpp 1.1.0 (UD-Q2_K_XL) | 8,51 GiB | 13,8 s | 341,3 ms | 20,81 | 121,9 | 105,4 | OK |
| llama.cpp 1.1.0 (+ dspark-Q8_0) | 8,99 GiB | 3,6 s | 570,2 ms | 6,45 | 60,2 | 52,9 | OK (3,2x mas lento) |
| MTPLX 2.13.3 | >= 16,0 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | Excede 16 GB |

Resultados en NVIDIA L4 de 24 GiB (sm_89 Ada, 300 GB/s):

| Modo / Motor | Arranque | VRAM pico | TTFT corto | Decodificacion c1 (512 tok) | Code CLI (256 tok) | Prefill 512 (tok/s) | Prefill 2048 (tok/s) | Estado |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| runbare CUDA v4 (K=0) | ~6 s (2,8 s carga) | 9,68 GiB | 101,8 ms | 60,80 | 62,13 | 1.099,5 | 898,4 | OK |
| runbare CUDA v4 (DSpark K=2) | ~6 s | 9,90 GiB | 111,7 ms | 47,76 | 64,73 (tau=2,52) | 776,1 | 676,8 | OK |
| llama.cpp b12931 CUDA 12.8 | 32 s | 9,09 GiB | 186,4 ms | 51,73 | no disponible | 880,1 | 1.000,1 | OK |

## Requisitos de hardware

- VRAM/RAM estimada: 8,944 GiB para la arena de pesos; 9,68 GiB de VRAM pico en L4 con el motor CUDA v4.
- Apple Silicon: funciona en un M4 Mac mini de 16 GB sin OOM en prefill de 512 y 2048 tokens.
- GPU NVIDIA: validado en L4 de 24 GiB (sm_89 Ada). No se han publicado resultados para A100, H100 ni RTX 4090.
- GPU de consumo: no se han publicado pruebas en RTX 4090 ni en GPUs con menos de 16 GB; el limite documentado es el Mac de 16 GB y la L4 de 24 GiB.
- Opciones de despliegue: motor runbare (`bare` / `bared`) con API compatible con OpenAI; se compara con llama.cpp 1.1.0 y b12931, oMLX 0.8.4 y MTPLX 2.13.3, pero no se documenta soporte nativo en vLLM, TGI, Ollama ni llama.cpp para este formato `INK2M3V1`.
- Latencia y throughput: TTFT de 289,4 ms (M4) y 101,8 ms (L4); decodificacion de 30,41 tok/s (M4) y 60,80 tok/s (L4); prefill de 199,6/172,6 tok/s (M4, 512/2048) y 1.099,5/898,4 tok/s (L4, 512/2048).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decodificacion c1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| runbare-inkling-2-mini | 26,4B totales / 3,4B activos | no disponible | 30,41 tok/s (M4 16 GB), 60,80 tok/s (L4) | Apache 2.0 | Hugging Face, motor runbare |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base) |
| llama.cpp 1.1.0 con UD-Q2_K_XL | mismo modelo base cuantizado | no disponible | 20,81 tok/s (M4), 51,73 tok/s (L4) | Apache 2.0 (del modelo base) | llama.cpp |
| oMLX 0.8.4 con oQ2.5e-mtp | mismo modelo base cuantizado | no disponible | 25,02 tok/s (M4), OOM en prefill 512 | Apache 2.0 (del modelo base) | oMLX |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, comportamiento multilingue ni tasas de alucinacion; deben evaluarse empiricamente antes de produccion.
- El formato de pesos es propietario (`INK2M3V1`) y solo lo carga el motor runbare; no es portable a vLLM, TGI, Ollama o llama.cpp sin conversion.
- La cuantizacion Q2M3 en los expertos MoE es agresiva y puede degradar la calidad frente a los pesos originales del modelo base; no se publican metricas de calidad (MMLU, HumanEval, GSM8K) para cuantificar la perdida.
- La decodificacion especulativa DSpark K=2 mejora Code CLI (64,73 frente a 62,13 tok/s) pero reduce la decodificacion plana en L4 (47,76 frente a 60,80 tok/s) y en M4 (26,83 frente a 30,41 tok/s); conviene elegir el modo segun la carga.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el empaquetado depende del binario runbare y de su cadena de instalacion (`install.sh` desde GitHub), lo que introduce una dependencia operativa externa.
- El modelo tiene solo 15 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No hay datos de rendimiento en GPUs de consumo (RTX 4090) ni en aceleradores de datacenter (A100, H100).

## Enlaces

- Hugging Face del empaquetado: https://huggingface.co/tlpinney/runbare-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor runbare: https://github.com/tlpinney/runbare
- Script de instalacion: https://raw.githubusercontent.com/tlpinney/runbare/main/site/install.sh
