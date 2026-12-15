# TheUnderscore/Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused es una cuantizacion NVFP4 (float4) generada con `nvidia-modelopt` 0.48.0 sobre el finetune `nokeepai/Qwen4-35B-A3B-Unbound` (v1.4), un modelo MoE multimodal de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token. El checkpoint reduce el peso de 113,7 GB a 46,9 GB manteniendo en BF16 atencion, embeddings, normas, `lm_head`, MTP y hyper-connections, y comprimiendo los expertos MoE a NVFP4 con grupo de 16 y la tabla n-gram (PLE/Engram) a FP8 E4M3 por tensor.

Su relevancia practica es que permite ejecutar un MoE de 35B en GPUs Volta (SM70) de 16 GB mediante el fork 1Cat-vLLM, algo que la version v1.3 no lograba porque el bloque fusionado gate+up no compartia escala global y forzaba el fallback TurboMind. El pipeline declarado es `image-text-to-text`, con soporte de ingles, chino y multilingue, y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`) con hyper-connections, MTP y tabla n-gram PLE/Engram |
| Parametros totales | 42.730.400.403 (metadatos del Hub); el nombre del checkpoint indica 35B-A3B |
| Parametros activos | 3B (segun el identificador `A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 por tensor en tabla n-gram; BF16 en atencion, embeddings, normas, `lm_head`, MTP y hyper-connections |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 46,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de la familia Qwen4 con 35B de parametros totales y 3B activos, orientado a tareas de imagen-texto-a-texto. Incluye componentes propios de Qwen4 como hyper-connections, MTP (multi-token prediction) con sus propios expertos y una tabla n-gram (PLE/Engram) de aproximadamente 20 GB dentro del payload. La cuantizacion es data-free y basada en amax, aplicada capa a capa en streaming por CPU (un experto cada vez) con `NVFP4QTensor.quantize` y `FP8QTensor.quantize` de `nvidia-modelopt` 0.48.0.

La innovacion clave del pack es que el bloque fusionado gate_proj+up_proj comparte una unica escala global, de modo que se cumple la comprobacion "skinny-scale" de SM70 y no se fuerza el fallback TurboMind del MoE. El esquema NVFP4 es byte a byte equivalente al usado por RadixArk/Venus en sus releases de Qwen4-35B-A3B: factor de escala `weights_scaling_factor_2 = amax / (6 * 448)`, `input_scale` fijado a 1.0, expertos MTP en BF16 y tabla n-gram en FP8 E4M3 por tensor. No se han publicado datos de tokens de entrenamiento ni de composicion del dataset para el finetune Unbound v1.4 en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, con modo de razonamiento ("low" thinking recomendado para chat y escritura).
- Procesamiento de imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento y matematicas segun el modelo base Qwen4-35B-A3B.
- Generacion de codigo (capacidad heredada del base; no hay benchmarks publicados en este checkpoint).
- Capacidad multilingue: ingles, chino y otros idiomas.
- Finetune "uncensored"/"unbound": el autor elimina mecanismos de rechazo del modelo base.
- Compatible con despliegue en vLLM mediante el fork 1Cat-vLLM (build Volta/SM70) y con endpoints compatibles.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en ingles y chino con un MoE de 35B que activa solo 3B por token, lo que reduce el coste de inferencia frente a un denso de 35B.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como asistente de revision y generacion en repositorios, con el modelo base Qwen4 aportando capacidad de codigo.
- Asistentes multimodales de imagen: el pipeline `image-text-to-text` permite describir imagenes, extraer informacion de capturas o responder preguntas sobre diagramas.
- Despliegue en hardware Volta de 16 GB: el pack NVFP4-fused esta disenado para 2x16 GB con `tensor_parallel_size=2` y tiering de la tabla n-gram a CPU (`-lzm on` o `-ot per_layer_token_embd=CPU`), habilitando inferencia local en GPUs de gama profesional antigua.
- Prototipado de agentes y razonamiento multi-paso: el modo thinking y la ventana de contexto permiten cadenas de razonamiento, siempre que se ajuste `max_model_len` al presupuesto de VRAM.
- Investigacion sobre cuantizacion NVFP4: el script `quantize-nvfp4-qwen4.py` incluido sirve como referencia reproducible para cuantizar MoE Qwen4 con `nvidia-modelopt`.
- Chat creativo y roleplay: el finetune Unbound y el preset de SillyTavern (min-p 0.05, temperature 0.7, top_p 0.95, top_k 20) estan orientados a este uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 46,9 GB; la tabla n-gram (PLE) ocupa aproximadamente 20 GB y puede sacarse de VRAM con `-lzm on` (lazy mmap) o `-ot per_layer_token_embd=CPU` (nunca ambas a la vez).
- Configuracion de referencia del autor: 2x16 GB con `tensor_parallel_size=2`, lo que implica que el modelo cabe en dos GPUs Volta de 16 GB (por ejemplo V100 16GB o Tesla T4 con SM70/SM75).
- GPU recomendadas: el pack esta optimizado para SM70 (Volta) mediante el fork 1Cat-vLLM; no hay datos de rendimiento en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no hay confirmacion para GPUs consumer; el requisito minimo documentado es 2x16 GB.
- Opciones de despliegue: 1Cat-vLLM (build Volta/SM70) es el runtime probado; el pipeline `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| TheUnderscore/Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused | 42,7B totales / 3B activos | no disponible | NVFP4 + FP8 + BF16 | Apache 2.0 | Fused gate+up, cabe en 2x16 GB SM70 |
| nokeepai/Qwen4-35B-A3B-Unbound (v1.4) | 35B-A3B | no disponible | BF16 (113,7 GB) | Apache 2.0 | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | BF16 | Apache 2.0 | Modelo original de Qwen |
| RadixArk/Venus Qwen4-35B-A3B (packs NVFP4) | 35B-A3B | no disponible | NVFP4 | no disponible | Mismo esquema de cuantizacion, numericamente intercambiable |

## Limitaciones y advertencias

- Al ser un finetune "uncensored", el modelo puede generar contenido que el base rechazaria; requiere filtros y politicas de uso en produccion.
- La cuantizacion NVFP4 introduce perdida de precision en los expertos MoE; no se han publicado evaluaciones de degradacion frente al BF16.
- La tabla n-gram de ~20 GB obliga a tiering en CPU en configuraciones de 16 GB, lo que anade latencia y complejidad operativa.
- Requiere un fork especifico de vLLM (1Cat-vLLM, build Volta/SM70); no es compatible con vLLM upstream sin adaptaciones.
- El contexto maximo no esta documentado; el ejemplo usa `max_model_len=8192`, pero no confirma el limite real.
- La model card remite al modelo base para instrucciones de prompting; no hay guia propia completa.
- El checkpoint tiene 0 descargas y 0 likes en el Hub, sin validacion comunitaria.
- Licencia Apache 2.0 heredada del base, pero el finetune Unbound puede tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-Unbound-v1.4-NVFP4-fused
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
