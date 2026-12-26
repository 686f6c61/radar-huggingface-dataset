# Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-W4A16-LowLatency es una cuantizacion optimizada para baja latencia del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Twu31 en Hugging Face. El objetivo es servir agentes de voz y chat conversacional en tiempo real sobre una sola GPU, reduciendo el tiempo de respuesta extremo a extremo. Segun la model card, con decodificacion especulativa nativa MTP-2, el 99,26 % de las respuestas cortas en chino se completaron en menos de 100 ms en una prueba con un solo cliente.

El modelo base es un MoE que enruta cada token a ocho expertos por capa. Esta receta cuantiza 220 proyecciones con GPTQ INT4 (grupo 32) y la cabeza de salida de 248.320 tokens en INT8, ahorrando 2,16 GB adicionales respecto a cuantizaciones que solo comprimen los expertos enrutados. Incluye un predictor nativo de dos tokens (MTP-2) que elimina la necesidad de un modelo borrador separado.

Es relevante porque demuestra una receta de cuantizacion especifica para cargas conversacionales de baja latencia, con integracion directa en vLLM stock, checkpoint de 44,72 GB en disco y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con Gated DeltaNet, Qwen Sparse Attention y capa MTP nativa |
| Parametros totales | 35B (segun el nombre del modelo base); desglose exacto no disponible |
| Parametros activos | 3B (segun el nombre del modelo base); desglose exacto no disponible |
| Longitud de contexto | 1.536 tokens en la configuracion de servicio de la model card (max-model-len); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | INT4 G32 (GPTQ) para expertos enrutados, expertos compartidos, proyecciones QKV/Z de Gated DeltaNet y proyecciones Q/K/V/O de Qwen Sparse Attention; INT8 G128 para la cabeza de salida; soporte de W4A16 y W8A16; kernels Marlin; FP8 para la tabla n-gram (PLE) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors); checkpoint de 44,72 GB en disco, repo de 159,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE que enruta cada token a ocho expertos por capa. La model card indica que la arquitectura combina Gated DeltaNet (60 proyecciones QKV y Z cuantizadas en esta receta), Qwen Sparse Attention (40 proyecciones Q/K/V/O cuantizadas) y proyecciones de expertos compartidos (120 proyecciones cuantizadas). El checkpoint incorpora una capa de multi-token prediction (MTP-2) que actua como borrador nativo para decodificacion especulativa de dos tokens.

Esta variante LowLatency aplica GPTQ INT4 con grupo 32 sobre las 220 proyecciones mencionadas y la cabeza de salida, reduciendo el peso de esas proyecciones y de la cabeza de 3,32 GB en BF16 a 1,17 GB incluyendo escalas y metadatos. Emplea los tags qad (quantization-aware distillation), g32, marlin y fp8-ple. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion del modelo base.

## Capacidades

- Generacion de texto y conversacion multiusuario en ingles y chino.
- Decodificacion especulativa nativa con MTP-2, sin modelo borrador independiente.
- Optimizacion para agentes de voz: respuestas cortas con baja latencia (P95 de 83,32-84,44 ms con MTP-2 en un solo cliente segun la model card).
- Modo de pensamiento controlable mediante `enable_thinking` en los argumentos de plantilla de chat (etiquetas think).
- Servido con vLLM mediante `compressed-tensors` y kernels Marlin; el modelo tambien esta etiquetado para SGLang.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision, audio, matemáticas ni codigo.

## Casos de uso

- Agentes de voz en produccion: el modelo puede generar respuestas conversacionales cortas por debajo de 100 ms en P95 en un solo cliente, lo que permite alimentar sintesis de voz con baja latencia percibida.
- Chat conversacional en tiempo real: con 1.536 tokens de contexto configurados, es adecuado para turnos breves en plataformas de mensajeria o asistentes de atencion al cliente.
- Despliegue en una sola GPU de 48 GB: el checkpoint de 44,72 GB con la tabla n-gram FP8 de 20,48 GB descargada a RAM del host encaja en un unico acelerador, reduciendo coste de infraestructura.
- Atencion al cliente automatizada en chino e ingles: el modelo cubre ambos idiomas y prioriza latencia, adecuado para flujos de soporte con respuestas concisas.
- Asistentes interactivos en kioscos o dispositivos edge con GPU dedicada: las metricas de 43 a 52 respuestas por segundo con ocho clientes concurrentes permiten atender sesiones simultaneas.
- Pruebas A/B de latencia en pipelines conversacionales: la receta y las cifras publicadas (6,45 % de respuestas superiores a 100 ms sin especulacion frente a 0,74 % con MTP-2) sirven de linea base reproducible.
- Integracion como backend de chat en vLLM via API OpenAI-compatible, con el script de lanzamiento proporcionado en la model card.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card corresponden a mediciones de latencia, no a benchmarks academicos. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

| Metrica (conversaciones cortas, mismos pesos INT4) | Sin especulacion | Con MTP-2 nativo |
|---|---:|---:|
| P95 de respuesta completa, 1 cliente | 100,52-108,42 ms | 83,32-84,44 ms |
| Respuestas que superan 100 ms, 1 cliente | 6,45 % | 0,74 % |
| Rendimiento con 8 clientes concurrentes | 43,52 respuestas/s | 51,85 respuestas/s |

Mejora reportada: 17-22 % menos latencia P95 con un cliente y 19 % mas de respuestas por segundo con ocho clientes. La prueba uso un GPU de 48 GB, 64 GB de RAM del host, Linux x86-64, Python 3.12 y CUDA 13.2.

## Requisitos de hardware

- Checkpoint de 44,72 GB en disco; el repo completo ocupa 159,7 GB.
- GPU verificada en la model card: una GPU de 48 GB.
- RAM del host: 64 GB, necesarios para alojar la tabla FP8 n-gram de 20,48 GB con `cpu_offload`.
- VRAM estimada para inferencia: no disponible desglosada por cuantizacion; la configuracion probada reserva `--gpu-memory-utilization 0.92` y 8,59 GB de cache KV.
- No se indica compatibilidad con GPU de consumo; 44,72 GB de checkpoint y 20,48 GB de tabla en RAM hacen improbable su ejecucion en tarjetas de 24 GB.
- Opciones de despliegue: vLLM (version especifica 0.36.0rc1.dev521+g628f5ce85, con `--quantization compressed-tensors`, kernels Marlin y `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`); SGLang listado en tags; llama.cpp y Ollama no figuran como soportados.
- Latencia y throughput: P95 de 83,32-84,44 ms (1 cliente) y 51,85 respuestas/s (8 clientes) con MTP-2.

## Comparativa con modelos similares

| Aspecto | palmfuture/Qwen4-35B-A3B-GPTQ-Int4 | Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | LowLatency (este modelo) |
|---|---|---|---|
| Expertos enrutados | INT4 G32 | INT4 G32 | INT4 G32 |
| Expertos compartidos (120 proyecciones) | BF16 | BF16 | INT4 G32 |
| Gated DeltaNet (60 proyecciones QKV y Z) | BF16 | BF16 | INT4 G32 |
| Qwen Sparse Attention (40 proyecciones) | BF16 | BF16 | INT4 G32 |
| Cabeza de salida | BF16 | BF16 | INT8 G128 |
| Capa MTP nativa | No indicada | No indicada | Si (MTP-2) |
| Licencia | No disponible en la informacion | No disponible en la informacion | Apache 2.0 |

La model card afirma un ahorro de 2,16 GB mas alla de los expertos enrutados respecto a las dos alternativas.

## Limitaciones y advertencias

- Ventana de contexto configurada de 1.536 tokens en la receta oficial; puede ser insuficiente para conversaciones largas o documentos extensos.
- Soporte de idiomas limitado a ingles y chino; no se documentan otros idiomas.
- Requiere `--trust-remote-code` y revisar el codigo del tokenizador (`tokenization_qwen4.py`) antes de habilitarlo, segun advierte el autor.
- Version de vLLM especifica (dev521 build) y configuracion de kernels concreta (Marlin, GDN prefill en Triton, offload de engram a CPU); otras versiones o backends pueden no funcionar.
- El checkpoint de 44,72 GB mas la tabla de 20,48 GB en RAM del host impiden despliegue en hardware pequeno.
- Las metricas de latencia provienen de una prueba interna del autor con condiciones especificas; no hay evaluaciones independientes.
- Cuantizacion INT4 e INT8 puede degradar calidad frente al modelo base BF16; no se publican diferencias de calidad.
- No se documentan mitigaciones de sesgos ni tasas de alucinacion.
- No se detalla soporte de tool calling ni capacidad de agentes multi-paso, por lo que su uso en esos flujos requiere validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- Checkpoint INT4 + MTP-2: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/4c3c224852b2a5636effbf8b11867e94e3460e21
- Revision mtp2-public-4096: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/mtp2-public-4096
- Guia estandar de vLLM: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/199fc3d80034e295a5ea8746db6d7e1e70c42e03/README.md#quick-start
- Codigo del tokenizador: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/4c3c224852b2a5636effbf8b11867e94e3460e21/tokenization_qwen4.py
- Alternativa palmfuture: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/tree/3da0bf0b92c931c3df4ca48393a4268bf240e9e0
- Alternativa Tech2wild: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE/tree/ee8dacf40c7a45f43a4ede1843499e99cbfb09b1
- Wheel de vLLM usado: https://wheels.vllm.ai/628f5ce85be7dcb296b5d41c1b665ebff0ddea93/vllm-0.36.0rc1.dev521%2Bg628f5ce85-cp311-abi3-manylinux_2_28_x86_64.whl
