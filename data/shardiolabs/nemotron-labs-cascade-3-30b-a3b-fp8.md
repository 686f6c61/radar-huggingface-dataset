# shardiolabs/Nemotron-Labs-Cascade-3-30B-A3B-FP8

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-FP8 es una versión cuantizada en FP8 del modelo híbrido MoE nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario shardiolabs. El modelo original combina 23 capas MoE (128 expertos enrutados más un experto compartido por capa) con 23 mezcladores Mamba-2 y 6 capas de atención, lo que da una arquitectura híbrida Mamba-Transformer-MoE orientada a generación de texto y conversación.

La cuantización se realizó con NVIDIA ModelOpt 0.49.0 usando la receta MAMBA_MOE_FP8_CONSERVATIVE_CFG con exclusión explícita de los gates de mezclador, calibrada sobre 256 muestras de HuggingFaceH4/ultrachat_200k con longitud máxima de 1024. El paquete elimina la necesidad de trust_remote_code (sin auto_map ni ficheros Python) y está preparado para funcionar en vLLM 0.35.0 y SGLang 1.0.1 sin modificaciones.

El interés práctico de esta versión es que reduce el checkpoint a unos 32 GiB manteniendo los componentes críticos en BF16 (mezcladores Mamba-2, capas de atención, routers, embeddings y lm_head), con una puerta de calidad que en GSM8K-250 alcanza 236/250 (94,4 %) frente a 230/250 (92,0 %) del BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer (atención) + MoE; tag nemotron_h |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (ModelOpt 0.49.0, MAMBA_MOE_FP8_CONSERVATIVE_CFG); componentes preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (tag license: other, license_name: openmdw-1.1) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina 23 capas MoE con 23 mezcladores Mamba-2 y 6 capas de atención. Cada capa MoE contiene 128 expertos enrutados más un experto compartido, con un router gate por capa. Esta combinación de state space models (Mamba-2) con atención clásica busca reducir el coste de atención en contextos largos manteniendo la capacidad de modelado de un transformer.

La cuantización FP8 se aplicó únicamente a las 23 capas MoE. Se mantuvieron en BF16 los 23 mezcladores Mamba-2 (in_proj, out_proj, conv1d), las 6 capas de atención (q/k/v/o_proj), los 23 router gates, los embeddings y el lm_head. La calibración usó 256 muestras de HuggingFaceH4/ultrachat_200k con max_len=1024. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento matemático: la puerta de calidad reporta 236/250 en GSM8K-250 en esta versión FP8.
- Uso de herramientas: la evaluación Tools-30 reporta 25/30 (83,3 %) con 0 fugas.
- Soporte de function calling / tool calling implícito en la evaluación Tools-30.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con etiquetas conversacionales y puede desplegarse en vLLM 0.35.0 o SGLang 1.0.1 sin trust_remote_code, lo que simplifica el pipeline de servicio.
- Asistentes con uso de herramientas: la evaluación Tools-30 (25/30, 0 fugas) indica que el modelo puede invocar funciones externas en flujos de agente; es adecuado para integrar APIs y consultas estructuradas.
- Razonamiento matemático en producción: el 94,4 % en GSM8K-250 lo hace apto para tareas de cálculo y resolución de problemas numéricos donde se requiere precisión.
- Despliegue en infraestructura con memoria limitada: el checkpoint FP8 de ~32 GiB reduce el requisito de VRAM frente al BF16, permitiendo servir el modelo en GPUs de 40-48 GB con cuantización activa.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de FP8 frente al BF16 original en tareas de matemáticas y tool calling.
- Generación de texto conversacional en aplicaciones de chat: el pipeline text-generation y la etiqueta conversational permiten integrarlo en backends de chat con vLLM o SGLang.

## Benchmarks y rendimiento

| Checkpoint | GSM8K-250 | Tools-30 | Serving Contract |
|---|---:|---:|---:|
| Upstream BF16 baseline | 230/250 (92,0 %, 7 trunc) | 25/30 (83,3 %, 0 leaks) | 6/6 PASS |
| Este checkpoint FP8 | 236/250 (94,4 %, 3 trunc) | 25/30 (83,3 %, 0 leaks) | 6/6 PASS |

Los datos corresponden a stock vLLM 0.35.0 con temperature 0 y max_tokens 8192. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~32 GiB; con overhead de activaciones y KV cache se recomienda al menos 40-48 GB para servir con comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S; el modelo está pensado para vLLM 0.35.0 y SGLang 1.0.1, ambos orientados a GPUs NVIDIA.
- GPU de consumo: no disponible información sobre compatibilidad con RTX 4090 u otras consumer; el tamaño de ~32 GiB impide cargarlo en GPUs de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.1 (soportados oficialmente); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-FP8 (este) | 30B totales / 3B activos (no verificado) | no disponible | OpenMDW 1.1 | Hugging Face (shardiolabs) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B totales / 3B activos (no verificado) | no disponible | OpenMDW 1.1 | Hugging Face (nvidia) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es frente al modelo BF16 original, con los resultados de GSM8K-250 y Tools-30 mostrados en la sección de benchmarks.

## Limitaciones y advertencias

- La cuantización FP8 se aplicó solo a las capas MoE; el resto permanece en BF16, por lo que el ahorro de memoria es parcial respecto a una cuantización completa.
- El recuento de parámetros (30B totales, 3B activos) proviene del nombre del modelo y no está verificado.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de este checkpoint.
- La licencia OpenMDW 1.1 es una licencia "other" con términos propios; es necesario revisar el acuerdo antes de uso comercial.
- El checkpoint está pensado para vLLM 0.35.0 y SGLang 1.0.1; otras versiones o frameworks pueden no funcionar sin ajustes.
- La evaluación de calidad se limita a GSM8K-250 y Tools-30 con temperature 0; no cubre otros dominios ni temperaturas de muestreo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint recién publicado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/Nemotron-Labs-Cascade-3-30B-A3B-FP8
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
