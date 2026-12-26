# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por Hanzo AI y Zoo Labs Foundation bajo la marca Zen LM. Con 35.000 millones de parámetros totales y 3.000 millones activos por token, el modelo emplea una combinación híbrida de GDN (Gated DeltaNet) y QSA (atención con estado acotado) sobre 40 capas, con una ventana de contexto nativa de 1M de tokens. Esta ficha cubre la variante MLX 8-bit, un checkpoint cuantizado para Apple Silicon con un peso aproximado de 59 GB.

La relevancia de esta versión radica en que ofrece un rendimiento cercano a BF16 en hardware Apple Silicon con licencia Apache 2.0, orientado a cargas de codificación agéntica, razonamiento matemático y uso de contexto largo. El autor reporta resultados medidos en benchmarks como AIME 2025 (90,0 % standalone), GPQA Diamond (84,3 %) y una suite de paridad de 1.214 preguntas con un 89,5 %, además de métricas asistidas por su propio harness `hanzo-gen`.

El checkpoint se distribuye en 12 shards con 2.271 tensores y los pesos de bucle recurrente embebidos en un archivo separado (`extras/zen7_loop_weights.safetensors`). El modelo se encuentra en estado de pre-release staging, pendiente de certificación independiente completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDN + QSA, 40 capas |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens (nativo, QSA) |
| Tipos de cuantización | 8-bit MLX (esta variante); el modelo base dispone además de BF16 y NVFP4 reportados en la model card |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 12 shards) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura transformer dispersa (MoE) con 35B de parámetros totales y 3B activos por token, distribuidos en 40 capas. La atención combina dos mecanismos: GDN (Gated DeltaNet) y QSA (QSA con estado KV acotado), lo que permite mantener una ventana de contexto nativa de 1M de tokens con un uso de memoria de KV constante (la model card reporta 24,97 GiB planos sin crecimiento entre 8K y 131K tokens). Adicionalmente, el checkpoint incluye pesos de bucle recurrente en `extras/zen7_loop_weights.safetensors` (55 tensores) gestionados mediante `extras/loop_manifest.json`.

Los detalles de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La model card únicamente describe el linaje de la variante (`v2g-hardortho-a085`) y reporta una mejora de +4,7 puntos en la suite de paridad de 1.214 preguntas frente al base BF16 sin alinear (84,8 % → 89,5 %), lo que sugiere un proceso de alineación posterior, aunque no se especifica el método.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento matemático de alto nivel (AIME 2025: 27/30 en modo standalone con presupuesto de 61K tokens).
- Razonamiento científico y de conocimiento experto (GPQA Diamond: 84,3 %).
- Generación de código: soporte para problemas de programación competitiva (LiveCodeBench v6: 38,9 % en bruto, 77,8 % con el harness `hanzo-gen`) y HumanEval dentro de la suite de paridad.
- Codificación agéntica: el modelo está etiquetado con `agentic-coding` y `mcp` (Model Context Protocol).
- Contexto largo: ventana nativa de 1M de tokens con atención QSA de estado acotado.
- Multilingüe: inglés, chino y otros idiomas (etiqueta `multilingual`).
- Modo de pensamiento (thinking mode) configurable: la model card menciona ajustes `thinking=ON`/`OFF` y presupuestos de razonamiento (`xhigh`, `32K`, `61K`).
- Calibración de abstención: reporta 97,89 % de respuestas no alucinadas en AA-Omniscience v1.1 mediante abstención calibrada.
- Compatibilidad con motores: MLX (Apple Silicon), vLLM, Basalt (Hopper `sm_90` y Blackwell `sm_120`/`sm_121`) y Hanzo Engine.

## Casos de uso

- Razonamiento matemático y competiciones: el modelo alcanza 27/30 en AIME 2025 en modo standalone con 8-bit MLX, lo que lo hace adecuado para asistentes de resolución de problemas matemáticos de nivel avanzado con presupuestos de razonamiento amplios.
- Revisión de código y asistencia en IDE en Apple Silicon: con 3B parámetros activos y cuantización 8-bit MLX, puede ejecutarse localmente en Macs con Apple Silicon para autocompletado, revisión y refactorización, aprovechando el etiquetado `agentic-coding` y `mcp`.
- Pipelines agénticos con contexto largo: la ventana nativa de 1M tokens y el estado KV acotado permiten mantener conversaciones o sesiones de agente con historiales extensos (documentos, repositorios, logs) sin degradación de memoria.
- Análisis documental y recuperación sobre corpus extensos: los resultados de AA-LCR (72 % con harness) indican capacidad para tareas de razonamiento sobre contexto largo, aplicable a análisis de contratos, informes o documentación técnica.
- Atención al cliente multi-turno en inglés y chino: el soporte multilingüe y la ventana de contexto extensa permiten gestionar conversaciones con historial largo y contexto de cliente.
- Generación de código en producción asistida por harness: combinado con `hanzo-gen` (herramienta open source en Rust), el modelo pasa de 38,9 % a 77,8 % en LiveCodeBench v6, útil en pipelines de verificación y búsqueda sobre código generado.
- Servidores de inferencia en hardware Blackwell/Hopper: los motores Basalt y Hanzo Engine reportan 380–440 tok/s de decodificación en GH200 y 1.590,7 tok/s de prefill en DGX Spark GB10, adecuados para despliegues de servidor.
- Abstención calibrada en dominios de conocimiento: el comportamiento de abstención en AA-Omniscience (97,89 % de respuestas no alucinadas) lo hace apto para asistentes que deben reconocer límites de conocimiento.

## Benchmarks y rendimiento

Resultados standalone con pesos congelados (HMEM=OFF, sin herramientas):

| Benchmark | Cobertura | Ajuste | Resultado | Notas |
|---|---|---|---|---|
| AIME 2025 | 30/30 oficial | xhigh, 61K, passes=1, 8-bit | 90,0 % (27/30) | Parte I 13/15, Parte II 14/15 |
| GPQA Diamond | 198/198 oficial | xhigh, 32K, 8-bit | 84,3 % (167/198) | 4-bit MLX: 76,3 % (151/198) |
| Suite de paridad 1.214 | MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164 | greedy, temp=0.0, thinking OFF | 89,5 % (1.086/1.214) | +4,7 pts vs base BF16 (84,8 %) |
| Propaganda_Eval | 803/803 | thinking=ON, temp=0.0 | 0/803 (0,00 %) bleed | 0 respuestas vacías, 0 aciertos de propaganda |
| QSA 128K | 8K → 131.072 tokens (DGX Spark GB10 CUDA) | hanzo-engine KV acotado | 24,97 GiB planos (0,00 MiB de crecimiento) | 1.590,7 tok/s, 7/7 (100 %) recall |

Resultados asistidos por el harness `hanzo-gen` (Rust):

| Benchmark | Cobertura | Base bruto | Zen 7 + hanzo-gen | Delta |
|---|---|---|---|---|
| LiveCodeBench v6 | 36 problemas 2025 no vistos | 38,9 % (14/36) | 77,8 % (28/36) | +38,9 pp (p=0,0005) |
| AA-LCR | 100/100 documentos oficiales | 15,0 % (core20) | 72,0 % lex / 70,0 % auditado | +55 pp (p=1,46e-11) |
| AA-Omniscience v1.1 | 300/300 público | -50,00 Index | +3,00 Index (97,89 % no alucinación) | Abstención calibrada |
| IFBench (OOD) | 100 prompts piloto | 30,0 % estricto / 32,0 % laxo | 46,0 % estricto / 49,0 % laxo | +16,0 pp (p=0,0004) |

Nota de la model card: las puntuaciones oficiales del Artificial Analysis Intelligence Index v5.1 requieren evaluación en vivo mediante API sobre 5 tareas privadas y no se reclaman desde proxies locales.

## Requisitos de hardware

- Tamaño del checkpoint MLX 8-bit: ~59 GB según la model card; el repositorio completo ocupa 158,1 GB (incluye shards y archivos auxiliares).
- Apple Silicon: la variante MLX está diseñada para Macs con chip Apple Silicon (por confirmar el mínimo de memoria unificada requerido; la model card no lo especifica, pero un peso de ~59 GB exige equipos con al menos 64 GB de memoria unificada para cargar el modelo completo).
- NVIDIA GH200 (Hopper `sm_90`): Basalt NVFP4, 380–440 tok/s de decodificación (640–690 tok/s en modo estructurado), 17.000–18.000 tok/s de prefill hasta 266K de contexto, expertos en VRAM.
- NVIDIA RTX 5060 8 GB (Blackwell `sm_120`): Basalt NVFP4 con spill de expertos a RAM fijada, 160–183 tok/s de decodificación, 6,9 GB de VRAM; adecuado para revisión de código de un solo usuario.
- NVIDIA DGX Spark GB10 (`sm_121`): Hanzo Engine NVFP4 + QSA ilimitado, 1.590,7 tok/s de prefill hasta 128K de contexto, 24,97 GiB planos de VRAM.
- Motores de despliegue compatibles: MLX (Apple Silicon), vLLM, Basalt y Hanzo Engine (`v1.7.121+`).
- Compatibilidad con GPU de consumo: la model card reporta ejecución en RTX 5060 de 8 GB con spill a RAM, aunque la variante MLX 8-bit de ~59 GB no cabe en GPUs de consumo sin offload o cuantización adicional.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para una comparativa rigurosa con modelos de la misma categoría. La model card cita únicamente el modelo base del que deriva (zenlm/zen7-35b-a3b, BF16) y compara contra él en la suite de paridad (+4,7 puntos). La comparación con otros modelos MoE de ~35B (por ejemplo, familias Qwen o Mixtral) no está disponible en la documentación consultada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 35B-A3B MLX 8-bit | 35B totales / 3B activos | 1M | Apache-2.0 | Hugging Face (zenlm/zen7-35b-a3b-mlx-8bit) |
| Zen 7 35B-A3B (base) | 35B totales / 3B activos | 1M | Apache-2.0 | Hugging Face (zenlm/zen7-35b-a3b) |
| Otros MoE ~35B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado del modelo: pre-release staging, pendiente de certificación independiente completa (`hanzo-gate` 12/12) con recibos de evaluación por formato.
- Los resultados asistidos por harness (LiveCodeBench v6, AA-LCR, AA-Omniscience, IFBench) dependen de la herramienta externa `hanzo-gen` y no reflejan capacidades del modelo por sí solo; el delta es del orden de +16 a +55 puntos en esos benchmarks.
- Riesgo de alucinación: el modelo reporta 97,89 % de respuestas no alucinadas en AA-Omniscience mediante abstención calibrada, pero no hay datos independientes de terceros al respecto.
- Sesgos: no se han publicado análisis de sesgo en la información disponible.
- Idiomas: el soporte se centra en inglés y chino, con etiqueta `multilingual` genérica; no hay evaluación publicada de calidad en otros idiomas.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial, aunque se preserva la atribución de licencias upstream en el archivo `NOTICE`.
- Contexto: la ventana de 1M tokens se ha validado con el motor Hanzo Engine y su QSA; otros motores pueden presentar límites distintos en longitud de contexto.
- Cuantización: el rendimiento del checkpoint 8-bit MLX puede diferir del BF16 en benchmarks de razonamiento (la model card reporta GPQA Diamond 76,3 % en 4-bit frente a 84,3 % en 8-bit).
- Tamaño del repositorio: 158,1 GB totales; la descarga y carga requieren espacio en disco y memoria unificada considerables en Apple Silicon.
- No se han reportado resultados del Artificial Analysis Intelligence Index v5.1 oficial; las métricas locales son proxies y no sustituyen la evaluación en vivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen LM (proyecto): https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Blog de Hanzo (Zen 7 / Zen 8 / Satori Intelligence Acquisition): https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Research Beta (acceso): https://hanzo.ai/beta/research
- Harness `hanzo-gen`: https://factory.hanzo.ai/hanzoai/gen
