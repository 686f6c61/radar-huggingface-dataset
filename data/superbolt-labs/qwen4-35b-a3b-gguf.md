# superbolt-labs/Qwen4-35B-A3B-GGUF

## Resumen

SuperBolt Labs publica una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un modelo multimodal (texto e imagen) de arquitectura MoE híbrida desarrollado originalmente por Qwen. El modelo base combina 35.000 millones de parámetros totales con solo 3.000 millones activos por token, lo que permite inferencia eficiente en hardware de consumo a pesar del tamaño del modelo.

Esta release destaca por su enfoque en cuantizaciones no uniformes guiadas por perfilado de sensibilidad ("Model X-Ray") y una matriz de importancia GPU de 120 fragmentos, con siete niveles de cuantización verificados mediante divergencia KL frente al BF16 nativo. El modelo base soporta un contexto nativo de 1.000.000 de tokens, visión mediante proyector multimodal, y tool calling con plantilla de chat oficial.

La relevancia actual reside en que ofrece alternativas ejecutables en GPUs de 24-32 GB (RTX 3090, 4090, 5090) para un modelo de 35B con contexto de un millón de tokens, algo impracticable con cuantizaciones uniformes estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDN (Gated DeltaNet) + atención dispersa (3:1), 40 capas |
| Parámetros totales | 35B (56.376.690.560 según metadatos del Hub, incluyendo tabla PLE y cabezas MTP) |
| Parámetros activos | 3B (256 expertos por capa) |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantización | Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ3_S, SB-Q3_K_XL, SB-Q2_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más mmproj BF16 e imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una topología MoE con 256 expertos por capa y 40 capas organizadas en proporción 3:1 entre capas de atención lineal Gated DeltaNet y capas de atención dispersa completa. Con `hidden_size = 2048` y `head_dim = 256`, activa solo 3B de sus 35B parámetros por token. Incluye además una tabla de embeddings PLE de n-gramas de 20B (10M entradas en la capa 2, que puede descargarse a RAM/SSD ocupando 0 GiB de VRAM), un codificador de visión y cabezas especulativas MTP de 2B.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. SuperBolt Labs no entrena el modelo, sino que produce cuantizaciones no uniformes basadas en un perfilado de sensibilidad por capas ("Model X-Ray") sobre 890 tensores 2D, identificando 64 tensores con alta curtosis/crest como valores atípicos a proteger, junto con capas de borde, GDN/indexer y `lm_head` mantenidos en BF16 en algunas variantes. Cada tier se valida con divergencia KL de vocabulario completo frente al BF16 nativo.

## Capacidades

- Generación de texto y razonamiento multirramo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector BF16 incluido.
- Tool calling y function calling con plantilla Jinja oficial.
- Contexto extremadamente largo (1M tokens) para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa mediante cabezas MTP de 2B.
- Modo conversacional con plantilla de chat oficial.

## Casos de uso

- Análisis de documentos de gran extensión: con 1M tokens de contexto nativo, el modelo puede ingerir contratos, expedientes o libros completos sin troceado, manteniendo coherencia entre referencias lejanas.
- Atención al cliente multi-turno: las conversaciones largas con historial prolongado caben íntegras en la ventana, evitando pérdida de información por truncado.
- Asistentes con acceso a herramientas: el soporte de tool calling y la plantilla Jinja oficial permiten integrarse en agentes que consultan APIs, bases de datos o sistemas internos.
- Procesamiento multimodal de documentos: combinando imagen y texto, el modelo puede extraer información de capturas, gráficos o formularios escaneados dentro de un flujo conversacional.
- Despliegue local en estación de trabajo: el tier SB-Q4_K_XL (31,92 GiB) cabe en una RTX 5090 (32 GB), habilitando inferencia privada de un modelo de 35B sin salida a red.
- Generación de código asistida en IDE o pipeline: mediante llama.cpp u Ollama, los tiers de 24-27 GiB pueden correr en GPUs de consumo para autocompletado y refactor de código.
- Investigación sobre cuantización: la matriz de importancia GPU de 120 fragmentos y los manifiestos de perfilado sirven como referencia reproducible para estudiar sensibilidad por capa.
- Inferencia especulativa: las cabezas MTP de 2B pueden acelerar la decodificación en despliegues con presupuesto de latencia ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí ofrece métricas de calidad de cuantización frente al BF16 nativo:

| Tier | Tamaño | KLD medio (nats) | Same Top-p | Gate |
|---|---:|---:|---:|---|
| Q8_0 | 55,89 GiB | 0,00873 | 96,52 % | PLATINUM |
| SB-Q6_K_XL | 50,87 GiB | 0,00962 | 95,98 % | PLATINUM |
| SB-Q5_K_XL | 45,69 GiB | 0,01142 | 96,18 % | PLATINUM |
| SB-Q4_K_XL | 31,92 GiB | 0,01846 | no disponible | PLATINUM |
| SB-IQ3_S | 27,15 GiB | 0,04254 | no disponible | GOLD |
| SB-Q3_K_XL | 27,54 GiB | 0,04444 | no disponible | GOLD |
| SB-Q2_K_XL | 24,02 GiB | 0,09341 | 88,63 % | SILVER |

## Requisitos de hardware

- VRAM estimada: entre 24,02 GiB (SB-Q2_K_XL) y 55,89 GiB (Q8_0) según tier, más espacio para KV cache proporcional al contexto activo y 855 MiB adicionales para el proyector de visión BF16.
- GPUs recomendadas por tier: RTX 3090/4090 (24 GB) para SB-Q2_K_XL; RTX 5090 (32 GB) para SB-Q3_K_XL, SB-IQ3_S y SB-Q4_K_XL; dual RTX 3090 o 48 GB VRAM para SB-Q5_K_XL; sistemas unificados de 64-128 GB (Mac o similares) para SB-Q6_K_XL y Q8_0.
- Cabe en GPU de consumo: sí, en las siete variantes con el tier adecuado; incluso el SB-Q2_K_XL de 24,02 GiB es ejecutable en una RTX 3090 o 4090 de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; scripts de lanzamiento disponibles en el repositorio `superbolt-labs/recipes` del autor.
- La tabla PLE de 20B (10M entradas) puede residir en RAM/SSD con 0 GiB de VRAM, lo que reduce los requisitos en GPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B total / 3B activos | 1M | referencia nativa | Apache 2.0 | Hugging Face (Qwen) |
| SuperBolt Qwen4-35B-A3B GGUF (esta ficha) | 35B total / 3B activos | 1M | KLD 0,00873-0,09341 vs BF16 | Apache 2.0 | Hugging Face (superbolt-labs) |
| SuperBolt Qwen4-35B-A3B NVFP4 | 35B total / 3B activos | 1M | perfiles 25-28 GiB (no disponible KLD) | Apache 2.0 | Hugging Face (superbolt-labs) |
| SuperBolt Qwen4-35B-A3B MXFP8 | 35B total / 3B activos | 1M | 76 GiB W8A16, no disponible KLD | Apache 2.0 | Hugging Face (superbolt-labs) |
| SuperBolt Qwen4-35B-A3B EXL3 | 35B total / 3B activos | 1M | 2,00-6,00 bpw, no disponible KLD | Apache 2.0 | Hugging Face (superbolt-labs) |

No se dispone de datos sobre modelos comparables de otros proveedores en la información proporcionada; las alternativas listadas corresponden a las otras variantes de cuantización del mismo autor.

## Limitaciones y advertencias

- La cuantización degrada calidad: el KLD crece de 0,00873 nats (Q8_0) a 0,09341 nats (SB-Q2_K_XL), con caída notable en Same Top-p en los tiers bajos (88,63 % en SB-Q2_K_XL).
- No se ha validado el comportamiento del modelo en benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación adicional.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan mitigaciones específicas en la información disponible.
- La detección de tensores atípicos (64 de 890) y capas protegidas en BF16 depende del perfilado de SuperBolt, cuyas metodologías exactas no se detallan en el texto disponible.
- El tamaño total del repositorio (283,8 GB) obliga a descargar solo el tier deseado, no el conjunto completo.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas, pero sujeta a las condiciones del modelo base Qwen4-35B-A3B.
- Sesgos conocidos: no disponible.

## Enlaces

- [Hugging Face superbolt-labs/Qwen4-35B-A3B-GGUF](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Colección completa SuperBolt Labs Qwen4-35B-A3B](https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd)
- [Repositorio de recetas superbolt-labs/recipes](https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b)
- [Script llama-cpp-gguf.sh](https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/llama-cpp-gguf.sh)
- [NVFP4](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4)
- [MXFP8](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8)
- [EXL3](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3)
