# superjacques/Qwen4-35B-A3B-Unsloth-MTP-Basalt

## Resumen

Qwen4-35B-A3B-Unsloth-MTP-Basalt es una distribución cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada en formato Basalt por el desarrollador superjacques (jacquesbezuidenhout). Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B del nombre. El paquete incluye dos cuantizaciones de baja precisión (IQ2_XXS e IQ3_XXS) derivadas de los GGUF UD de Unsloth, con el drafter MTP nativo injertado desde el paquete oficial NVFP4 de Basalt.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo con VRAM limitada: el pack IQ2_XXS ocupa 25,4 GB y el IQ3_XXS 30,7 GB, ambos con contexto verificado de hasta 256.000 tokens (int8 KV) y decodificación especulativa MTP. El modelo base Qwen4-35B-A3B está publicado bajo licencia Apache-2.0, lo que facilita su uso comercial.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026. Es un artefacto técnico muy específico, orientado a usuarios del motor Basalt en su rama `qwen4-35b`, no a un público general de llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP (multi-token prediction) y hyper-connections |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | ~3.000 millones (3B), según nomenclatura A3B |
| Longitud de contexto | 65.536 tokens verificados en IQ2; hasta 256.000 tokens verificados en IQ3 (int8 KV) |
| Tipos de cuantización | IQ2_XXS (25,4 GB) e IQ3_XXS (30,7 GB); expert down en Q2_0; tabla Engram/PLE en IQ4_NL; hyper-connections en FP8/BF16; proyector visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (formato v2), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parámetros totales y ~3B activos, lo que reduce el coste computacional por token manteniendo una capacidad de representación propia de un modelo grande. Esta distribución añade el drafter MTP (multi-token prediction) nativo, injertado desde el paquete oficial NVFP4 de Basalt, que permite decodificación especulativa con aceptación de borradores (2/2 drafts aceptados en las pruebas del autor). También incorpora hyper-connections (matrices HC8) en FP8/BF16 y una tabla Engram/PLE en IQ4_NL de 11,5 GB compartida entre ambos packs.

El proceso de cuantización parte de los GGUF UD de Unsloth (revisión `93903a4`): los expertos gate/up se mantienen en IQ2_XXS o IQ3_XXS, mientras que los expertos down se reconvierten a Q2_0. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la información proporcionada. El paquete no incluye sección DFlash2.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código: verificado con HumanEval y HumanEval+ (hasta 93,3% y 89,6% respectivamente en IQ3_XXS).
- Aritmética básica: smoke test verificado (19 × 23 = 437).
- Decodificación especulativa mediante drafter MTP, con aceptación de borradores en modo two-worker.
- Contexto largo: verificado a 65.536 tokens en IQ2 y hasta 256.000 tokens en IQ3 con KV int8.
- Capacidad de visión: el pack incluye proyector F16, pero está deshabilitado y no funcional (ver limitaciones).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de código en local con VRAM limitada: el pack IQ2_XXS (25,4 GB) permite ejecutar un MoE de 35B en una GPU de 24 GB con offload parcial o en dos GPU de consumo, manteniendo un 90,9% en HumanEval base, adecuado para autocompletado y generación de funciones en entornos sin acceso a la nube.
- Asistentes de programación con contexto largo: el contexto verificado de 65K–256K tokens permite cargar repositorios completos o documentación extensa en una sola ventana, útil para tareas de refactorización y revisión de código multi-archivo.
- Procesamiento de documentos largos: con 256K tokens en IQ3_XXS se pueden analizar contratos, informes o bases de código extensas sin fragmentación, manteniendo coherencia entre secciones.
- Despliegue en estaciones de trabajo con dos GPU: el perfil split-GPU 0/1 con KV int8 está verificado, lo que permite repartir el modelo entre dos tarjetas de 16–24 GB para servir un asistente interno.
- Experimentación con decodificación especulativa: el drafter MTP injertado permite medir el impacto del speculative decoding en throughput (124,5 tok/s a 2K en IQ2, un solo worker) para investigación sobre optimización de inferencia.
- Evaluación comparativa de cuantizaciones: al incluir IQ2_XXS e IQ3_XXS en el mismo repo con el mismo harness, sirve para estudiar la degradación de calidad por precisión (diferencia de 2,4 puntos en HumanEval base entre ambas) antes de elegir un pack para producción.
- Pruebas de pipelines de CI/CD con código generado: la verificación con Docker-graded HumanEval indica que el modelo puede integrarse en flujos de generación y validación automática de parches, aunque con las cautelas de licencia y estabilidad del motor.

## Benchmarks y rendimiento

Resultados de HumanEval (Docker-graded, mismo harness) publicados por el autor:

| Pack | HumanEval base | HumanEval+ |
|---|---|---|
| NVFP4 oficial (referencia) | 153/164 (93,3%) | 145/164 (88,4%) |
| IQ3_XXS-MTP | 153/164 (93,3%) | 147/164 (89,6%) |
| IQ2_XXS-MTP | 149/164 (90,9%) | 142/164 (86,6%) |

Throughput medido en IQ2_XXS-MTP (máx. 128 tokens de salida, KV int8, split GPU 0/1):

| Contexto | Workers | Tokens/s |
|---|---|---|
| 2K | 1 | 124,5 |
| 2K | 2 | 84,0 |
| 4K | 1 | 74,6 |
| 4K | 2 | 37,9 |
| 16K | 1 | 36,8 |
| 16K | 2 | 17,0 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la información disponible. IQ3_XXS no tiene barrido de benchmarks acotados.

## Requisitos de hardware

- VRAM estimada: ~25,4 GB para IQ2_XXS y ~30,7 GB para IQ3_XXS (tamaño del pack; añadir overhead de KV int8 y contexto).
- Configuración verificada: split GPU 0/1 con KV int8; el KV 4-bit falla en split-GPU (issue #1510 de Basalt).
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan en configuraciones multi-GPU de 24 GB (p. ej. 2× RTX 4090) o en GPU profesionales de 40–80 GB (A100, H100) para el pack IQ3.
- ¿Cabe en consumer GPU? IQ2_XXS requiere al menos dos GPU de 16–24 GB en split; no cabe en una sola GPU de 24 GB sin offload.
- Opciones de despliegue: exclusivamente motor Basalt, build local de la rama `qwen4-35b` (commit convertidor `4c83d3fe`). Mainline 0.7.0 lee los packs, pero las secciones MTP injertadas y los expertos down Q2_0 solo están verificados en esa rama. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el modo two-worker reduce el throughput a la mitad aproximadamente en todos los contextos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unsloth-MTP-Basalt (IQ2/IQ3) | 35B | ~3B | 65K–256K | Apache-2.0 | Basalt v2, repo de terceros |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache-2.0 | safetensors, oficial |
| Qwen4-35B-A3B-NVFP4 (Basalt oficial) | 35B | ~3B | no disponible | Apache-2.0 | Basalt, oficial |
| unsloth/Qwen4-35B-A3B-GGUF (UD) | 35B | ~3B | no disponible | Apache-2.0 | GGUF, Unsloth |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría. El pack IQ3_XXS iguala al NVFP4 oficial en HumanEval base (93,3%) y lo supera ligeramente en HumanEval+ (89,6% frente a 88,4%).

## Limitaciones y advertencias

- El KV 4-bit falla en configuraciones split-GPU (issue #1510 de Basalt); hay que usar KV int8.
- La visión no es funcional: el proyector F16 de Unsloth es rechazado por la ruta BF16 del motor; con un donante BF16 el modelo devolvió imágenes azules para entradas rojas y verdes. Configuración segura: `vision=off`.
- IQ2_XXS falló la recuperación de código de referencia a 2K, 4K y 16K, lo que sugiere degradación en tareas de recuperación exacta con esa cuantización.
- Dependencia de una rama no principal del motor Basalt (`qwen4-35b`); mainline 0.7.0 no está verificado para las secciones MTP y Q2_0.
- El modo two-worker reduce el throughput aproximadamente a la mitad (de 124,5 a 84,0 tok/s a 2K).
- No hay información sobre sesgos, riesgo de alucinación ni cobertura de idiomas del modelo base en la documentación disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la estabilidad del empaquetado; conviene validar en el propio entorno antes de producción.
- Repositorio sin descargas ni validación comunitaria en el momento de la consulta (0 descargas, 0 likes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superjacques/Qwen4-35B-A3B-Unsloth-MTP-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/jacquesbezuidenhout
- Organización: https://huggingface.co/superjacques
