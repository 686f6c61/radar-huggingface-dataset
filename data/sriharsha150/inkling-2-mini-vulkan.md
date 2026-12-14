# sriharsha150/inkling-2-mini-vulkan

## Resumen

Inkling-2-Mini Raw Vulkan Engine es un motor de inferencia independiente escrito en C++17 y GLSL que ejecuta el modelo thinkingmachines/Inkling-2-Mini sobre GPUs AMD RDNA 4 mediante Vulkan 1.3, sin depender de ningun runtime de machine learning (PyTorch, llama.cpp, vLLM). Lo desarrolla el usuario sriharsha150 y se publica bajo licencia Apache 2.0. El repositorio contiene dos variantes: `v2/`, una compilacion limpia recomendada con WMMA hardware, y `v1/`, la implementacion original en Python/C con WGSL y CPU ViT.

El motor esta optimizado para un unico acelerador: AMD Radeon AI PRO R9700 (32 GB, RDNA 4, Linux RADV), sirviendo como backend de un agente de programacion de contexto largo. Implementa decodificacion especulativa con MTP (multi-token prediction) de DFlare, cache KV hibrida de 128.000 tokens (8,12 GiB) con atencion de ventana deslizante de 1.024 tokens en 40 capas y atencion global completa en solo 8 capas, ademas de cuantizacion FP8 E4M3 al vuelo y soporte NVFP4/MXFP8 para las capas MoE.

Su relevancia radica en demostrar que es posible servir un modelo hibrido con atencion lineal y convoluciones cortas a velocidades competitivas (hasta 167,7 tok/s en codigo con decodificacion especulativa) sobre hardware AMD consumer/prosumer sin stack CUDA, manteniendo coincidencia bit-exacta de 500/500 tokens frente a una referencia F32 de llama.cpp en el modo por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 48 capas logicas (4 prelude + 3 pasadas de 12 capas compartidas + 8 epilogue), atencion con sliding window + global, convoluciones cortas de profundidad 4, MoE en epilogue |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE parcial, sin cifra publicada) |
| Longitud de contexto | 128.000 tokens (cache KV hibrida de 8,12 GiB) |
| Tipos de cuantizacion | BF16/FP32 exacto, FP8 E4M3 (proyecciones densas), NVFP4 (MoE GEMM), MXFP8 (epilogue MoE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (el motor carga pesos nativos del modelo base; se menciona un GGUF nativo de 49 GiB y una referencia F32 de 98 GiB) |

## Arquitectura y entrenamiento

El motor no entrena el modelo, sino que lo sirve. La arquitectura del modelo base Inkling-2-Mini, segun la model card del motor, consta de 48 capas logicas organizadas en un bucle hibrido: 4 capas fisicas de prelude, tres pasadas del mismo bloque de 12 capas (il 4..15, 16..27, 28..39) con un banco de atencion residual entre pasadas y controladores, y 8 capas fisicas de epilogue con MoE en MXFP8. El vocabulario de salida es de 200.058 tokens. La cache KV es hibrida: 40 capas usan un ring buffer fijo de 1.024 tokens (sliding window) y solo 8 capas mantienen atencion global completa, lo que permite 128.000 tokens de contexto en 8,12 GiB.

El motor implementa detalles tecnicos notables: WMMA hardware en RDNA 4 via `VK_KHR_cooperative_matrix` (16x16x16 FP16 a FP32, Wave64) con escalado de entrada 1/16 en FlashAttention-2 para evitar desbordamiento por outliers; factorizacion `outer` en el epilogo FP32 del GEMM NVFP4; rollback por paso de `short_conv` (29,2 MiB) para verificar decodificacion especulativa; cache de prefijos LCP con checkpoints en frontera de turno; y decodificacion especulativa adaptativa con DFlare MTP (3 capas + Markov RNN) que elige entre borrador K=7 y decodificacion B=1 segun la tasa de aceptacion. No se dispone de informacion sobre el dataset de entrenamiento ni sobre fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (el motor parsea las etiquetas think y las separa del texto y de las tool_calls en la respuesta JSON).
- Generacion de codigo, con modo de decodificacion especulativa que alcanza 167,7 tok/s en tareas de codigo.
- Soporte de tool calling / function calling: el servidor OpenAI-compatible (`server.py`) parsea `tool_calls` desde la salida del modelo.
- Soporte de agentes multi-paso: disenado explicitamente como backend de un agente de programacion de contexto largo, con cache de prefijos y checkpoints en frontera de turno.
- Contexto largo de hasta 128.000 tokens con atencion hibrida.
- Capacidades multilingues: no disponible.
- Capacidades de vision: la variante v1 menciona una implementacion CPU ViT, lo que sugiere soporte de vision en el modelo base, aunque no se detalla en la informacion disponible.

## Casos de uso

- Agente de programacion autonomo: el motor esta optimizado para servir a un agente de codigo con contexto de hasta 128.000 tokens, reutilizando cache KV entre turnos mediante checkpoints en frontera de turno y decodificacion especulativa adaptativa; es adecuado porque mantiene 85,1 tok/s incluso a 40.000 tokens de profundidad.
- Autocompletado de codigo en IDE: con 133,5-167,7 tok/s en contextos cortos de codigo, el modelo puede alimentar completados multi-linea casi interactivos sobre una R9700.
- Servidor local compatible con OpenAI: `server.py` expone `/v1/completions` y `/v1/chat/completions` con API key Bearer en 127.0.0.1, lo que permite integrarlo con clientes y frameworks existentes sin adaptadores.
- Procesamiento de repositorios completos: la ventana de 128.000 tokens y el prefill de 1.280-1.380 tok/s a 25-40k permiten ingerir archivos y diffs extensos para revision o refactorizacion.
- Despliegue en hardware AMD sin CUDA: util para equipos con GPUs RDNA 4 que no pueden usar vLLM o llama.cpp con aceleracion CUDA, ya que el motor solo requiere Vulkan 1.3 y RADV.
- Evaluacion de modelos hibridos con atencion lineal: el motor sirve como banco de pruebas reproducible (500/500 tokens exactos frente a F32) para validar implementaciones de arquitecturas con sliding window y convoluciones cortas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card del motor (medianas de 5 ejecuciones tras 1 de calentamiento, en una R9700 en reposo):

| Metrica | v1 (motor original) | v2 Exacto (BF16/FP32) | v2 --fp8 (denso) |
|---|---|---|---|
| Prosa B=1 (tok/s) | 91,3 | 86,8 | 111,7 |
| Codigo 1 con MTP (tok/s) | 117,8 | 133,5 | 130,9 |
| Codigo 2 con MTP (tok/s) | 88,6 | 142,7 | 167,7 |
| Profundidad 40k con MTP (tok/s) | 61,8 (a 32k) | 85,1 | 84,3 |

| Prefill en frio | v1 @ 4k | v1 @ 32k | v1 @ 50k | v2 @ 25k | v2 @ 40k |
|---|---|---|---|---|---|
| Tokens/s | 388 | 291 | 253 | 1.380,8 | 1.280 |

Puertas de requisitos del autor: coincidencia exacta 500/500 frente a referencia F32 de llama.cpp (`-fa off`) en CLI y servidor (PASS); 500/500 tras prompt de 20k no verificado (bloqueado por falta de clave F32 de 20k; el GGUF nativo de 49 GiB dio 53/500 frente a F32); codigo >= 130 tok/s (PASS); prosa >= 100 tok/s (falla en exacto con 86,8, pasa con --fp8 con 111,7); 40k >= 70 tok/s (PASS con 85,1); prefill 25k >= 600 tok/s (PASS con 1.380,8).

## Requisitos de hardware

- GPU objetivo: AMD Radeon AI PRO R9700 (32 GB, RDNA 4) con Linux RADV; el autor no reporta pruebas en otras GPUs.
- VRAM: el motor esta disenado para 32 GB; la cache KV de 128.000 tokens ocupa 8,12 GiB, el checkpoint de `short_conv` 29,2 MiB y la cuantizacion FP8 al vuelo 1,03 GiB. El peso total del modelo no se detalla en la informacion disponible.
- No se menciona compatibilidad con GPUs NVIDIA ni con CUDA; el motor usa Vulkan 1.3 y `VK_KHR_cooperative_matrix`, disponible en RDNA 4.
- Despliegue: binario C++17 unico (`inkling_vk.cpp` + `vk_abi.h`), 45 shaders GLSL compilados con `glslc`, servidor Python stdlib sin dependencias. No usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; 111,7-167,7 tok/s en decodificacion y 1.280-1.380 tok/s en prefill de contexto largo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos o motores de inferencia, ni datos de modelos de la misma categoria (mismo tamano o misma tarea) que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- El motor esta validado unicamente en una AMD Radeon AI PRO R9700 con RADV; no hay evidencia de funcionamiento en otras GPUs, incluida NVIDIA.
- La coincidencia exacta 500/500 solo esta verificada en contextos cortos; a 20k tokens queda sin verificar y el GGUF nativo de 49 GiB mostro 53/500 frente a la referencia F32, lo que indica divergencia numerica en configuraciones no exactas.
- El modo exacto no alcanza el objetivo de 100 tok/s en prosa (86,8 tok/s); solo el modo `--fp8` lo supera, con la perdida de precision asociada a la cuantizacion.
- La decodificacion especulativa depende de la tasa de aceptacion; en prosa el motor cae a B=1 y el rendimiento baja.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de sesgo o alucinacion del modelo base.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) puede tener condiciones propias que conviene revisar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto de autor individual sin validacion externa.
- La fecha de creacion (2026-11-21) es posterior a la fecha actual de referencia, lo que sugiere que los datos pueden ser inconsistentes o corresponder a un entorno de prueba.

## Enlaces

- Repositorio del motor: https://huggingface.co/sriharsha150/inkling-2-mini-vulkan
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
