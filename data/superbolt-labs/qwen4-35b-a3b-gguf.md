# superbolt-labs/Qwen4-35B-A3B-GGUF

## Resumen
Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF publicada por superbolt-labs sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo image-text-to-text desarrollado por Qwen. El modelo base emplea una arquitectura MoE híbrida de 35B parámetros totales con 3B parámetros activos por token, 40 capas y una ventana de contexto nativa de 1.000.000 de tokens, lo que lo sitúa en la categoría de modelos de razonamiento y visión de gran contexto con coste de inferencia reducido gracias al enrutamiento disperso.

Esta publicación no es un modelo nuevo, sino una familia de cuantizaciones de precisión mixta (desde Q2_K_XL hasta Q8_0) generadas con matrices de importancia (imatrix) calibradas en GPU sobre 120 fragmentos y verificadas mediante divergencia KL frente al BF16 original. Incluye además el proyector de visión en BF16 (mmproj) para entradas multimodales y la plantilla de chat oficial con soporte de tool calling. Es relevante porque permite ejecutar un modelo de 35B con contexto de un millón de tokens en hardware de consumo (RTX 3090/4090 con la variante de 24 GiB, RTX 5090 con la de 32 GiB) mediante llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 3:1 Gated DeltaNet (atención lineal) + atención dispersa completa; 40 capas; hidden_size 2048; head_dim 256; 256 expertos por capa; incluye tabla de embeddings n-gram PLE de 20B parámetros (10M entradas en la capa 2) y encoder de visión |
| Parametros totales | 35B en el modelo base (56.376.690.560 parámetros según metadatos del Hub para los pesos completos) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantizacion | GGUF: Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL (recomendada), SB-IQ3_S, SB-Q3_K_XL, SB-Q2_K_XL; proyector de visión mmproj en BF16; imatrix de 120 fragmentos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 283,8 GB con todos los tiers |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE híbrido (clase Qwen4MoeForConditionalGeneration) que combina capas de atención lineal Gated DeltaNet con capas de atención dispersa completa en proporción 3:1. Cada capa contiene 256 expertos con 3B parámetros activos por token, y el modelo incorpora una tabla de embeddings n-gram PLE de 20B parámetros (10M entradas en la capa 2) que puede descargarse a RAM de host o SSD sin ocupar VRAM, además de un encoder de visión y cabezas especulativas MTP de 2B parámetros. La ventana de contexto nativa es de 1.000.000 de tokens.

Las cuantizaciones de superbolt-labs se generan con un perfilado denominado Model X-Ray sobre 890 tensores 2D, identificando 64 tensores con alta curtosis/cresta (el mayor es layers.36.mlp.gate.weight con cresta 146,7 y curtosis 2.130,9) y protegiendo en mayor precisión lm_head, proyecciones ba de GDN, indexador de atención dispersa, capas de borde, torre de visión y tablas PLE. La calidad se verifica con divergencia KL de vocabulario completo frente al BF16 nativo, con umbrales PLATINUM (<0,020), GOLD (<0,055) y SILVER (<0,100). No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento multimodal (entrada imagen + texto, pipeline image-text-to-text).
- Comprensión de imágenes mediante el proyector de visión BF16 incluido (mmproj-Qwen4-35B-A3B-BF16.gguf, 855 MiB).
- Contexto extremadamente largo: hasta 1.000.000 de tokens nativos, adecuado para documentos extensos y conversaciones multi-turno largas.
- Soporte de tool calling / function calling mediante la plantilla de chat oficial (chat_template.jinja).
- Razonamiento multi-paso y uso en agentes, con cabezas especulativas MTP de 2B parámetros para decodificación especulativa.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Eficiencia de inferencia: MoE con 3B parámetros activos y arquitectura híbrida con atención lineal Gated DeltaNet.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, manteniendo el historial completo del cliente sin truncado, con la variante SB-Q4_K_XL en una RTX 5090.
- Análisis de documentos extensos: procesamiento de contratos, informes o bases de código completas en una sola pasada gracias a la ventana de 1M tokens, usando la cuantización Q8_0 o SB-Q6_K_XL en hardware de 64-128 GB.
- Asistentes con visión: extracción de información de capturas, diagramas o documentos escaneados combinando el mmproj BF16 con el modelo de texto cuantizado en llama.cpp.
- Generación de código en producción: integración en pipelines de CI/CD mediante tool calling y la plantilla de chat oficial, aprovechando el bajo coste de inferencia de 3B parámetros activos.
- Agentes autónomos con razonamiento multi-paso: las cabezas MTP de 2B parámetros permiten decodificación especulativa para reducir latencia en bucles de agente.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante SB-Q2_K_XL (24,02 GiB) cabe en RTX 3090/4090 de 24 GB para prototipado y uso local con Ollama o LM Studio.
- Procesamiento de historiales largos de chat o logs: la arquitectura híbrida Gated DeltaNet reduce el coste de atención en secuencias muy largas frente a transformers densos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad publicados son las métricas de divergencia KL de cada cuantización frente al BF16 nativo:

| Tier | Tamano | KLD media (nats) | Same Top-p | Gate | Hardware recomendado |
|---|---:|---:|---:|---|---|
| Q8_0 | 55,89 GiB | 0,00873 | 96,52% | PLATINUM | 64-128 GB Unified / Dual 48 GB |
| SB-Q6_K_XL | 50,87 GiB | 0,00962 | 95,98% | PLATINUM | 64-128 GB Unified |
| SB-Q5_K_XL | 45,69 GiB | 0,01142 | 96,18% | PLATINUM | 64 GB Unified / Dual 3090 |
| SB-Q4_K_XL (recomendada) | 31,92 GiB | 0,01846 | no disponible | PLATINUM | RTX 5090 (32 GB) / 48 GB VRAM |
| SB-IQ3_S | 27,15 GiB | 0,04254 | no disponible | GOLD | RTX 5090 (32 GB) + KV amplia / Mac 32 GB |
| SB-Q3_K_XL | 27,54 GiB | 0,04444 | no disponible | GOLD | RTX 5090 (32 GB) / Mac 32 GB |
| SB-Q2_K_XL | 24,02 GiB | 0,09341 | 88,63% | SILVER | RTX 3090 / 4090 (24 GB) |

## Requisitos de hardware
- VRAM estimada para inferencia: entre 24,02 GiB (SB-Q2_K_XL) y 55,89 GiB (Q8_0) solo para pesos; hay que añadir el espacio de la caché KV para el contexto deseado (hasta 1M tokens) y 855 MiB adicionales si se usa el proyector de visión.
- GPU recomendadas por tier: RTX 3090/4090 (24 GB) para SB-Q2_K_XL; RTX 5090 (32 GB) para SB-Q3_K_XL, SB-IQ3_S y SB-Q4_K_XL; dual RTX 3090 o sistemas con 48 GB VRAM para SB-Q4_K_XL y SB-Q5_K_XL; 64-128 GB de memoria unificada (Mac o GPUs de datacenter) para SB-Q6_K_XL y Q8_0.
- Cabe en GPU de consumo: sí, desde 24 GB con la variante SB-Q2_K_XL.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y endpoints compatibles (tag endpoints_compatible); las recetas de lanzamiento están en el repositorio superbolt-labs/recipes con el script llama-cpp-gguf.sh.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota de memoria: la tabla PLE de 20B parámetros puede descargarse a RAM de host o SSD, por lo que no consume VRAM si se configura el offload.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B | 1.000.000 tokens | Apache 2.0 | Pesos originales en Hugging Face |
| superbolt-labs/Qwen4-35B-A3B-GGUF (este) | 35B / 3B | 1.000.000 tokens | Apache 2.0 | GGUF en 7 tiers, 24,02-55,89 GiB |
| superbolt-labs/Qwen4-35B-A3B-NVFP4 | 35B / 3B | 1.000.000 tokens | Apache 2.0 | NVFP4 para TensorRT-LLM/vLLM en Blackwell, 25-28 GiB |
| superbolt-labs/Qwen4-35B-A3B-MXFP8 | 35B / 3B | 1.000.000 tokens | Apache 2.0 | MXFP8-W8A16 para vLLM/SGLang, 76 GiB |
| superbolt-labs/Qwen4-35B-A3B-EXL3 | 35B / 3B | 1.000.000 tokens | Apache 2.0 | EXL3/EXL3-SC para ExLlamaV3/TabbyAPI, 8,6-24,4 GiB de VRAM activa |

No se dispone de información sobre modelos comparables de otros autores (por ejemplo, de otros laboratorios con MoE de tamaño similar); los únicos comparables documentados son las distintas familias de cuantización del mismo modelo base publicadas por superbolt-labs.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo base de Qwen, hereda los sesgos del entrenamiento original, pero no hay datos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; las cuantizaciones de menor precisión (SB-Q2_K_XL con KLD 0,09341 y same top-p 88,63%) degradan la fidelidad respecto al BF16 y pueden aumentar errores.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto nativo es de 1M tokens, pero el uso de contextos muy largos exige gran cantidad de VRAM para la caché KV, no cuantificada en la información.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la model card.
- Caveats para producción: el repositorio pesa 283,8 GB al incluir todos los tiers; es necesario descargar solo el archivo del tier deseado. La cuantización SB-Q4_K_XL no publica el dato de same top-p. La tabla PLE de 20B parámetros requiere configurar correctamente el offload a RAM/SSD para no agotar la VRAM. La calidad de las variantes GOLD y SILVER (KLD 0,042-0,093) es inferior a la de los tiers PLATINUM y debe validarse en la tarea concreta antes de usarse en producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de la familia de formatos: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Recetas de despliegue y benchmarks: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script llama.cpp: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/llama-cpp-gguf.sh
- Variante NVFP4: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Variante MXFP8: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Variante EXL3: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
