# philbert440/DeepSeek-V4.1-Flash-1017-EXL3-franken-v100

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-franken-v100 es un empaquetado cuantizado en formato EXL3 (ExLlamaV3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicado por el usuario philbert440. Se trata de una mezcla de expertos (MoE) seleccionada experto a experto a partir de dos packs EXL3 publicos, con un presupuesto aproximado de 2,8 bits por peso (bpw) en los expertos enrutados, mientras que las capas densas, de atencion, Engram y MTP conservan los pesos oficiales FP8/BF16/MXFP4 sin recuantizar.

El objetivo del pack es caber en 8 GPU Tesla V100-SXM2 de 32 GB (256 GB de HBM2 con NVLink), sirviendose con el port SM70 de 1Cat-vLLM a la ventana de contexto nativa de 1.048.576 tokens y con decodificacion especulativa DSpark. El repo ocupa 218,6 GB e incluye torre de vision y aligner oficiales. La licencia es MIT y el modelo base es de DeepSeek AI.

Es relevante porque demuestra que un MoE de ultima generacion puede ejecutarse a contexto de 1M en hardware Volta (sm_70) sin reentrenamiento, mediante seleccion por experto y kernels especificos de prefill y decodificacion, con cifras de rendimiento medidas (hasta 65,9 tok/s en JSON estructurado y 4,35 tokens aceptados por paso especulativo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con torre de vision y aligner; capas densas, atencion, Engram y MTP en FP8/BF16/MXFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (pool KV de 1.055.580 tokens) |
| Tipos de cuantizacion | EXL3 (~2,8 bpw en expertos enrutados); FP8, BF16 y MXFP4 en el resto de tensores |
| Idiomas soportados | no disponible en la model card (el autor reporta pruebas multilingues) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek AI, y este pack es una cuantizacion selectiva: no se ha recuantizado el modelo completo, sino que se ha hecho una seleccion por experto entre dos packs EXL3 publicos para que el modelo completo, el drafter DSpark y una cache KV de 1M tokens quepan en tarjetas de 32 GB. Las capas densas, de atencion, Engram y MTP conservan los pesos oficiales FP8/BF16/MXFP4. El autor cita como punto de partida el pack DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw de 0xSero, que fue el primero en ejecutarse en 8xV100.

El motor de inferencia es un port SM70 de 1Cat-vLLM con mejoras propias: replay del decodificador en prefill (las capas 21-39 solo procesan las ultimas 3.072 filas de cada peticion), atencion dispersa WMMA fusionada para prefill, kernel MoE EXL3 por bloques, tablas Engram residentes en RAM (hugepages), prefill por capas entre pasos de decode, kernels de indexer fusionados, indexer de decode fusionado capturable en grafo y correccion del tap fp16 de DSpark. Todas las mejoras van detras de flags VLLM_DS41_* y se validaron contra un oraculo fp32. La decodificacion especulativa usa DSpark con k=5.

## Capacidades

- Generacion de texto en chat, prosa, codigo y JSON estructurado.
- Razonamiento y matematicas (el autor reporta pruebas de math con DSpark).
- Vision: torre de vision y aligner oficiales en ejecucion, con entrada de imagenes via `image_url` de OpenAI, hasta 64 imagenes por prompt y hasta 1.024 tokens de prompt por imagen.
- Tool calling: acepta contenido `image_url` incluso dentro de resultados de herramientas.
- Agentes y razonamiento multi-paso: sesiones agenticas de codigo contra servidor vivo con unos 80 tok/s de decode promedio y AL de 4,3.
- Multilingue: el autor reporta pruebas multilingues en benchmarks de aceptacion especulativa.
- Contexto muy largo: needles de 64K, 256K y 512K pasan; contexto nativo de 1M.
- Decodificacion especulativa DSpark integrada.

## Casos de uso

- Sesiones agenticas de programacion: el modelo mantiene contexto de 1M tokens y tool calling, con unos 80 tok/s de decode en uso real y AL de 4,3, adecuado para agentes que editan repositorios grandes.
- Generacion de JSON estructurado en produccion: alcanza 65,9 tok/s en un stream y 103,3 tok/s en dos streams con AL de 4,35, lo que lo hace apto para pipelines de extraccion de datos y APIs con salida validada.
- Analisis de documentos largos: con contexto de 1M y needles de 512K superados, puede resumir o consultar contratos, expedientes o codebases completos sin trocear.
- Atencion al cliente multi-turno: el pool KV de 1.055.580 tokens permite conversaciones largas con historial extenso; el rendimiento en chat es de 35,0 tok/s por stream y 57,3 tok/s con dos streams.
- Procesamiento de imagenes y capturas: la torre de vision lee capturas de pantalla dentro de resultados de herramientas en 1,2 s y una imagen de 2400x1600 en 5,3 s, util para agentes que interpretan interfaces o documentos escaneados.
- Despliegue en infraestructura Volta existente: permite reutilizar nodos con 8xV100-SXM2-32GB para servir un MoE de ultima generacion a 1M de contexto, sin adquirir GPU mas modernas.
- Evaluacion e investigacion de cuantizacion: el pack sirve como referencia reproducible de seleccion por experto con metricas de KL (0,0358 frente al oraculo fp32, 95,79 % top-1) y pruebas de autoconsistencia.

## Benchmarks y rendimiento

Rendimiento de decode con DSpark k=5, temperatura 0, contexto de 1M (AL = tokens por paso de verificacion, bonus incluido):

| Contenido | 1 stream | AL | 2 streams | Build anterior, 1 stream |
|---|---|---|---|---|
| Codigo | 64,9 tok/s | 4,38 | 95,5 tok/s | 43,8 tok/s |
| JSON estructurado | 65,9 tok/s | 4,35 | 103,3 tok/s | 44,4 tok/s |
| Chat | 35,0 tok/s | 2,27 | 57,3 tok/s | 29,1 tok/s |
| Prosa | 34,5 tok/s | 2,25 | 52,3 tok/s | 26,3 tok/s |

Otras metricas del build actual:

| Metrica | Valor |
|---|---|
| KL frente al oraculo fp32 | 0,0358; 95,79 % top-1 (3.134 posiciones) |
| Autoconsistencia | PASS, peor media 0,0237 |
| Prefill, 1 stream | 2.985 / 3.231 / 3.194 tok/s a 8K / 32K / 128K |
| Decode a contexto largo | 51,0 tok/s a 8K; 52,6 tok/s a 128K (TTFT 3,2 s / 40,9 s) |
| Prefill 32K con otro stream decodificando | prefill 1.460 tok/s; el stream de decode mantiene 56,0 tok/s |
| Contexto | 1.048.576 tokens; pool KV 1.055.580; needles 64K/256K/512K PASS |

Tras la correccion del tap fp16 de DSpark, en 12 prompts de aceptacion a un stream: codigo 43,5 -> 62,7 tok/s, math 42,8 -> 63,7, JSON 45,7 -> 67,5, multilingue 31,9 -> 45,9, chat 29,4 -> 35,3, prosa 26,3 -> 31,7. La aceptacion del primer draft en codigo paso de 0,49 a 0,90.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack esta dimensionado para 8x Tesla V100-SXM2-32GB (256 GB de HBM2 con NVLink); el repo ocupa 218,6 GB. Los pesos de la torre de vision (926 MiB en FP16) se mantienen en memoria host fijada y se transmiten por imagen.
- GPU recomendadas: 8x Tesla V100-SXM2-32GB. No se indica compatibilidad con otras GPU en la informacion disponible.
- GPU consumer: no disponible; el pack esta orientado a sm_70 (Volta) y no se menciona soporte en tarjetas consumer.
- Despliegue: 1Cat-vLLM con el port SM70 (flags VLLM_DS41_*, VLLM_V41_NATIVE=1, VLLM_V41_KV_SHARD=1); lanzadores `recipe/serve_gpubox_exl3.sh` (2026-10-21) y `v100/serve_ds41.sh` (build actual). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 3,2 s a 8K y 40,9 s a 128K; decode de 34,5 a 65,9 tok/s segun contenido; prefill de 2.985 a 3.231 tok/s; imagenes: 0,8 s (texto), 5,3 s (2400x1600), 1,2 s (captura en tool result).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-EXL3-franken-v100 (este) | no disponible (MoE, ~2,8 bpw en expertos) | 1.048.576 | 34,5-65,9 tok/s decode en 8xV100; KL 0,0358 | MIT | Hugging Face, 226 descargas, 8 likes |
| DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw (0xSero) | no disponible (MoE, 2,7 bpw) | no disponible | primer pack en ejecutarse en 8xV100; base de comparacion | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-EXL3-franken-v100 (philbert440) | no disponible (MoE, 3,125 bpw calibrado, 40/40 capas) | no disponible | sucesor recomendado, sin capas de 2 bits | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base oficial) | no disponible | 1.048.576 (nativo) | FP8/BF16/MXFP4 sin cuantizar | no disponible | Hugging Face (deepseek-ai) |

## Limitaciones y advertencias

- El propio autor marca este pack como superado por DeepSeek-V4.1-Flash-1214-EXL3-franken-v100 (3,125 bpw calibrado, cero capas de 2 bits) para nuevos despliegues.
- La cuantizacion a ~2,8 bpw en expertos introduce perdida frente al modelo oficial: KL de 0,0358 y 95,79 % top-1 frente al oraculo fp32.
- Requiere hardware muy especifico (8xV100-SXM2-32GB con NVLink) y un port de vLLM no estandar (1Cat-vLLM SM70), con flags propios; no hay soporte documentado en otros motores.
- El lanzador `recipe/serve_gpubox_exl3.sh` de 2026-10-21 es solo texto; la entrada de imagenes requiere el build posterior `v100/serve_ds41.sh`.
- La model card no documenta sesgos, idiomas soportados ni restricciones de uso comercial; la licencia MIT se hereda del repo, pero conviene verificar la licencia del modelo base oficial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las metricas publicadas son de fidelidad numerica frente al oraculo, no de calidad factual.
- El rendimiento en chat y prosa (34,5-35,0 tok/s) es notablemente inferior al de codigo y JSON (64,9-65,9 tok/s), lo que condiciona la eleccion de casos de uso.
- El contexto de 1M implica TTFT de 40,9 s a 128K, relevante para aplicaciones interactivas.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/DeepSeek-V4.1-Flash-1017-EXL3-franken-v100
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sucesor recomendado: https://huggingface.co/philbert440/DeepSeek-V4.1-Flash-1214-EXL3-franken-v100
- Pack de partida (0xSero): https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw
- Motor 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
- Repositorio del port SM70: https://github.com/philbert440/deepseek-v4.1-v100
- Release del build de octubre 2026: https://github.com/philbert440/deepseek-v4.1-v100/releases/tag/ds41-vision-20261025b
