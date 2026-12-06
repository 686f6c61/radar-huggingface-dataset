# tuolaku/qwen4_35b_a3b_uncensored_allowA4.ninfer

## Resumen

Qwen4-35B-A3B-Uncensored-A4 es un artefacto de inferencia de un solo fichero (31,86 GiB) empaquetado en formato NInfer v3. Deriva del modelo Qwen4-35B-A3B de Alibaba (35B parametros totales, 3B activos, arquitectura MoE, contexto de 1M de tokens y capacidad de vision), al que se le han eliminado los rechazos mediante ablacion direccional (version OpenUncensored) y que ha sido cuantizado en W4A4 NVFP4 para ejecutarse en una unica GPU Blackwell de 32 GiB, concretamente una RTX 5090.

El artefacto integra ademas un cabezal de decodificacion especulativa DFlash2 de 5 capas (ventana deslizante de 2048) y una tabla PLE de n-gramas de 10M filas en NF4 residente en RAM del host. La calibracion de activaciones A4 se ha portado del artefacto oficial neroued/Qwen4-35B-A3B-NInfer, calibrado sobre Qwen4 original con 272 muestras mixtas de texto, chat y vision.

Su relevancia es doble: por un lado demuestra que un modelo MoE de 35B con vision y contexto de 1M puede caber en una GPU de consumo de gama alta con cuantizacion de 4 bits en pesos y activaciones; por otro, ofrece una variante sin censura del modelo base, orientada a investigacion sobre alineamiento, seguridad y comportamiento de modelos. La licencia es Apache-2.0, heredada de todas las fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (hereda la de Qwen4-35B-A3B); decodificacion especulativa DFlash2 de 5 capas con ventana deslizante 2048 |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (max_context configurable; el TOML de ejemplo usa 524288) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados con AllowA4), FP8 con escalado por fila (proyecciones y expertos compartidos), Q4/Q5/Q6 (vision), NF4 (tabla PLE en RAM), BF16/FP32 (normas y routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 (fichero unico .ninfer, 34.205.650.948 bytes / 31,86 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidad multimodal de imagen-texto y ventana de contexto de 1M tokens. Sobre esa base, OpenUncensored aplica ablacion direccional para eliminar los rechazos: segun la model card, solo 78 tensores difieren del Qwen4 original (los escritores residuales de las capas 8 a 33); el resto es byte-identico al release de Qwen. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO).

La innovacion tecnica de este artefacto esta en la cadena de cuantizacion y despliegue. Los expertos enrutados usan NVFP4 con la variante AllowA4 (divisores de activacion FP32 portados de la calibracion oficial sobre Qwen4 stock, remapeados a 41 filas x [gate_up, down] y empaquetados en un tensor auxiliar (41,2)); las proyecciones y expertos compartidos usan FP8 con escalado por fila; la vision usa Q4/Q5/Q6; las normas y routers se mantienen en BF16/FP32. Se incluye un cabezal de propuesta Q4 de vocabulario completo y decodificacion especulativa DFlash2 con 7 tokens de borrador. La tabla PLE de n-gramas (10M filas) se pagina en NF4 en RAM del host (~10,7 GiB) sin offload de CPU para el MoE.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1M tokens teoricos).
- Comprension de imagenes (pipeline image-text-to-text): descripcion, VQA y tareas multimodal texto-imagen.
- Generacion de codigo y matematicas (heredadas del modelo base Qwen4; sin benchmarks publicados en esta ficha).
- Decodificacion especulativa integrada (DFlash2) para acelerar la generacion.
- Modo sin censura: respuestas sin los rechazos del modelo original, orientado a investigacion.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar el comportamiento del modelo con y sin ablacion direccional sobre los mismos prompts para estudiar como se distribuyen los rechazos en las capas 8-33.
- Despliegue local en una RTX 5090: servir el modelo con NInfer en una unica GPU de 32 GiB, con pesos en dispositivo de ~20,2 GiB y el resto como pool compartido de KV FP8 y estado GDN.
- Analisis de documentos largos con vision: procesar PDFs escaneados o capturas junto a texto extenso aprovechando el contexto de hasta 524288 tokens configurado en el TOML de ejemplo.
- Generacion de codigo en pipelines locales: usar el endpoint compatible con OpenAI/Anthropic que expone ninfer-serve para integrarlo en herramientas de desarrollo sin depender de la nube.
- Evaluacion de cuantizacion W4A4: medir el impacto de AllowA4 frente a A16Only en calidad y throughput (la model card reporta +25-30% en prefill).
- Prototipado de asistentes conversacionales sin restricciones de contenido para entornos de investigacion controlados.
- Experimentacion con decodificacion especulativa: comparar DFlash2 con 7 tokens de borrador frente a decodificacion autoregresiva estandar en la misma GPU.

## Benchmarks y rendimiento

Rendimiento de prefill medido en RTX 5090, C=1, max-tokens 1, el 2026-12-06:

| Prompt | A16Only hermano | A4 (este) | Qwen4 oficial (ref) |
|---|---:|---:|---:|
| ~8K (prompt de 15.600 caracteres) | 33,1k tok/s | 41,4k tok/s (+25%) | 45,2k tok/s |
| 25.312 tokens | 32,7k tok/s | 42,5k tok/s (+30%) | 44,1k tok/s |

La decodificacion a batch 1 esta limitada por memoria y apenas difiere entre variantes. La brecha del ~8% frente al oficial a 8K se atribuye a que los divisores estan calibrados sobre Qwen4 stock y no sobre los pesos sin censura. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: pesos en dispositivo ~20,2 GiB; el resto de los 32 GiB forma el pool compartido de KV FP8 y estado GDN. El fichero completo ocupa 31,86 GiB en disco.
- GPU objetivo: NVIDIA RTX 5090 (Blackwell, 32 GiB), unica configuracion soportada por el preset rtx5090-release de NInfer.
- RAM del host: ~10,7 GiB adicionales para la tabla PLE en NF4 (ple_placement = "host").
- No cabe en GPUs de consumo con menos de 32 GiB (RTX 4090 de 24 GiB, etc.) segun los requisitos descritos.
- Despliegue: exclusivamente mediante NInfer (compilado con el preset rtx5090-release); expone CLI y servidor compatible con OpenAI/Anthropic en el puerto 9999.
- Parametros de rendimiento: max_concurrency 4, prefill_chunk 4096, cuda_graph activado, kv_dtype fp8, memory_headroom 512 MiB.
- Latencia y throughput de decodificacion: no disponibles cifras concretas; la model card solo indica que esta limitada por memoria a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-A4 (este) | 35B (3B activos) | 1M | NVFP4 W4A4 + FP8 + NF4 | Apache-2.0 | NInfer, RTX 5090 |
| neroued/Qwen4-35B-A3B-NInfer | 35B (3B activos) | 1M | W4A4 (calibracion oficial sobre stock) | Apache-2.0 | NInfer |
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) | 1M | BF16 | Apache-2.0 | Transformers y ecosistema estandar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | BF16 | Apache-2.0 | Transformers |

## Limitaciones y advertencias

- Los divisores de activacion A4 estan calibrados sobre Qwen4 stock, no sobre los pesos sin censura; no hay CLI publica para recalibrarlos, lo que explica la brecha de ~8% en prefill frente al oficial.
- El modelo ha sido modificado para eliminar rechazos: puede generar contenido danino, ofensivo o inexacto sin filtros. No es apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion W4A4 puede degradar ligeramente la calidad frente a BF16.
- Dependencia exclusiva del motor NInfer y del preset rtx5090-release: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Requiere hardware Blackwell de 32 GiB; no desplegable en GPUs consumer de generacion anterior.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin censura conlleva responsabilidad legal y etica por parte del desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tuolaku/qwen4_35b_a3b_uncensored_allowA4.ninfer
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Borrador especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Artefacto oficial NInfer con divisores A4: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Motor NInfer: https://github.com/Neroued/ninfer
