# Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-GPTQ-LowLatency es una cuantizacion INT4 del modelo MoE Qwen4-35B-A3B, publicada por el usuario Twu31 sobre el modelo base Qwen/Qwen4-35B-A3B. El checkpoint combina GPTQ INT4 con agrupacion G32, kernel Marlin W4A16 y un predictor nativo de dos tokens (MTP-2, multi-token prediction) integrado en los propios pesos, disenado para despliegues de baja latencia en un unico GPU.

El modelo esta orientado a agentes de voz y chat en tiempo real: segun la model card, con MTP-2 activo el 99,26 % de las respuestas cortas en chino se completaron en menos de 100 ms en una prueba de un solo cliente, con una media de nueve tokens por respuesta. La receta cuantiza 220 proyecciones adicionales (expertos compartidos, Gated DeltaNet y Qwen Sparse Attention) y el output head de 248.320 tokens, ahorrando 2,16 GB mas alla de los expertos enrutados.

Es relevante porque demuestra una receta completa de cuantizacion + decodificacion especulativa nativa servible con vLLM estandar, sin modelo draft separado, y con una reduccion del 17-22 % en latencia P95 y un 19 % mas de respuestas por segundo con ocho clientes concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas Gated DeltaNet y Qwen Sparse Attention |
| Parametros totales | 35B (segun nombre del modelo); recuento no verificado |
| Parametros activos | A3B (aproximadamente 3B activos, segun nombre del modelo); recuento no verificado |
| Longitud de contexto | Configurado en 1.536 tokens en el ejemplo de despliegue (prompt + respuesta); longitud maxima nativa no disponible |
| Tipos de cuantizacion | GPTQ INT4 G32 (W4A16 con Marlin); output head INT8 G128; cuantizacion mediante compressed-tensors |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que enruta cada token a ocho expertos por capa. Incluye expertos compartidos, proyecciones de atencion, capas Gated DeltaNet (60 entradas QKV y Z) y Qwen Sparse Attention (40 proyecciones Q/K/V/O). Esta version cuantizada comprime 220 de esas proyecciones con GPTQ INT4 G32 y usa INT8 para el output head de 248.320 tokens, frente a BF16 en cuantizaciones alternativas como palmfuture y Tech2wild. El checkpoint incluye una tabla n-gram FP8 de 20,48 GB que se mantiene en RAM del host mediante offload (`engram-config` con `cpu_offload`) y una capa MTP nativa que genera dos tokens draft por paso.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion emplea una receta de destilacion consciente de cuantizacion (QAD, quantization-aware-distillation) segun las etiquetas del modelo. Destaca la integracion de decodificacion especulativa mediante MTP-2 dentro de los propios pesos, lo que elimina la necesidad de un modelo draft independiente y reduce latencia P95 de 100,52-108,42 ms a 83,32-84,44 ms en un cliente, pasando de un 6,45 % a un 0,74 % de respuestas por encima de 100 ms.

## Capacidades

- Generacion de texto conversacional en tiempo real, optimizada para respuestas cortas (media de nueve tokens por respuesta en la evaluacion).
- Modo de razonamiento configurable mediante `enable_thinking` en `chat_template_kwargs`.
- Decodificacion especulativa nativa con MTP-2 (dos tokens draft por paso).
- Capacidad multilingue limitada a ingles y chino.
- Orientado a agentes de voz y conversaciones multi-turno.
- Soporte de servidor vLLM (0.36.0rc1 dev) con backend Marlin y compressed-tensors.
- Etiquetas que indican soporte de sglang y fp8-ple, sin detalles adicionales en la informacion disponible.
- Soporte de tool calling / function calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de voz en tiempo real: con 99,26 % de respuestas cortas finalizadas en menos de 100 ms y<MTP-2 activo, el modelo es apto para pipelines de texto-a-voz donde la latencia extremo a extremo es critica.
- Chat conversacional de baja latencia en un unico GPU: la receta cabe en un GPU de 48 GB con 64 GB de RAM del host y KV cache de 8 GiB, apropiado para despliegues de inferencia single-node.
- Atencion al cliente automatizada en chino e ingles: el modelo maneja turnos cortos con respuesta rapida y bajo coste por consulta.
- Servicios interactivos con requisitos P95 estrictos: la reduccion del 17-22 % en latencia P95 frente a cuantizaciones INT4 sin MTP justifica su uso en aplicaciones sensibles a la latencia.
- Entornos de alta concurrencia: con ocho clientes concurrentes alcanza 51,85 respuestas por segundo frente a 43,52 sin especulacion, adecuado para picos de trafico controlado.
- Despliegue en infraestructura de un solo nodo con vLLM estandar: no requiere modelo draft separado ni herramientas propietarias, simplificando operacion y mantenimiento.
- Experimentacion con cuantizacion avanzada y decodificacion especulativa para investigadores que evaluan recetas INT4 con MTP integrado.

## Benchmarks y rendimiento

La informacion proporcionada incluye datos de latencia y throughput de la propia model card, no de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Sin especulacion | MTP-2 nativo |
|---|---:|---:|
| Latencia P95 de respuesta completa, un cliente | 100,52-108,42 ms | 83,32-84,44 ms |
| Respuestas que superan 100 ms, un cliente | 6,45 % | 0,74 % |
| Throughput, ocho clientes concurrentes | 43,52 respuestas/s | 51,85 respuestas/s |
| Respuestas cortas en chino completadas en menos de 100 ms | no disponible | 99,26 % |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 44,72 GB en disco y el ejemplo se ejecuta en un GPU de 48 GB con `gpu-memory-utilization` 0.92 y 8 GiB de KV cache en BF16.
- RAM del host: 64 GB recomendados para mantener la tabla FP8 n-gram de 20,48 GB en memoria mediante offload.
- GPU recomendadas: un unico GPU de 48 GB (A6000, L40S, A40) segun la configuracion validada; no se indica compatibilidad con consumer GPUs en la informacion disponible.
- Cabe en consumer GPU: no disponible (los pesos de 44,72 GB superan la VRAM de GPUs consumer de 24-32 GB sin cuantizacion adicional).
- Opciones de despliegue: vLLM 0.36.0rc1 dev con CUDA 13.2 y Python 3.12, backend Marlin, compressed-tensors y configuracion de decodificacion especulativa MTP; la model card etiqueta tambien sglang, sin detalles de configuracion.
- Latencia y throughput: P95 de 83,32-84,44 ms en un cliente con MTP-2 y 51,85 respuestas/s con ocho clientes en un GPU de 48 GB y RAM del host de 64 GB.
- Requiere `--trust-remote-code` y dependencias especificas (tokenizer custom, wheels de vLLM dev), lo que añade complejidad al despliegue.

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Expertos compartidos (120 proy.) | Gated DeltaNet (60 QKV/Z) | Qwen Sparse Attention (40 Q/K/V/O) | Output head |
|---|---|---|---|---|---|
| palmfuture/Qwen4-35B-A3B-GPTQ-Int4 | INT4 G32 | BF16 | BF16 | BF16 | BF16 |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | INT4 G32 | BF16 | BF16 | BF16 | BF16 |
| **Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency** | INT4 G32 | INT4 G32 | INT4 G32 | INT4 G32 | INT8 G128 |

LowLatency ahorra 2,16 GB adicionales frente a las dos cuantizaciones citadas: las 220 proyecciones y el output head ocupan 1,17 GB (incluidas escalas y shape data) frente a 3,32 GB en BF16. Parametros base (35B totales, ~3B activos) y contexto maximo son identicos entre las tres variantes al compartir el mismo modelo base. Las tres usan licencia Apache 2.0. Datos detallados de contexto nativo y rendimiento academico de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza rendimiento en castellano.
- La ventana de contexto maxima nativa no se publica; la configuracion validada limita a 1.536 tokens entre prompt y respuesta.
- El checkpoint MTP-2 ocupa 44,72 GB en disco y requiere 64 GB de RAM del host por la tabla FP8 n-gram; su despliegue exige un GPU de 48 GB.
- Depende de una version dev de vLLM (0.36.0rc1.dev521), CUDA 13.2 y Python 3.12, y requiere `--trust-remote-code`; revisar el codigo del tokenizer antes de habilitar la confianza.
- Los datos de latencia provienen de una prueba de un solo cliente (y ocho en throughput), no de una evaluacion independiente.
- No se han publicado datos de sesgo, riesgo de alucinacion ni benchmarks academicos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones especificas del modelo base Qwen/Qwen4-35B-A3B deben consultarse en su repositorio.
- Cuantizacion INT4 G32 sobre expertos compartidos, Gated DeltaNet y Sparse Attention puede afectar a la fidelidad numerica frente al modelo base BF16; no hay evaluacion publicada de la degradacion.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Revision MTP-2: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/4c3c224852b2a5636effbf8b11867e94e3460e21
- Rama mtp2-public-4096: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/mtp2-public-4096
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion comparativa palmfuture: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/tree/3da0bf0b92c931c3df4ca48393a4268bf240e9e0
- Cuantizacion comparativa Tech2wild: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE/tree/ee8dacf40c7a45f43a4ede1843499e99cbfb09b1
- Codigo del tokenizer: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/4c3c224852b2a5636effbf8b11867e94e3460e21/tokenization_qwen4.py
- Guia vLLM del checkpoint main: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/199fc3d80034e295a5ea8746db6d7e1e70c42e03/README.md#quick-start
- Wheels de vLLM dev: https://wheels.vllm.ai/628f5ce85be7dcb296b5d41c1b665ebff0ddea93/
