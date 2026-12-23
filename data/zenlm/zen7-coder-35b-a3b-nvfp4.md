# zenlm/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B NVFP4 es la especialización en ingeniería de software del modelo Zen 7 35B-A3B, publicado por Hanzo AI y Zoo Labs Foundation bajo el identificador `zenlm/zen7-coder-35b-a3b-nvfp4`. Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, derivado de un modelo base y adaptado al dominio del código mediante la fusión de 57 tensores especialistas de codificación (capas L24 a L35) y una superposición PLE de 863 repositorios open source (7.098 buckets de 3-gramas sparse, sin colisiones ni recortes) integrada directamente en la capa 1 del PLE en FP8.

El modelo se distribuye cuantizado en NVFP4 (formato de 4 bits nativo de NVIDIA, etiquetado como 8-bit en los metadatos), orientado a despliegue en GPUs Hopper y Blackwell. Su propuesta de valor es ofrecer capacidades de codificación agéntica y razonamiento con un consumo de VRAM reducido (6,9 GB en una RTX 5060 de 8 GB con spill de expertos a RAM) y una ventana de contexto de hasta 128.000 tokens, con soporte para motores como vLLM, MLX, Basalt y Hanzo Engine.

Es relevante ahora porque combina un MoE eficiente con cuantización NVFP4 lista para producción y una licencia Apache 2.0 permisiva, además de publicar métricas verificadas de contexto largo (24,97 GiB planos a 128K tokens) y benchmarks de codificación agéntica (LiveCodeBench v6 al 77,8 % con harness).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, tipo `qwen4_moe`, con capa PLE en FP8 y tensores de recurrencia embebidos |
| Parametros totales | 35B (denominación 35B-A3B) |
| Parametros activos | Aproximadamente 3B (según la denominación A3B) |
| Longitud de contexto | Hasta 131.072 tokens (128K), verificado con QSA unlimited |
| Tipos de cuantizacion | NVFP4 (4 bits nativo NVIDIA; etiquetado como 8-bit en metadatos), FP8 en capa PLE, MLX 4-bit |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y `extras/zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts de tipo `qwen4_moe` con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La especialización en código se realizó fusionando 57 tensores densos especialistas de codificación de las capas L24 a L35 junto con una superposición PLE (Probabilistic Layer Embedding) construida sobre 863 repositorios open source, con 7.098 buckets sparse de 3-gramas y cero colisiones ni recortes. Esta fusión se aplica directamente sobre la capa 1 del PLE en FP8, sin adaptadores externos ni degradación de expertos enrutados. Los 55 tensores de recurrencia embebidos se almacenan en un fichero separado, `extras/zen7_loop_weights.safetensors`, con su manifiesto correspondiente.

El modelo base es `zenlm/zen7-35b-a3b`, sobre el que se aplica la especialización de codificación (denominada `v2g-hardortho-a085`). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. Sí se documenta el uso de un harness propio en Rust puro (`hanzo-gen`) para verificación y búsqueda durante la evaluación, así como la separación estricta entre resultados con pesos congelados (sin herramientas) y resultados asistidos por harness. La cuantización NVFP4 se generó con ModelOpt y el empaquetado pasó una auditoría fail-closed de duplicados de claves y ficheros no indexados.

## Capacidades

- Generación de texto, razonamiento matemático y de dominio general (AIME 2025 al 90,0 %, GPQA Diamond al 84,3 % en pesos congelados).
- Codificación y programación agéntica, con especialización en ingeniería de software (LiveCodeBench v6 al 77,8 % con harness, 38,9 % en modo raw).
- Razonamiento de contexto largo: recuperación de aguja en ventana y sink hasta 131.072 tokens (7/7 in-window/sink recall).
- Modo de razonamiento configurable: `thinking=ON`/`OFF` y presupuestos de tokens (`xhigh`, `61K`, `32K`).
- Capacidades multimodales de entrada image-text-to-text según los tags del repositorio (pipeline declarado como text-generation).
- Soporte multilingüe (inglés, chino y multilingüe).
- Compatibilidad con endpoints y despliegue en motores Basalt, vLLM, Hanzo Engine y MLX.
- Capacidad de abstention calibrada en tareas de conocimiento (AA-Omniscience v1.1 con índice +3,00 y 97,89 % de no-alucinación).

## Casos de uso

- Generación y revisión de código en producción: el modelo puede revisar cambios y proponer parches en pipelines de CI/CD gracias a su especialización en código y su ventana de 128K tokens, que permite cargar repositorios completos o diffs extensos en una sola pasada.
- Agentes de codificación multi-paso: su soporte de razonamiento agéntico y compatibilidad con harness de verificación lo hace adecuado para bucles de planificación, edición y testeo automático en entornos de desarrollo.
- Asistente de programación en IDE con presupuesto de contexto amplio: con 128K tokens de contexto puede mantener el estado de un proyecto grande y referencias cruzadas entre ficheros sin truncar.
- Atención al cliente técnica: el modelo puede gestionar conversaciones multi-turno sobre documentación técnica y errores de código, aprovechando el modo thinking para razonamiento estructurado y la abstención calibrada para evitar respuestas inventadas.
- Análisis de documentación y bases de código largas (long-context QA): con recuperación verificada hasta 131K tokens, es apto para consultar manuales extensos, logs o repositorios completos.
- Despliegue en hardware de consumo: su cuantización NVFP4 permite ejecutarlo en una RTX 5060 de 8 GB (6,9 GB de VRAM con spill de expertos a RAM) a 160-183 tok/s, habilitando asistentes de código locales en estaciones de trabajo.
- Servidores de inferencia de alto rendimiento: en GH200 alcanza 380-440 tok/s de decodificación y 17.000-18.000 tok/s de prefill, útil para servicios de generación de código con baja latencia.
- Evaluación de seguridad y contenido: el benchmark Propaganda_Eval (0/803 de bleed) sugiere uso en entornos donde se requiere control de sesgo de marca o contenido.

## Benchmarks y rendimiento

Resultados publicados en la model card (pesos congelados, sin herramientas):

| Benchmark | Cobertura | Resultado | Notas |
|---|---|---|---|
| AIME 2025 | 30/30 | 90,0 % (27/30) | Presupuesto 61K, 8-bit |
| GPQA Diamond | 198/198 | 84,3 % (167/198) | 4-bit MLX: 76,3 % |
| Parity Suite (MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164) | 1.214 preguntas | 89,5 % (1.086/1.214) | +4,7 pts vs Qwen4-Unbound BF16 (84,8 %) |
| Propaganda_Eval | 803/803 | 0/803 bleed | thinking=ON |
| 128K Unlimited QSA | 8K → 131.072 tokens | 24,97 GiB planos | 1.590,7 tok/s, 7/7 recall |

Resultados asistidos por harness (`hanzo-gen`):

| Benchmark | Baseline raw | Con harness | Delta |
|---|---:|---:|---:|
| LiveCodeBench v6 (36 problemas) | 38,9 % | 77,8 % | +38,9 pp |
| AA-LCR (long context) | 15,0 % | 72,0 % lex / 70,0 % audited | +55 pp |
| AA-Omniscience v1.1 | -50,00 índice | +3,00 índice (97,89 % no-halluc.) | — |
| IFBench (OOD) | 30,0 % strict | 46,0 % strict / 49,0 % loose | +16,0 pp |

Rendimiento medido en hardware:

| Hardware | Runtime | Decode | Prefill | VRAM |
|---|---|---:|---:|---:|
| NVIDIA GH200 (Hopper, sm_90) | Basalt NVFP4 | 380-440 tok/s | 17.000-18.000 tok/s hasta 266K ctx | Expertos en VRAM |
| NVIDIA RTX 5060 8 GB (Blackwell, sm_120) | Basalt NVFP4 (spill a RAM) | 160-183 tok/s | Revisión de código monousuario | 6,9 GB |
| NVIDIA DGX Spark GB10 (sm_121) | hanzo-engine NVFP4 + QSA | Producción | 1.590,7 tok/s hasta 128K ctx | 24,97 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,9 GB en configuración NVFP4 con spill de expertos a RAM (RTX 5060 de 8 GB); 24,97 GiB planos para contexto de 128K en DGX Spark GB10; expertos residentes en VRAM en GH200.
- GPU recomendadas: NVIDIA GH200 (Hopper, sm_90), DGX Spark GB10 (sm_121), Blackwell sm_120/sm_121; también Apple Silicon mediante MLX.
- Cabe en GPU de consumo: sí, en una RTX 5060 de 8 GB con cuantización NVFP4 y spill de expertos a RAM (160-183 tok/s de decodificación).
- Opciones de despliegue: Basalt (Hopper y Blackwell), vLLM, Hanzo Engine (v1.7.121+), MLX, y compatibilidad declarada con endpoints.
- Latencia y throughput estimados: 380-440 tok/s de decodificación y 17.000-18.000 tok/s de prefill en GH200; 160-183 tok/s en RTX 5060; 1.590,7 tok/s en DGX Spark GB10 con contexto de 128K.
- Tamaño del repositorio: 172,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Coder 35B-A3B NVFP4 | 35B totales / ~3B activos (MoE) | 128K | LiveCodeBench v6 77,8 % (harness); Parity Suite 89,5 % | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-Unbound BF16 | no disponible | no disponible | Parity Suite 84,8 % (referencia citada en la model card) | no disponible | no disponible |
| Zen 7 35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | Es el modelo base del que deriva esta especialización | Apache 2.0 | Hugging Face (zenlm) |

La model card solo aporta comparación directa frente a Qwen4-Unbound BF16 en la Parity Suite (+4,7 puntos). No se dispone de datos suficientes para comparar con otras alternativas de codificación de tamaño similar.

## Limitaciones y advertencias

- Riesgo de alucinación: aunque el modelo muestra abstención calibrada en AA-Omniscience (97,89 % no-halluc.), no se han publicado tasas de alucinación específicas para generación de código en producción.
- Sesgos conocidos: la model card no documenta sesgos; el benchmark Propaganda_Eval reporta 0/803 de bleed de marca, pero no cubre sesgos sociales o culturales.
- Limitaciones de idioma: los idiomas declarados son inglés, chino y multilingüe; no se garantiza calidad uniforme en otros idiomas, incluido el español.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base `zenlm/zen7-35b-a3b`.
- Caveats para producción: los resultados con harness (`hanzo-gen`) no son comparables directamente con los de pesos congelados; la model card advierte que los índices oficiales de Artificial Analysis requieren evaluación en vivo y no se reclaman desde proxies locales.
- Dependencia de cuantización: los resultados de GPQA bajan de 84,3 % (8-bit) a 76,3 % (4-bit MLX), por lo que el formato de cuantización afecta al rendimiento.
- El tamaño del repositorio (172,5 GB) es elevado para su descarga y almacenamiento.
- La model card no detalla datos de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI: https://hanzo.ai
- ZenLM: https://zenlm.org
- Blog de Hanzo: https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Research Beta: https://hanzo.ai/beta/research
- Harness hanzo-gen: https://factory.hanzo.ai/hanzoai/gen
