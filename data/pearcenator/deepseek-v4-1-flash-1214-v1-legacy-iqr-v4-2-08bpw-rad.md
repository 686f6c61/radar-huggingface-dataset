# Pearcenator/DeepSeek-V4.1-Flash-1214-V1-Legacy-IQR-V4-2.08bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-V1-Legacy-IQR-V4-2.08bpw-RAD es una cuantizacion multi-tasa IQR-V4 del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Pearcenator en Hugging Face. Se trata de un contenedor especifico para el motor de inferencia Radiance (C++/HIP) sobre GPUs AMD RDNA4 (gfx1201), con un peso de repositorio de 270,5 GB (251,94 GiB). El modelo subyacente es un Mixture-of-Experts de 763 binelios de parametros totales y aproximadamente 32B activos, con una torre de vision ViT nativa de 32 capas, pipeline image-text-to-text.

El contenedor aplica una cuantizacion multi-tasa con precisiones mixtas u4/u3/u2, MLA con INT8 rotado, un drafter DSpark de tres etapas acopladas y cuantizacion GPTQ/TRELLIS. Incluye un gate KLD medido contra el contenedor IQR-V4 de las olas 0-2, no contra el modelo nativo. La relevancia de esta publicacion radica en ser una de las primeras cuantizaciones de alto rendimiento orientadas especificamente a hardware AMD RDNA4 para un modelo MoE de mas de 700B parametros.

El autor advierte de que esta version Legacy debe sustituirse por la V2 (1,83 bpw, 236,09 GiB), mas pequena y rapida. Aun asi, la V1 conserva interes como referencia de un preset que soporta una ventana de contexto de hasta 400.000 tokens sobre 4 tarjetas de 32 GiB (128 GiB de VRAM total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA sparse YOCO-RCO (40 capas), 2 capas Engram PLE, drafter DSpark de 3 etapas y torre ViT nativa de 32 capas |
| Parametros totales | 763B |
| Parametros activos | ~32B |
| Longitud de contexto | Hasta 400.000 tokens (segun preset); 131.072 en configuraciones TP4/256 y TP3; 32.768 en TP4/64 GiB |
| Tipos de cuantizacion | Multi-tasa IQR-V4: u4/u3/u2 (2,08 bpw global), MLA en INT8 rotado, cuantizacion GPTQ y TRELLIS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor Radiance (.rad) en formato safetensors-like con cuantizacion propietaria; 251,94 GiB |
| Tamano del repositorio | 270,5 GB |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con 384 expertos y aproximadamente 32B parametros activos de 763B totales. Incorpora atencion MLA sparse distribuida en 40 capas bajo el esquema YOCO-RCO (You Only Cache Once / Recurrent Context Observer), que reduce la memoria KV cacheada al reutilizar estados entre capas. Adicionalmente, el modelo cuenta con 2 capas Engram PLE (Positional Learned Embeddings), un drafter DSpark de 3 etapas acopladas para decodificacion especulativa y una torre de vision ViT nativa de 32 capas que permite entrada image-text-to-text.

La cuantizacion de este contenedor aplica tecnicas de cuantizacion multi-tasa con soporte para tres precisiones segun la tasa de bits objetivo: u4 (4 bits), u3 (3 bits) y u2 (2 bits). La atencion MLA se mantiene en INT8 con rotacion para reducir la perdida, y los expertos usan GPTQ junto con TRELLIS para la descomposicion de matrices. El gate KLD se mide frente al contenedor IQR-V4 de las olas 0-2, no contra el modelo nativo, lo que significa que la fidelidad reportada es relativa a ese contenedor intermedio y no al checkpoint original de DeepSeek. Los datos de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en conversaciones multi-turno con ventana de contexto de hasta 400.000 tokens en el preset TP4/256 GiB.
- Razonamiento y matemáticas evaluados con la variable de razonamiento (reasoning); se reportan tasas de decodificacion de 135,4 a 135,9 tok/s en presets TP4.
- Generacion y edicion de codigo, con cifras de 115,7 tok/s en el release gate y 141,2 tok/s en TP4/192 GiB.
- Capacidades de vision: torre ViT nativa de 32 capas, pipeline image-text-to-text, con colocacion configurable (`vision-tower-placement: ram`).
- Tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes multietapa: el drafter DSpark de 5 tokens acoplados proporciona decodificacion especulativa con 2,29 tokens/step aceptados.
- Modo de razonamiento con `reasoning_effort` configurable (max, xhigh), corregido en la plantilla minja del repo.
- Capacidades multilingues: no disponible (no se declaran idiomas en la model card ni en los metadatos).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con resets a fronteras de 8.192 tokens o instantaneas del prompt, soportando hasta 400.000 tokens de contexto en el preset TP4/256 GiB, lo que permite mantener hilos largos sin perder informacion.
- Generacion de codigo en produccion: con 139-141 tok/s en presets TP4, integrable en pipelines de CI/CD para generacion y revision de codigo, siempre que se verifique el comportamiento con tool calling (no documentado explicitamente).
- Analisis de documentos extensos con vision: la torre ViT nativa permite procesar imagenes de capturas o PDFs junto con texto de hasta 400.000 tokens, util para extraccion de informacion de informes tecnicos.
- Edicion de archivos y refactorizacion: el perfil `file editing` fue medido en 130,7 tok/s, adecuado para tareas de modificacion de ficheros de gran tamano con contexto largo.
- Resumen de conversaciones y documentos: perfil `summarization` medido a 109,9 tok/s; el contexto extendido reduce la perdida de informacion en resumenes de corpus largos.
- Razonamiento matematico y analisis de problemas: el modo `reasoning_effort` con max/xhigh permite dedicar mas tokens de computo a problemas complejos antes de generar la respuesta.
- Despliegue en infraestructura AMD RDNA4: el contenedor esta optimizado para GPUs gfx1201 con motor Radiance, permitiendo servir el modelo en hardware AMD sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos publicados son mediciones de rendimiento del motor Radiance en hardware concreto:

| Metrica | TP4/256 GiB | TP4/192 GiB | TP4/128 GiB | TP3/256 GiB |
|---|---|---|---|---|
| Contexto | 400.000 | 131.072 | 131.072 | 262.144 |
| Secuencias concurrentes | 16 | 8 | 6 | 6 |
| Decode ponderado (tok/s) | 115,7 | 141,2 | 139,5 | 106,4 |
| Prosa (tok/s) | no disponible | 65,6 | 65,6 | 49,8 |
| Razonamiento (tok/s) | no disponible | 135,4 | 135,9 | 101,8 |
| Prefill 16K (tok/s) | 3.926 | 4.869 | 4.571 | 2.972 |
| Prefill 32K (tok/s) | 4.151 | no disponible | no disponible | no disponible |
| Prefill 64K (tok/s) | 3.894 | no disponible | no disponible | no disponible |
| TTFT p50 | 122 ms | no disponible | no disponible | no disponible |

Estas cifras se midieron en 4x AMD Radeon AI PRO R9700 32 GB (128 GiB de VRAM, 210 W de limite), con `tp-wire: exact` y 44 casos de exactitud a cuatro formas, todas identicas con y sin `prefill skip`. Los datos de la ola 1 medidos en diciembre de 2026 en el preset 8.192 sobre 65.536 reportan 101,1 tok/s ponderados (139,3 JSON, 130,7 edicion de archivos, 109,9 resumen, 101,5 matematicas, 100,7 codigo, 81,1 razonamiento) con un paso de decode+verify de 23,80 ms y 2,29 tok/step aceptados en DSpark de 5 tokens.

## Requisitos de hardware

- VRAM estimada: 32 GiB por GPU en configuracion TP4 (4x32 GiB), 251,94 GiB totales de contenedor repartidos con offload a host RAM. La KV cache reportada para V2 es de 9,51 GiB por tarjeta; para V1 no se especifica pero los presets TP4 asumen 128 GiB de VRAM total.
- GPU recomendadas: AMD Radeon AI PRO R9700 32 GB (gfx1201), hardware objetivo del contenedor. No hay soporte documentado para NVIDIA/CUDA; el motor Radiance usa HIP.
- Memoria host: los presets TP4 requieren entre 64 y 256 GiB de host RAM (~77.824 MiB de pool de host en el release gate). En TP4/64 GiB solo se alcanzan 32.768 tokens de contexto.
- Cabe en consumer GPU: no, con margen amplio. El modelo requiere cuatro GPU de 32 GiB profesionales mas host RAM masiva; no cabe en RTX 4090 (24 GiB) ni en consumer de gama alta.
- Opciones de despliegue: motor Radiance (C++/HIP) sobre ROCm; el repositorio incluye configuraciones ds41-tpN-XXgib.yaml. No hay soporte documentado para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: TTFT p50 de 122 ms; prefill de 3.926 tok/s a 16K y 3.894 tok/s a 64K en TP4/256 GiB; decode ponderado de 115,7 tok/s en TP4/256 GiB y hasta 141,2 tok/s en TP4/192 GiB.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad | Hardware |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 V1 (este, IQR-V4) | 763B | ~32B | 400.000 (TP4/256) | MIT | Radiance / AMD RDNA4 | 4x R9700 32 GB |
| DeepSeek-V4.1-Flash-1214 V2 (IQR-V4) | 763B | ~32B | no disponible en V2 | MIT | Radiance / AMD RDNA4 | 4x R9700 32 GB |
| DeepSeek-V4.1-Flash-1214 (nativo) | 763B | ~32B | no disponible | MIT (heredada) | Hacking/depende de pesos en HF | GPU grandes o multi-GPU |
| DeepSeek-V3 / modelos MoE similares de ~700B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa entre V1 y V2 del mismo autor es la mas relevante: V2 reduce el tamano a 236,09 GiB (1,83 bpw), con 121,2 tok/s en 20 pasos y 7.441,0 tok/s de prefill a 64K, usando 9,51 GiB por tarjeta de KV con `prefill-staging: "off"`. V1 mantiene 251,94 GiB y ofrece presets de hasta 400.000 tokens de contexto en TP4/256 GiB, lo que puede ser preferible si se necesita ese contexto. No se ha localizado informacion sobre alternativas fuera de la familia DeepSeek comparables en esta misma cuantizacion IQR-V4.

## Limitaciones y advertencias

- El autor advierte de que esta version V1 es Legacy y recomienda migrar a V2; mantener V1 requiere descargar la rama `main` de RadianceTP4-Lab (PR #52 o posterior) y la plantilla minja `deepseek41-1214-minja.jinja` actualizada para corregir problemas de `reasoning_effort`.
- El gate KLD compara contra el contenedor IQR-V4 de las olas 0-2, no contra el modelo nativo; la calidad reportada es relativa y no equivale a la del checkpoint original.
- El motor Radiance usa HIP/ROCm y esta orientado exclusivamente a AMD RDNA4 (gfx1201); no hay soporte documentado para CUDA, Apple Silicon u otros backends.
- No se han publicado benchmarks academicos (MMLU, HumanEval, GSM8K); el rendimiento se reporta solo en tok/s para tarefas especificas de un mix.
- Riesgo de alucinacion: no evaluado tecnicamente en la informacion disponible; los casos de exactitud (44 a cuatro formas) miden consistencia, no correccion factual.
- El formato de pesos es propietario (.rad) y no es compatible con safetensors o GGUF estandar, lo que limita su portabilidad.
- El contexto efectivo varia drasticamente segun la configuracion: 400.000 tokens en TP4/256 GiB frente a 32.768 en TP4/64 GiB, con degradacion en latencia de turnos de seguimiento.
- En licencia MIT aplica al contenedor, pero el uso comercial del modelo base debe verificarse contra los terminos de DeepSeek.
- Los datos de idiomas soportados no estan disponibles, por lo que no se puede garantizar calidad multilingue.

## Enlaces

- Repositorio Hugging Face (este contenedor): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V1-Legacy-IQR-V4-2.08bpw-RAD
- Contenedor V2 recomendado por el autor: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Repositorio RadianceDeepSeek41: https://github.com/Pearcenator/RadianceDeepSeek41
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
