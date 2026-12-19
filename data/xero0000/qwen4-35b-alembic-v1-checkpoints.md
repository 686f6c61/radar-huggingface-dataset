# xero0000/Qwen4-35B-Alembic-v1-checkpoints

## Resumen

Qwen4-35B-Alembic-v1-checkpoints es el archivo intermedio de checkpoints y linaje experimental del entrenamiento Qwen4-35B-Alembic-v1, publicado por el usuario xero0000. Se trata de un conjunto de adaptadores LoRA (formato PEFT) montados sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE híbrido de 35.000 millones de parámetros totales con 3.000 millones activos que combina atención QSA, Gated DeltaNet, Hyper-Connections, 256 expertos enrutados y proyecciones PLE de tipo Engram.

El repositorio no contiene pesos listos para producción, sino el historial completo de etapas de entrenamiento (SFT, DPO, RPO y mezclas Pareto de adaptadores) con sus métricas de evaluación. Su relevancia es fundamentalmente metodológica: documenta un pipeline de auto-mejora iterativa (RSI) con filtros de paridad y evaluación ejecutable, incluyendo checkpoints rechazados como controles negativos. El tamaño del repositorio es de 56,3 GB y la licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: QSA attention + indexer, Gated DeltaNet (atención lineal), Hyper-Connections, 256 expertos enrutados y Engram PLE |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (modelo base); adaptador LoRA entrenable de 222,1M parámetros |
| Longitud de contexto | 8.192 tokens (ventana de entrenamiento SFT) |
| Tipos de cuantización | No disponible en este repositorio (las versiones GGUF cuantizadas se publican en el repositorio de release) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptadores LoRA, r=64, alpha=128) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención QSA con indexer, capas de atención lineal Gated DeltaNet, Hyper-Connections y una capa MoE con 256 expertos enrutados más proyecciones PLE de tipo Engram. El adaptador LoRA de Alembic-v1 tiene rango 64 y alpha 128, con 222,1 millones de parámetros entrenables repartidos en 19 familias de módulos compartidos (atención QSA e indexer, Gated DeltaNet, MLP del experto compartido y su gate, Hyper-Connections y proyecciones clave/valor PLE). Los 256 expertos enrutados y las capas de visión permanecen congelados al 100% mediante una aserción en tiempo de ejecución previa al primer paso, con el objetivo de preservar el conocimiento del modelo base y evitar el colapso de enrutamiento MoE.

El entrenamiento se organiza en ocho etapas documentadas: Stage 1 SFT sobre 38.555 filas verificadas de dominios AI/ML, CUDA/Triton y sistemas distribuidos (eval_loss de 0,5373 a 0,4775); Stage 1.5 de calibración terse (rechazada por regresiones de formato en etiquetas think); Stage 2A micro-SFT (rechazada); Stage 2B DPO con 266 pares anclados a paridad; Stages 3 y 4 con RPO on-policy sobre rollouts en Blackwell; Stage 5 RPO acumulativo sin deriva sobre 630 pares con filtro de paridad y mezcla Pareto de LoRA; Stage 6 con reparación quirúrgica y auto-reparación Triton 3.8; Stage 7 de maestría en speedup; y Stage 8 con 1.851 pares acumulados y una mezcla Pareto de tres vías (55% Stage 8, 25% Stage 6, 20% Stage 7) que constituye el campeón final de release.

## Capacidades

- Generación de código en dominios AI/ML, CUDA y Triton, con énfasis en kernels optimizados y reparación iterativa de errores de compilación.
- Razonamiento de múltiples pasos con modo de esfuerzo configurable (effort=low) y cadenas de pensamiento concisas.
- Auto-reparación de código en dos turnos y corrección guiada por errores de compilación o ejecución.
- Optimización de rendimiento (speedup-first) con métricas de compilación y ejecución (fast_1_eager, fast_1_min).
- Evaluación ejecutable mediante ESE (Engine-Audit) con conmutación en caliente de la escala LoRA (0,0 frente a 1,0).
- Capacidades de visión heredadas del modelo base, aunque las capas de visión quedan congeladas en este adaptador.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Generación y optimización de kernels CUDA y Triton: el adaptador está entrenado específicamente sobre tareas de compilación y speedup, con métricas verificadas de L2 compilado al 74% y L2 fast_1_eager al 47%, lo que lo hace adecuado para pipelines que requieren kernels funcionales y rápidos.
- Auto-reparación de código en producción: el pipeline de entrenamiento incluye reparación en dos turnos y auto-reparación Triton 3.8, por lo que el modelo puede integrarse en bucles de corrección automática de errores de compilación.
- Investigación sobre entrenamiento RSI (Recursive Self-Improvement): el repositorio documenta ocho etapas con checkpoints rechazados y aceptados, sirviendo como referencia reproducible para estudiar DPO, RPO, filtros de paridad y mezclas Pareto de adaptadores.
- Evaluación de modelos con benchmarks ejecutables: el linaje incluye evaluación ESE sobre 101 tareas estrictamente reservadas (ml-hard, cuda, quality, frontier), útil para diseñar suites de evaluación ejecutable.
- Ajuste fino eficiente en memoria: al ser un adaptador LoRA de 222,1M parámetros sobre un MoE con expertos congelados, permite adaptar el modelo base sin reentrenar los 35B parámetros completos.
- Desarrollo de asistentes de programación especializados en sistemas distribuidos y ML de frontera: el SFT de Stage 1 cubre 38.555 filas de estos dominios con ventana de 8.192 tokens.
- Control negativo y transparencia experimental: los checkpoints rechazados (Stage 1.5, Stage 2A) permiten reproducir ablaciones y verificar que las decisiones de promoción se basan en métricas.

## Benchmarks y rendimiento

Los resultados proceden de la evaluación local eval-deep-101 (101 tareas ejecutables estrictamente reservadas: ml-hard 17, cuda 22, quality 17, frontier 45) con temperatura 0,6, top_p 0,95, top_k 20 y effort=low.

| Checkpoint | eval_loss | Total pass | ml-hard | cuda | quality | frontier |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | — | 95/101 (94,1%) | 16/17 | 22/22 | 16/17 | 41/45 |
| SelfForge-35B (warm-start, greedy) | — | 91/101 (90,1%) | 13/17 | 22/22 | 15/17 | 41/45 |
| stage1/checkpoint-250 (greedy) | 0,5373 | 92/101 (91,1%) | 15/17 | 21/22 | 15/17 | 41/45 |
| stage1/checkpoint-500 | 0,5141 | 93/101 (92,1%) | 15/17 | 21/22 | 15/17 | 42/45 |
| stage1/checkpoint-1500 | 0,4848 | 94/101 (93,1%) | 17/17 | 22/22 | 14/17 | 41/45 |
| stage5_soup_a25 (promoted-champion) | — | 90/101 cloud eval-deep | — | — | — | — |
| stage6_soup_a20 (promoted-champion) | — | — | — | — | — | — |
| stage7/checkpoint-90 (promoted-champion) | — | 89/101 cloud eval-deep | — | — | — | — |
| stage8_soup_3way_55_25_20 (campeón final) | — | 91/101 cloud eval-deep | — | — | — | — |

Métricas adicionales del campeón final (Stage 8): 69,5% en el benchmark completo de 200 problemas KB a 8K (L1 74%, L2 65%, 35% fast_1_eager, 47% L2 fast_1_eager, 16,5% fast_1_min) y 86,6% (142/164) en HumanEval-164. El checkpoint de Stage 6 alcanzó 60,5% (1e-2) y 52,0% (1e-4) en el mismo benchmark de 200 problemas, con L1 al 59% y L1 fast_1_min al 21%. El checkpoint de Stage 7 alcanzó L2 compilado al 74%, L2 fast_1_eager al 45% y L2 fast_1_min al 16% (5,3x). No se han publicado resultados de MMLU, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base completo (35B parámetros): aproximadamente 70 GB en FP16 y 35-40 GB en cuantización de 8 bits; no disponible para cuantizaciones de 4 bits en este repositorio.
- GPU recomendadas: A100 80 GB o H100 para el modelo base en precisión completa; el adaptador LoRA por sí solo (222,1M parámetros) ocupa menos de 1 GB en FP16.
- GPU de consumo: el modelo base de 35B no cabe en GPUs de consumo estándar en FP16; en cuantización de 4 bits podría aproximarse a 20 GB, pero no se proporcionan datos específicos en esta información.
- Opciones de despliegue: el repositorio usa la librería PEFT; las versiones GGUF cuantizadas y los pesos finales promovidos se publican en el repositorio xero0000/Qwen4-35B-Alembic-v1. No se especifican opciones de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-Alembic-v1-checkpoints | 35B totales / 3B activos (adaptador LoRA de 222,1M) | 8.192 tokens (entrenamiento) | Apache 2.0 | Checkpoints intermedios en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Modelo base en HF |
| joshuaswarren/SelfForge-35B (warm-start) | 35B totales / 3B activos | No disponible | No disponible | Modelo en HF |

La comparativa se limita a los modelos referenciados en la model card. No se dispone de datos de benchmarks generales (MMLU, GSM8K) para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio contiene checkpoints intermedios y adaptadores LoRA, no pesos finales listos para producción; para inferencia debe usarse el repositorio de release xero0000/Qwen4-35B-Alembic-v1.
- El modelo base evalúa 95/101 en eval-deep-101, por encima del campeón final (91/101 en cloud eval-deep), lo que indica que el ajuste puede degradar ligeramente el rendimiento general en tareas fuera del dominio de entrenamiento.
- Los benchmarks se centran en tareas ejecutables de código (CUDA, Triton, ML); no hay datos de rendimiento en lenguaje natural general, matemáticas o multilingüismo.
- Riesgo de alucinación en código: aunque el pipeline incluye evaluación ejecutable, los resultados no garantizan corrección en dominios no cubiertos por el SFT.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B y del warm-start SelfForge-35B, no disponibles en esta información.
- El adaptador congela los 256 expertos MoE y las capas de visión, por lo que no incorpora conocimiento nuevo en esas áreas.
- La evaluación se realizó con configuración específica (temperatura 0,6, top_p 0,95, top_k 20, effort=low); el rendimiento puede variar con otros parámetros de decodificación.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1-checkpoints
- Repositorio de release (pesos finales y GGUF): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Warm-start: https://huggingface.co/joshuaswarren/SelfForge-35B
