# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1

## Resumen

Swift-Qwen4-35B-A3B-WSQ-T1 es una cuantizacion del modelo multimodal ukisai/Swift-Qwen4-35B-A3B (arquitectura MoE de tipo qwen4_moe con vision encoder Qwen3-VL) realizada por el usuario thelogicalgate y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo original combina un tronco de lenguaje con mezcla de expertos, un encoder de vision en BF16 y una cabeza de decodificacion especulativa MTP nativa, y esta orientado a tareas image-text-to-text.

La cuantizacion emplea un esquema propio denominado WSQ (tier T1), que comprime los 120 bancos de expertos enrutados del MoE a 2,65 bits por peso manteniendo en 8 bits (g64) las capas densas de atencion, GDN, expertos compartidos, lm_head y la cabeza MTP, y en BF16 el encoder de vision, embeddings, routers y normas. El resultado ocupa 29,5 GB en disco y requiere unos 18,7 GiB de RAM activa a 64K de contexto, lo que permite ejecutarlo en Macs de 24 GB.

Su relevancia radica en que ofrece una alternativa de muy baja precision (3,59 bpw efectivos en el tronco) que, segun el autor, retiene el 98,9 % de la calidad de la cuantizacion MLX de 8 bits y alcanza 154 tok/s de decodificacion en un M5 Max, con soporte de vision y decodificacion especulativa. Requiere, sin embargo, un plugin nativo propietario (wsq.dylib) para poder cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe con encoder de vision Qwen3-VL y cabeza MTP nativa |
| Parametros totales | 35B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion; no disponible el desglose exacto) |
| Longitud de contexto | 64K (contexto de referencia usado en las mediciones de RAM) |
| Tipos de cuantizacion | WSQ-T1: MoE enrutado a 2,65 bits, capas densas a 8 bits g64, tabla n-gram a 4 bits g32, vision y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos (MoE) con 120 bancos de expertos enrutados, capas densas de atencion y GDN (gated delta network), expertos compartidos y una cabeza de decodificacion especulativa MTP (multi-token prediction) nativa. Incorpora ademas un encoder de vision Qwen3-VL en BF16 para tareas image-text-to-text. La cuantizacion WSQ aplica precision diferenciada: mantiene en 8 bits g64 las capas sensibles (atencion densa, GDN, expertos compartidos, lm_head y la cabeza MTP), en BF16 el encoder de vision, embeddings, routers y normas, y comprime unicamente los expertos enrutados del MoE a 2,65 bits. Incluye una tabla n-gram de 12,8 GB en 4 bits g32 mapeada en CPU bajo demanda (PLE).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta variante es el esquema WSQ de cuantizacion extrema con precision mixta y la decodificacion especulativa mediante la cabeza MTP incluida en 8 bits g64, que segun el autor permite alcanzar 204-243 tok/s en generacion de codigo con PLE en GPU.

## Capacidades

- Generacion de texto y razonamiento en el tronco de lenguaje MoE.
- Procesamiento multimodal image-text-to-text mediante el encoder de vision Qwen3-VL en BF16.
- Decodificacion especulativa nativa gracias a la cabeza MTP incluida.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en un equipo Apple Silicon de 24 GB gracias a sus 18,7 GiB de RAM activa a 64K de contexto, con el encoder de vision BF16 incluido (0,83 GiB adicionales).
- Generacion de codigo asistida en local: con la cabeza MTP y PLE en GPU alcanza 204-243 tok/s en tareas de codigo, adecuado para autocompletado y edicion en entornos de desarrollo sin conexion.
- Analisis de documentos con imagenes: al soportar image-text-to-text y 64K de contexto, puede resumir o extraer informacion de capturas, diagramas y documentos escaneados en flujos locales.
- Prototipado de agentes con contexto largo: los 64K de contexto permiten mantener conversaciones multi-turno extensas o procesar repositorios y documentos largos en una sola ventana.
- Despliegue en portatiles con memoria limitada: la variante T1 esta pensada para Macs de 24 GB, y con --no-vision se reduce el consumo para equipos de 16 GB.
- Evaluacion de cuantizacion extrema: util como referencia para investigadores que comparan esquemas de cuantizacion sub-3-bit en modelos MoE, con 98,9 % de calidad retenida frente a MLX 8-bit segun el autor.
- Servicio de inferencia local con MLX-Serve: integrable mediante el servidor MLX-Serve v26.12.4 con el plugin wsq.dylib para exponer el modelo como API local.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor en la model card son mediciones de velocidad y retencion de calidad, no benchmarks academicos estandar:

| Metrica | Valor |
|---|---|
| Calidad retenida (376 items, vs MLX 8-bit) | 98,9 % (-1,0 pp) |
| Decodificacion 1-slot (M5 Max 40-GPU, CPU-PLE) | 154 tok/s |
| Decodificacion con GPU PLE (codigo) | 204-243 tok/s |
| Prefill 16K | 2.861 t/s |
| RAM activa a 64K (sin vision) | 18,7 GiB |
| RAM activa con vision | +0,83 GiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM activa estimada: 18,7 GiB a 64K de contexto sin vision; +0,83 GiB con el encoder de vision BF16. La tabla n-gram de 12,8 GB se mapea en CPU bajo demanda (0 VRAM GPU salvo con --ple-gpu).
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); el autor reporta mediciones en M5 Max de 40 GPU. No hay soporte para GPU NVIDIA/AMD.
- Cabe en consumer GPU: si, en Macs de 24 GB (recomendado para T1); con --no-vision puede caber en Macs de 16 GB. No aplica a GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo wsq.dylib v1.0.3 (macOS arm64). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 154 tok/s de decodificacion (CPU-PLE), 204-243 tok/s con GPU PLE en codigo, 2.861 t/s de prefill a 16K, medidos en M5 Max 40-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs MLX 8-bit | RAM activa 64K | Licencia |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-T0 | 35B (A3B) | 64K | 98,9 % | 15,4 GiB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T1 (este) | 35B (A3B) | 64K | 98,9 % | 18,7 GiB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T2 | 35B (A3B) | 64K | 100,1 % | 19,5 GiB | Apache-2.0 |
| ukisai/Swift-Qwen4-35B-A3B (base BF16) | 35B (A3B) | no disponible | referencia | no disponible | Apache-2.0 |

La variante T0 reduce el consumo a 15,4 GiB con la misma retencion de calidad (98,9 %) pero menor precision MoE (2,15 bits); la T2 alcanza 100,1 % de retencion con 19,5 GiB. La T1 se posiciona como el punto intermedio recomendado para Macs de 24 GB.

## Limitaciones y advertencias

- Requiere un plugin nativo propietario precompilado (wsq.dylib v1.0.3) distribuido como binario cerrado; el autor advierte explicitamente de instalarlo bajo responsabilidad propia y recomienda verificar su SHA-256, librerias enlazadas y simbolos importados.
- Sin el plugin correspondiente a la version de MLX-Serve, el modelo no puede decodificar los bancos de expertos WSQ.
- Exclusivo de Apple Silicon y de MLX-Serve; no es portable a otros runtimes ni a GPUs NVIDIA.
- La cuantizacion a 2,65 bits en los expertos MoE puede degradar tareas sensibles a precision numerica; la retencion del 98,9 % se mide sobre 376 items, una muestra limitada.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad, sesgos o tasas de alucinacion.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- El recuento de parametros (35B totales, A3B activos) procede de la denominacion del modelo y no esta verificado.
- Licencia Apache-2.0 en el modelo base y en la cuantizacion, pero el plugin de ejecucion es binario cerrado sin licencia abierta declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante calibrada WSQ-Cal-T1: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T1
- Variante T2: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Variante T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guia de instalacion para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Analisis VirusTotal de wsq.dylib v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
