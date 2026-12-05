# Neuro-Cosplay/Qwen3.8-27B-AIZER

## Resumen

Qwen3.8-27B-AIZER es una cuantizacion de alta precision del modelo base Qwen/Qwen3.8-27B, publicada por Neuro-Cosplay (AETHER x AIZER Lab) bajo el identificador Neuro-Cosplay/Qwen3.8-27B-AIZER. No se trata de un modelo entrenado desde cero, sino de una compresion extrema en formato propietario AIZER (trellis + GPTAQ + refinamiento KL) que reduce un modelo de 27.000 millones de parametros a un fichero de 9,020 GiB en disco y 8,088 GiB de huella en VRAM, con una tasa efectiva de 2,757 bits por peso. El objetivo declarado es ejecutar un modelo de esa escala dentro de una GPU de consumo de 12 GB, en concreto una AMD Radeon RX 6700 XT (gfx1031, ROCm 6.2.4).

La relevancia de esta ficha reside en su enfoque de cuantizacion: combina un esquema trellis con GPTAQ por capas, un refinamiento KL supervisado en las capas L40-L63 y un empalme quirurgico de 30 tensores ffn_gate/up en capas intermedias, todo orientado a minimizar la divergencia KL respecto al modelo en FP16. El autor reporta una KL media de 0,06112 nats, con un ratio de perplejidad de 1,0361 y un Top-1 del 89,56% sobre un subconjunto de evaluacion de 50 documentos.

El modelo conserva las capacidades del Qwen3.8-27B original (generacion de texto, contexto largo, multilingue en en/ru/zh) y anade soporte para decodificacion especulativa DFlash-2 y contextos escalonados de hasta 1M tokens mediante tiering de KV en VRAM/DDR4/NVMe. La licencia es Apache 2.0 y el runtime necesario es el motor propio aizer-engine, no compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del Qwen/Qwen3.8-27B base); cuantizacion trellis + GPTAQ + refinamiento KL |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K-1M con tiering escalonado de KV; evaluado a max_ctx=8192 en el benchmark KL y NIAH 1M |
| Tipos de cuantizacion | 2,757 bpw (trellis mixto, GPTAQ 64 capas, LmHeadVW4 Q6/Q4/Q3/Q3, empalme EXL3-200 → EXL3-250) |
| Idiomas soportados | en, ru, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | .aizer (formato propietario AIZER); no safetensors ni GGUF |
| Huella en disco | 9,020 GiB |
| Huella en VRAM | 8,088 GiB |
| SHA-256 | 7c2ddfab6c863d6980550de6541fbe85c998bb23bb9de52b9c58ffe479152d79 |
| Runtime | aizer-engine (github.com/Neuro-Cosplay/aizer-engine) |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de 27.000 millones de parametros; la ficha no detalla su configuracion interna (numero de capas, atencion, etc.) mas alla de que el proceso de cuantizacion opera sobre 64 capas y sobre tensores ffn_gate/up en las capas L12-L26 y L40-L63. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion aizer-v3.2-mixed-trellis, en tres fases: (1) trellis base con GPTAQ en 64 capas y LmHeadVW4 en cuatro bandas (Q6/Q4/Q3/Q3); (2) refinamiento KL Top-512 en las capas L40-L63 con corpus de calibracion disjunto y puertas de rollback OOD estrictas post-FP16, que lleva la KL a 0,06312 nats; (3) empalme quirurgico de 30 tensores ffn_gate/up en L12-L26 (de EXL3-200 a EXL3-250, +159,38 MiB) y LmHead-Cal v2, que reduce la KL a 0,06112 nats. El autor declara que los documentos 0-59 del conjunto de evaluacion quedaron estrictamente excluidos de calibracion y entrenamiento. Ademas, el formato soporta decodificacion especulativa DFlash-2 con B=5, verificada como bit-exacta (paridad KL=0 en 128/128 casos).

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Contexto largo: soporta ventanas escalonadas de 32K a 1M tokens mediante tiering de KV cache en VRAM, DDR4 y NVMe; NIAH 1M con 2/2 PASS segun el autor.
- Multilingue: ingles, ruso, chino y cobertura multilingue general.
- Decodificacion especulativa DFlash-2 (B=5) con paridad bit-exacta respecto a la decodificacion estandar.
- Razonamiento y codigo: capacidades heredadas del Qwen3.8-27B base; no se documentan modos thinking explicitos en la informacion disponible.
- Tool calling / function calling: no documentado en la model card; depende del modelo base y del runtime aizer-engine.
- Capacidades de agente multi-paso: no documentadas explicitamente.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia de un modelo de 27B en GPU de consumo de 12 GB: el caso central de esta publicacion; permite ejecutar Qwen3.8-27B en una RX 6700 XT con 8,088 GiB de VRAM y margen para KV cache de 32K.
- Procesamiento de documentos largos en local: con tiering de KV hasta 1M tokens, se pueden analizar contratos, informes o bases de codigo extensas sin salir del equipo.
- Asistente de codigo en estacion de trabajo: el modelo base hereda capacidades de generacion de codigo; el bajo footprint permite mantenerlo residente junto al IDE.
- Analisis multilingue en/ru/zh: util para traduccion, resumen o extraccion de informacion en esos idiomas en entornos con recursos limitados.
- Prototipado de pipelines de decodificacion especulativa: DFlash-2 con paridad bit-exacta sirve para validar tecnicas de aceleracion sin alterar la salida.
- Investigacion en cuantizacion extrema: el pipeline trellis + GPTAQ + refinamiento KL es reproducible y util como referencia para estudiar el compromiso bits/precision.
- Despliegue en hardware AMD RDNA2 con ROCm: alternativa a stacks CUDA en equipos con GPU AMD de gama media.

## Benchmarks y rendimiento

Evaluado sobre StillDeadcode/qwen3.8-27b-quant-challenge (subconjunto FULL-50, docs 0..49, 48.833 posiciones puntuadas + 7.559 de prefill, max_ctx=8192):

| Metrica | Qwen3.8-27B-AIZER (2,757 bpw) | Unsloth UD-Q2_K_XL (2,816 bpw) | Radiance IQ2R-V4 (2,470 bpw) |
|---|---|---|---|
| KL media (nats) | 0,06112 | 0,07920 (-22,83%) | 0,06113 |
| KL mediana | 0,02512 | no disponible | no disponible |
| KL p99 | 0,5938 (-31,27%) | no disponible | no disponible |
| KL p99.9 | 1,9795 | no disponible | no disponible |
| Ratio de perplejidad | 1,0361 | no disponible | no disponible |
| Top-1 | 89,56% | no disponible | no disponible |

Rendimiento en hardware (RX 6700 XT, ~95 W, ROCm 6.2.4, 32K KV):

| Escenario | Tokens/s | Notas |
|---|---|---|
| Baseline sin decodificacion especulativa | 23,66 | 17,22 ms/tok |
| DFlash-2 B=5 | 58,06 | 2,45x, 0,92 GiB VRAM libre, paridad KL=0 |
| Prefill NIAH 1M | 338,0 | tiering VRAM/DDR4/NVMe, O(1) |

## Requisitos de hardware

- VRAM: 8,088 GiB para los pesos; con KV de 32K y DFlash-2 B=5 quedan 0,92 GiB libres en una GPU de 12 GB.
- GPU verificada: AMD Radeon RX 6700 XT (12 GB, gfx1031, ROCm 6.2.4, HSA_OVERRIDE_GFX_VERSION=10.3.0, Ubuntu 24.04). RDNA3 no probado en la Wave 1.
- GPU recomendadas: cualquier GPU AMD de 12 GB o mas con ROCm; no se documenta soporte CUDA ni NVIDIA.
- Cabe en GPU de consumo: si, en RX 6700 XT de 12 GB; no se garantiza en GPUs de 8 GB.
- Despliegue: exclusivamente mediante aizer-engine; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 58,06 tok/s con DFlash-2 B=5 a 32K KV; 23,66 tok/s sin decodificacion especulativa.
- Contexto 1M: requiere tiering a DDR4/NVMe, con prefill de 338,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL media | bpw | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-AIZER | 27B | 32K-1M (tiering) | 0,06112 | 2,757 | Apache 2.0 | aizer-engine |
| Unsloth UD-Q2_K_XL | 27B | no disponible | 0,07920 | 2,816 | Apache 2.0 (base) | llama.cpp (GGUF) |
| Radiance IQ2R-V4 | 27B | no disponible | 0,06113 | 2,470 | Apache 2.0 (base) | llama.cpp (GGUF) |

La comparativa se limita a las alternativas citadas en la propia model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos .aizer solo se cargan con aizer-engine; no hay conversion a GGUF ni safetensors documentada.
- Soporte de hardware limitado: verificado unicamente en AMD RDNA2 (RX 6700 XT) con ROCm 6.2.4; RDNA3 y NVIDIA no estan probados.
- Cuantizacion a 2,757 bpw: aunque la KL es baja, existe degradacion medible frente a FP16 (KL 0,06112 nats, p99.9 de 1,9795); no es equivalente al modelo original.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en la cuantizacion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para esta version.
- Idiomas: cobertura declarada en en/ru/zh; el rendimiento en otros idiomas no esta verificado.
- Contexto 1M: depende de tiering a DDR4/NVMe, lo que implica latencia adicional y requiere almacenamiento rapido.
- Ecosistema: al no integrarse en vLLM, llama.cpp u Ollama, las herramientas de servido, batching y observabilidad habituales no estan disponibles.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-05, sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Neuro-Cosplay/Qwen3.8-27B-AIZER
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime y pruebas: https://github.com/Neuro-Cosplay/aizer-engine
- Dataset de evaluacion: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
- Perfil del autor: https://huggingface.co/Neuro-Cosplay
