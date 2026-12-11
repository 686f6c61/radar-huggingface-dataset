# twanmw/OpenThai2.2-Qwen4-35b-a3b-ple-nvfp4

## Resumen

OpenThai2.2-Qwen4-35b-a3b-ple-nvfp4 es una cuantizacion NVFP4A16 (W4A16) del modelo iapp/OpenThai2.2-Qwen4-35b-a3b, un ajuste fino en tailandes e ingles desarrollado por el equipo OpenThai (iApp Technology y AIEAT) sobre la base Qwen/Qwen4-35B-A3B. El autor de esta build es el usuario twanmw, que aplica cuantizacion de post-entrenamiento sin datos (data-free PTQ) mediante llm-compressor para reducir el peso en disco de 113,6 GB (BF16) a aproximadamente 37,9 GB, manteniendo las activaciones en BF16 para preservar la precision.

El modelo combina una arquitectura Mixture-of-Experts (MoE) de 35B parametros con una tabla de embeddings N-gram/PLE de 20,5B parametros y una cabeza MTP de 2B, lo que eleva el computo efectivo a unos 57B parametros. Esta build cuantiza unicamente las capas lineales de los expertos enrutados (gate_proj, up_proj, down_proj) a NVFP4, mientras que atencion, expertos compartidos, routers, hiper-conexiones, lm_head, codificador de vision y cabeza MTP permanecen en BF16 byte a byte.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE multimodal con capacidades de razonamiento, tool calling y vision en GPUs de 40 GB o en estaciones con 32 GB de RAM, algo inviable con la version BF16. La tabla PLE se descarga a RAM de host (unos 11,5 GB), lo que reduce a la mitad el requisito de memoria de sistema respecto a las builds FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA), hiper-conexiones, tabla N-gram/PLE y cabeza MTP |
| Parametros totales | 46.583.032.467 segun contador de safetensors; ~57B efectivos (35B MoE + 20,5B PLE + 2B MTP) |
| Parametros activos | no disponible (el modelo base es 35B-A3B, pero la model card no detalla el numero exacto de expertos activos por token) |
| Longitud de contexto | hasta 32.768 tokens segun el ejemplo de despliegue en vLLM; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4A16 (W4A16) en expertos enrutados; NVFP4 en tabla PLE; BF16 en atencion, expertos compartidos, routers, lm_head, vision encoder y MTP |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; disenado para vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos por capa, lo que suma 30.720 matrices en las capas lineales de los expertos enrutados. Incorpora un mecanismo de atencion hibrido que combina Gated DeltaNet con QSA, ademas de hiper-conexiones y una cabeza MTP (multi-token prediction) empleada para decodificacion especulativa. La tabla N-gram/PLE (probabilistic lookup embedding) de 20,5B parametros reside en la capa 1 y actua como memoria de n-gramas, con un total de 128 shards.

El ajuste fino en tailandes e ingles lo realizo el equipo OpenThai sobre la base Qwen4-35B-A3B, e incluye una compuerta de idioma en el lm_head. Esta build concreta no reentrena el modelo: aplica PTQ sin datos con el esquema NVFP4A16 de llm-compressor sobre las capas de expertos enrutados, con una lista explicita de capas ignoradas que conserva en BF16 lm_head, mtp, visual/vision, self_attn, linear_attn, shared_expert, router, hyper_connection, embed_tokens y norm. La tabla PLE se sustituye por la version NVFP4 del repositorio primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4 y se ajusta text_config.ple_embedding_dtype a "nvfp4". No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con parser de razonamiento qwen4 en vLLM.
- Tool calling y function calling nativo, con parser qwen4 y auto-tool-choice.
- Capacidades de vision y lenguaje (pipeline image-text-to-text), con codificador visual en BF16.
- Decodificacion especulativa mediante cabeza MTP con 3 tokens draft.
- Soporte bilingue tailandes e ingles, con compuerta de idioma en el lm_head.
- Modo thinking/reasoning integrado.
- Compatible con KV-cache nativo NVFP4 en GPUs Blackwell, H100 y H200.

## Casos de uso

- Atencion al cliente en tailandes e ingles: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y tool calling para consultar sistemas internos, gracias a su soporte bilingue y a la estabilidad de JSON que proporciona mantener las activaciones en BF16.
- Generacion de codigo y automatizacion de pipelines: el soporte de tool calling y el parser qwen4 permiten integrarlo en flujos de CI/CD o asistentes de IDE que necesiten invocar funciones externas con salidas estructuradas.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de facturas, formularios o capturas y responder preguntas sobre ellas, con el codificador visual intacto en BF16.
- Razonamiento sobre normativa tailandesa: la ventana de contexto larga y el modo thinking permiten analizar contratos o textos legales extensos en tailandes con trazas de razonamiento auditables.
- Despliegue en estaciones de trabajo con 32 GB de RAM: la tabla PLE en NVFP4 ocupa unos 11,5 GB de RAM de host, lo que permite servir el modelo en hardware modesto con una GPU de 40 GB o superior.
- Asistentes de investigacion multilingue: combinacion de vision y contexto largo para resumir articulos, figuras y tablas en ingles y tailandes en un mismo flujo.
- Servicio de inferencia de alto rendimiento: con KV-cache NVFP4, decodificacion especulativa MTP y vLLM, adecuado para entornos de produccion con GPUs Blackwell u Hopper que requieran baja latencia en flujos de un solo usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos en GPU: aproximadamente 22-24 GiB con NVFP4A16.
- RAM de host para la tabla PLE descargada: aproximadamente 11,5 GB (frente a 20,5 GB en builds FP8 y 41 GB en BF16).
- Tamano en disco del repositorio: 37,9 GB (35,3 GiB).
- GPU recomendadas: Blackwell (para KV-cache NVFP4 nativo), H100, H200 y GPUs de 80 GB o mas para el despliegue completo con vision.
- GPUs de 40 GB como A100 40GB (Ampere SM80): requieren --language-model-only para omitir el codificador visual y --kv-cache-dtype auto, ya que Ampere no soporta KV-cache NVFP4 nativo.
- No cabe en GPUs de consumo de 24 GB sin tecnicas adicionales de offload no documentadas en la model card.
- Opciones de despliegue: vLLM con la imagen oficial vllm/vllm-openai:qwen4 o nightly v0.35.0rc1+/v0.36+, con --trust-remote-code.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Build | Formato | Precision de expertos | Tabla N-gram/PLE | Tamano en disco | RAM de host | VRAM de pesos |
|---|---|---|---|---|---|---|
| iapp/OpenThai2.2-Qwen4-35b-a3b | BF16 | BF16 | BF16 | ~113,6 GB | ~41,0 GB | ~65-72 GiB |
| iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4 | ModelOpt | NVFP4 (W4A4) | FP8 | ~46,9 GB | ~20,5 GB | ~22,3 GiB |
| twanmw/OpenThai2.2-Qwen4-35b-a3b-ple-nvfp4 | compressed-tensors | NVFP4 (W4A16) | NVFP4 | ~37,9 GB | ~11,5 GB | ~22-24 GiB |

## Limitaciones y advertencias

- Solo soporta tailandes e ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- El contador de parametros de Hugging Face (47B) no refleja el total efectivo (~57B) por el empaquetado de la tabla PLE en NVFP4; conviene tenerlo en cuenta al planificar memoria.
- La cuantizacion W4A16 en expertos puede introducir degradacion en tareas de razonamiento muy sensible, aunque la model card afirma preservar precision cercana a BF16; no se aportan benchmarks que lo verifiquen.
- Requiere vLLM nightly o la imagen oficial qwen4, lo que limita la compatibilidad con versiones estables y otros motores de inferencia.
- En GPUs Ampere es necesario desactivar la vision y el KV-cache NVFP4, lo que reduce capacidades y rendimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo ni de robustez.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- La tabla PLE requiere offload a RAM de host, lo que anade dependencia de la memoria de sistema y puede afectar la latencia en flujos concurrentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/twanmw/OpenThai2.2-Qwen4-35b-a3b-ple-nvfp4
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Build NVFP4 del modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4
- Tabla PLE NVFP4 de referencia: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
