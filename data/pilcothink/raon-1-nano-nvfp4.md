# Pilcothink/Raon-1-nano-NVFP4

## Resumen

Raon-1-nano-NVFP4 es una versión cuantizada del modelo coreano-inglés KRAFTON/Raon-1-nano, publicada por el usuario Pilcothink. Se trata de un checkpoint de 3.629.689.937 parámetros (aproximadamente 3,6 mil millones) convertido a formato NVFP4 mediante cuantización post-entrenamiento (PTQ) con NVIDIA Model Optimizer, sin destilación consciente de cuantización ni ajuste fino adicional. El objetivo es reducir el peso en disco y acelerar la inferencia en GPUs que soportan FP4 nativo, manteniendo la precisión del checkpoint base en las capas críticas.

La relevancia de esta ficha radica en que demuestra un flujo completo de cuantización NVFP4 sobre un modelo bilingüe (coreano e inglés) con soporte de tool calling y razonamiento, servido con vLLM sobre una única RTX 5090. El autor documenta de forma inusualmente detallada la cobertura de cuantización, los datos de calibración y las mediciones de rendimiento, lo que facilita evaluar su viabilidad en producción.

La arquitectura del modelo base combina atención MLA y componentes RDA y mHC, con 24 bloques MLP, y una tabla de embeddings por capa (PLE). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención MLA, componentes RDA y mHC (detalle completo no disponible) |
| Parametros totales | 3.629.689.937 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 65.536 tokens en el servidor vLLM de referencia; calibracion limitada a 4.096 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 en proyecciones MLP; NVFP4 weight-only en tabla PLE; BF16 en embeddings de entrada, lm_head, atención MLA, RDA, mHC y normalizacion |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 archivos, 3,79 GB en total; repositorio de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano emplea una arquitectura transformer con atención MLA (Multi-head Latent Attention) y componentes denominados RDA y mHC, junto con una tabla de embeddings por capa (PLE). Esta version NVFP4 mantiene en BF16 las capas de atención, normalización y los componentes RDA y mHC, mientras que cuantiza a 4 bits las 24 proyecciones MLP (gate_proj, up_proj, down_proj) con esquema W4A4: cada bloque de 16 pesos E2M1 lleva una escala E4M3 y una escala global FP32 adicional. Las proyecciones gate y up comparten escala global para permitir la fusión en vLLM. La tabla PLE usa cuantización weight-only NVFP4 con dequantización a BF16 en tiempo de carga de las filas correspondientes a los token IDs de entrada. Los embeddings de entrada y lm_head comparten pesos en BF16.

El proceso de PTQ se realizó con NVIDIA Model Optimizer (revisión 6c475d7) sin QAD ni ajuste fino posterior. La calibración usó 512 conversaciones muestreadas en proporción 3:2:1 de tres datasets públicos: beomi/KoAlpaca-v1.1a (256 conversaciones, 45.893 tokens), HuggingFaceH4/ultrachat_200k (181 conversaciones, 166.061 tokens) y NousResearch/hermes-function-calling-v1 (75 conversaciones, 61.870 tokens), con 273.824 tokens de entrada en total tras aplicar la plantilla de chat. Se eliminaron prompts duplicados, se barajó con semilla 42 y se dividió en 512 de calibración, 1.024 de entrenamiento y 128 de evaluación, usando solo el split de calibración para este checkpoint. La conversación más larga midió 3.502 tokens, dentro del límite de 4.096 tokens de calibración. No se especifica el número de tokens de entrenamiento del modelo base ni la composición completa de su dataset original.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a preguntas, con soporte de modo de razonamiento (reasoning parser `raon_1` en vLLM).
- Tool calling y function calling, con parser dedicado `raon_1` y auto tool choice habilitado en el servidor de referencia.
- Conversaciones multi-turno con contexto largo, hasta 65.536 tokens en la configuración de servicio documentada.
- Capacidad de agentes y razonamiento multi-paso, habilitada por el soporte de tool calling y el modo de razonamiento.
- Capacidades multilingües limitadas a coreano e inglés; no se documentan otros idiomas.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente bilingüe coreano-inglés: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, adecuado para historiales largos de soporte y consultas en ambos idiomas.
- Asistentes con function calling: gracias al parser `raon_1` y a la calibración con el dataset Hermes, puede invocar herramientas en flujos de reservas, consultas de estado o integración con APIs internas.
- Generación de código asistida en entornos coreanos: el soporte de tool calling permite integrarlo en pipelines de CI/CD para sugerencias y ejecución de comandos, aunque el foco del modelo es conversacional y no se han publicado benchmarks de código.
- Despliegue en una única GPU consumer: al caber en una RTX 5090 con 3,8 GB de pesos, es viable para prototipos y servicios de baja latencia en estaciones de trabajo con GPU Blackwell.
- Chatbot de documentación técnica bilingüe: el contexto de 65.536 tokens permite incluir manuales extensos y responder preguntas en coreano e inglés con razonamiento previo.
- Automatización de agentes multi-paso: combinando modo de razonamiento y tool calling, puede orquestar tareas como consulta de datos, validación y respuesta final en un solo flujo.
- Evaluación de cuantización NVFP4 en investigación: sirve como referencia reproducible para medir el impacto de PTQ W4A4 en modelos bilingües pequeños con atención MLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo documenta mediciones de velocidad de decodificación y throughput en una RTX 5090 con vLLM 0.34.0rc0, comparando BF16 frente a NVFP4.

| Entrada (tokens) | Salida (tokens) | BF16 (tok/s) | NVFP4 (tok/s) |
|---:|---:|---:|---:|
| 2.048 | 128 | 85,12 | 85,63 |
| 2.048 | 1.024 | 83,73 | 84,20 |
| 3.072 | 128 | 81,88 | 82,43 |
| 3.072 | 1.024 | 80,43 | 81,11 |
| 6.144 | 128 | 73,59 | 74,12 |
| 6.144 | 1.024 | 72,42 | 73,02 |

Las cifras son medianas de tres ejecuciones tras calentamiento, con prompts de token IDs fijos, temperatura 0 e `ignore_eos=true`. El throughput del servidor con 250 peticiones concurrentes se documenta de forma incompleta en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 3,79 GB en safetensors; con overhead de activaciones y caché KV para 65.536 tokens, el autor configura `--gpu-memory-utilization 0.75` en una RTX 5090 (32 GB), lo que sugiere un consumo efectivo de alrededor de 24 GB en esa configuración.
- GPU recomendadas: NVIDIA RTX 5090 (probada), así como GPUs Blackwell con soporte FP4 nativo; no se documenta compatibilidad con A100, H100 ni RTX 4090, que carecen de FP4 nativo y requerirían emulación.
- Cabe en GPU consumer: sí, en RTX 5090 según la prueba del autor; en otras consumer con menos VRAM habría que reducir `max-model-len` o `max-num-seqs`.
- Opciones de despliegue: vLLM 0.34.0rc0 con backend CUTLASS para NVFP4 y TRITON_MLA para atención, mediante la imagen `pilcothink/vllm_pc:raon-nano-vllm-0.34.0rc0`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación single-request de 72-86 tok/s según longitud de entrada; el modo `FULL_DECODE_ONLY` con CUDA Graphs está habilitado para decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pilcothink/Raon-1-nano-NVFP4 | 3,63 B | 65.536 tokens (servicio) | Apache 2.0 | Hugging Face, 127 descargas | Cuantizado NVFP4 W4A4, requiere vLLM con soporte FP4 |
| KRAFTON/Raon-1-nano | 3,63 B (estimado) | no disponible | Apache 2.0 | Hugging Face (modelo base) | Checkpoint BF16 original, sin cuantizar |
| Otros modelos coreano-ingleses de ~3-4 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información sobre benchmarks de calidad que permita comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; no se documentan otros idiomas.
- Riesgo de alucinación inherente a modelos de 3,6 B; no se han publicado evaluaciones de fidelidad.
- La cuantización NVFP4 W4A4 puede degradar la precisión frente al checkpoint BF16; el autor no reporta métricas de calidad comparativas, solo velocidad.
- La calibración se hizo con 512 conversaciones y un máximo de 3.502 tokens por muestra; el comportamiento más allá de ese rango no está validado.
- Requiere GPUs con soporte FP4 nativo (Blackwell) y una versión específica de vLLM (0.34.0rc0) con backend CUTLASS; no hay soporte documentado en llama.cpp, Ollama o TGI.
- La tabla PLE se dequantiza a BF16 en tiempo de carga, lo que añade overhead de memoria y latencia en el arranque.
- El modelo base no documenta sesgos conocidos en la información disponible; se recomienda evaluar sesgos culturales y de género en coreano e inglés antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datasets de calibración si redistribuye derivados.
- El throughput con 250 peticiones concurrentes está documentado de forma incompleta; no se puede garantizar el rendimiento en cargas de alta concurrencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Pilcothink/Raon-1-nano-NVFP4
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Perfil del autor: https://huggingface.co/Pilcothink
- NVIDIA Model Optimizer (revisión usada): https://github.com/NVIDIA/Model-Optimizer/tree/6c475d716cff1c9c70b868ae4da86a59ccb1aa99
- Dataset de calibración KoAlpaca: https://huggingface.co/datasets/beomi/KoAlpaca-v1.1a/tree/03d3122c530b1e47195c08a3d851eeadddad9689
- Dataset de calibración UltraChat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k/tree/8049631c405ae6576f93f445c6b8166f76f5505a
- Dataset de calibración Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
