# patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-REAP192-GGUF es una versión podada y cuantizada en formato GGUF del modelo DeepSeek-V4.1-Flash-1017, publicado por el desarrollador independiente patrickbdevaney. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidad de visión (pipeline image-text-to-text) que conserva 192 de los 384 expertos enrutados por capa, seleccionados mediante la técnica REAP de poda de expertos. El resultado son 280.050.599.024 parámetros en el GGUF (de los cuales 271.790 millones corresponden a expertos enrutados), empaquetados en cuantización mixta L3 con un promedio de 2,62 bits por peso.

El modelo está pensado para ejecutarse en una única máquina con 128 GB de memoria y una unidad NVMe local, con especial orientación a la Jetson AGX Thor. Las tablas Engram de 189 GiB se leen desde NVMe, por lo que no consumen memoria RAM. En la Jetson AGX Thor decodifica a 12,3-12,5 tokens por segundo, y a 17,3-20,7 tok/s con el drafter DSpark propio del modelo base. El repositorio incluye además el proyector de visión (mmproj) y el drafter DSpark, ambos sin podar.

Es relevante porque demuestra una vía práctica para ejecutar un modelo de 280 mil millones de parámetros con capacidades multimodales en hardware de borde, a costa de una poda agresiva de expertos. Conviene señalar que la cuantización L3 no superó su puerta de liberación preregistrada en acuerdo top-1 (0,7725 frente a un mínimo de 0,78), aunque sí pasó el umbral de kl32 (0,508). El autor lo publicó como "near-miss" el 26 de octubre de 2026. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arquitectura GGUF `deepseek41`), 40 bloques, con torre de visión ViT de 32 capas y drafter DSpark |
| Parametros totales | 280.050.599.024 (280,05 B) |
| Parametros activos | 6 expertos enrutados de 192 por capa, más 1 experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | Cabecera: 1.048.576 tokens; la rama de llama.cpp lo limita a 16.384 por defecto; 32.768 validado |
| Tipos de cuantizacion | L3 mixta: IQ3_XXS (capas protegidas), IQ2_XS, IQ2_XXS, IQ2_S en expertos enrutados; Q8_0 en atención/compresor/indexer/engram_wkv; Q6_K en experto compartido, embeddings y salida; BF16 router; F32 hiperconexiones, normas, sinks y sesgos. Promedio 2,62 bpw |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (3 particiones L3), más mmproj BF16 y drafter DSpark Q8_0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 bloques, dimensión de embedding 5120, 64 cabezas de atención y 1 cabeza KV (atención multi-query), con longitud de clave de 512. Cada capa conserva 192 de los 384 expertos enrutados originales, con 6 expertos activos y 1 experto compartido. La poda se realizó mediante REAP (expert pruning) sobre el modelo base DeepSeek-V4.1-Flash-1017, concretamente a partir del maestro REAP192-MXFP4 con el conjunto de retención `1ace9b33…` almacenado en la cabecera GGUF como `deepseek41.reap.keep_ids`. No se aplicó ganancia de curación (`deepseek41.reap.routed_gain` ausente): la suma enrutada es la del maestro sin curar.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La cuantización L3 emplea precisiones diferenciadas por tipo de tensor: IQ3_XXS en las capas protegidas 0, 1, 2, 8, 14, 20, 37, 38 y 39 (27 tensores), e IQ2_XS (79 tensores), IQ2_XXS (12) e IQ2_S (2) en el resto de expertos enrutados. El modelo incluye innovaciones destacables: decodificación especulativa mediante el drafter DSpark propio del modelo base (arquitectura `dflash`, 3 bloques, 128 expertos MXFP4 cada uno, cuantizado Q8_0), tablas Engram de 189 GiB leídas desde NVMe, y un proyector de visión `deepseek41v` que integra el ViT de 32 capas del modelo base más el aligner, sin podar.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat V4.1 embebida en la cabecera.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Razonamiento y generación de código, incluyendo tareas de KernelBench L1 según las evaluaciones del autor.
- Llamada a herramientas (tool calling): las evaluaciones del autor miden el kl32 en tokens de decisión de llamada a herramienta sobre 2.122 llamadas retenidas.
- Ejecución de tareas en modo libre (free-running) con tasas de aprobación por dominio medidas sobre 1.922 ítems.
- Decodificación especulativa con el drafter DSpark, que incrementa el throughput de 12,3-12,5 tok/s a 17,3-20,7 tok/s.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de ejecución en hardware de borde (Jetson AGX Thor) gracias a la lectura de tablas Engram desde NVMe.

## Casos de uso

- Asistente conversacional local en hardware de borde: el modelo puede mantener conversaciones multi-turno con una ventana de contexto de 16.384 tokens (32.768 validados) ejecutándose íntegramente en una Jetson AGX Thor con 128 GB de memoria, sin depender de la nube.
- Análisis de documentos con imágenes: gracias al proyector de visión incluido, puede procesar capturas, diagramas o documentos escaneados junto con texto, adecuado para entornos con requisitos de privacidad donde los datos no deben salir del dispositivo.
- Generación de código en pipelines locales: el soporte de tool calling y la evaluación en KernelBench L1 lo hacen apto para asistentes de código integrados en flujos de CI/CD en máquinas con NVMe, aunque con la advertencia de mayor truncamiento en generación larga de código (0,163 frente a 0,116 del build U312).
- Automatización de agentes con llamada a herramientas: las 2.122 llamadas de herramienta evaluadas y su kl32 de 0,1469 en tokens de decisión permiten integrarlo en agentes que invocan APIs o funciones locales, con la salvedad de que el modelo U312 alternativo obtiene mejor kl32 (0,0649).
- Procesamiento por lotes en el borde para clasificación y extracción de información: la decodificación a 12-20 tok/s permite procesar colas de tareas moderadas en una única máquina sin GPU de datacenter.
- Investigación y experimentación con poda de expertos: el repositorio documenta exhaustivamente las puertas de liberación, los conjuntos de retención y las métricas de fidelidad, lo que lo convierte en un artefacto útil para estudiar el impacto de REAP en modelos MoE grandes.
- Despliegue con llama.cpp en entornos con memoria limitada: la lectura de tablas Engram desde NVMe permite ejecutar un modelo de 280 B con 85,6 GiB de pesos en disco, sin necesidad de mantener todo en RAM.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor sobre la Jetson AGX Thor, no benchmarks estándar de la comunidad. Se presentan a continuación junto con la comparación frente al build U312 del mismo autor:

| Metrica | REAP192-GGUF (L3/A192) | U312-Thor | Notas |
|---|---|---|---|
| kl32 L1 (69 filas retenidas) | 0,764 | 0,490 | Menor es mejor |
| kl32 en tokens de decisión de tool call (2.122 llamadas) | 0,1469 | 0,0649 | Menor es mejor |
| Tasa de aprobación por dominio agrupada (1.922 ítems) | 0,407 | 0,460 | McNemar p 8,4e-08 |
| Guard | 0,744 | 0,816 | Mayor es mejor |
| Truncamiento en generación larga de código | 0,116 | 0,163 | Menor es mejor |
| KernelBench L1 | 0,32 | 0,18 | Mayor es mejor |
| Acuerdo top-1 (puerta de liberación) | 0,7725 (IC 95%: 0,712-0,829) | no disponible | Mínimo exigido: 0,78; no superado |
| kl32 (puerta de liberación) | 0,508 | no disponible | Superado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo está diseñado para una máquina con 128 GB de memoria. Los pesos L3 ocupan 85,55 GiB en disco (91.862.148.960 bytes en 3 particiones); el proyector de visión añade 0,91 GiB y el drafter DSpark 7,43 GiB. Las tablas Engram de 189 GiB se leen desde NVMe y no consumen memoria.
- Almacenamiento: se requiere una unidad NVMe local para las tablas Engram; el repositorio completo ocupa 100,8 GB.
- GPU recomendadas: Jetson AGX Thor (única plataforma con mediciones publicadas: 12,3-12,5 tok/s sin drafter, 17,3-20,7 tok/s con DSpark). No hay datos publicados para A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? No hay información que confirme su funcionamiento en GPUs de consumo convencionales; el diseño apunta a una única máquina con 128 GB de memoria y NVMe, no a una GPU de escritorio.
- Opciones de despliegue: exclusivamente la rama de llama.cpp `deepseek-v4.1-reap-thor` del autor (https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor). No se indica compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 12,3-12,5 tok/s en decodificación simple y 17,3-20,7 tok/s con especulación DSpark, medidos por el autor el 30 de octubre de 2026 en Jetson AGX Thor.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Runtime | Rendimiento medido | Licencia |
|---|---|---|---|---|---|---|
| REAP192-GGUF (este repo) | GGUF L3 + mmproj + DSpark | 85,6 GiB | 16.384 por defecto (32.768 validado) | llama.cpp rama `deepseek-v4.1-reap-thor` | 12,3-12,5 tok/s; 17,3-20,7 con DSpark | MIT |
| REAP192-Thor | `thor-v1` (Q2_K/Q3_K expertos, FP8 dense, NVFP4 overlay) | 106,9 GiB | no disponible | Servidor CUDA (solo Jetson AGX Thor) | 25,3 tok/s; 25,1-40,2 con especulación | MIT |
| U312-Thor | Thor (sin GGUF) | no disponible | no disponible | Servidor CUDA Thor | Mejor kl32 (0,490 vs 0,764) y aprobación (0,460 vs 0,407); peor truncamiento en código | MIT |

El modelo base sin podar (deepseek-ai/DeepSeek-V4.1-Flash-1017) es la referencia de fidelidad, pero no se dispone de sus métricas de rendimiento en la información proporcionada. No se dispone de datos sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La cuantización L3 no superó la puerta de liberación preregistrada de acuerdo top-1: 0,7725 frente a un mínimo de 0,78 (IC 95%: 0,712-0,829). Fue liberada como "near-miss" tras pasar el smoke test de generación.
- El nivel de mayor precisión L2 falló ambos umbrales y no se publicó.
- La poda REAP a 192 de 384 expertos degrada la fidelidad respecto al modelo sin podar: kl32 L1 de 0,764 y kl32 de tool call de 0,1469, peores que el build U312.
- Mayor truncamiento en generación larga de código (0,163 frente a 0,116 del U312), lo que puede afectar a tareas de generación extensa.
- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- El contexto real está limitado a 16.384 tokens por defecto en la rama de llama.cpp, muy por debajo de los 1.048.576 declarados en la cabecera; 32.768 está validado.
- Dependencia de una rama específica de llama.cpp del autor y de una plataforma concreta (Jetson AGX Thor); no hay soporte documentado para otros runtimes ni GPUs.
- Las tablas Engram requieren una unidad NVMe local; sin ella el modelo no puede ejecutarse.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción dada la puerta de liberación no superada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Maestro MXFP4: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
- Build REAP192-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor
- Build U312-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Rama de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Servidor CUDA: https://github.com/patrickbdevaney/deepseek-v4.1-flash-cuda-server
- Documentación S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Puntuaciones de evaluación U312: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
