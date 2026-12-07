# piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark

## Resumen

Qwen4-35B-A3B-NVFP4-DGX-Spark es un checkpoint de investigación publicado por el usuario piconv (bajo el paraguas PicoNVIDIA) que empaqueta el modelo Qwen4-35B-A3B de Qwen en cuantización NVFP4 (W4A16) junto con un drafter especulativo DFlash2 y un shortlist de vocabulario, todo optimizado para servir en una única NVIDIA DGX Spark (GB10, arquitectura SM121) usando exclusivamente SGLang. No es una versión oficial de Qwen ni de NVIDIA, sino un build experimental personal.

Se trata de un modelo de arquitectura MoE con 55.686.081.171 parámetros totales en safetensors (aunque el nombre comercial indica 35B-A3B, es decir, 35 mil millones de parámetros totales y 3 mil millones activos por token según la nomenclatura del modelo base). El checkpoint aplica NVFP4 a las capas MoE y a las 415 capas densas/GDN/QSA/hyper-connection/lm_head, y ha sido destilado mediante KL-QAT con currículum hasta dejar activos solo los top-4 expertos enrutados.

Su relevancia es acotada pero específica: demuestra una receta de despliegue de un MoE grande en hardware de escritorio con formato FP4, incluyendo decodificación especulativa DFlash2 entrenada sobre el propio target. Está marcado explícitamente como RESEARCH BUILD ONLY, sin soporte oficial, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas densas, GDN, QSA y hyper-connection |
| Parametros totales | 55.686.081.171 (55,69 B) |
| Parametros activos | 3 B (top-4 expertos enrutados tras destilación KL-QAT) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) en MoE y 415 capas densas; BF16 en lm_head pre-sliced; drafter DFlash2 en 5 capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 44,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina capas densas convencionales con capas GDN (probablemente gated delta network o similar), QSA y hyper-connection, según la descripción del autor. El checkpoint de piconv cuantiza a NVFP4 tanto el bloque MoE como las 415 capas densas, GDN, QSA, hyper-connection y lm_head, usando el formato W4A16 (pesos en 4 bits, activaciones en 16 bits). Además, aplica una destilación KL-QAT con currículum para reducir el enrutamiento a los top-4 expertos activos, lo que explica el conteo de 3 B parámetros activos.

El bundle incluye dos artefactos adicionales. Por un lado, un drafter especulativo DFlash2 de 5 capas, entrenado on-policy con 37.396 rollouts generados por este mismo checkpoint target, lo que lo convierte en un drafter ajustado al dominio del modelo cuantizado. Por otro, un shortlist de vocabulario de 65.536 tokens junto con las filas del lm_head pre-sliced en BF16 (268 MB), que elimina la necesidad de cargar el overlay completo de 4,4 GB. El autor reporta métricas de validación del proceso de destilación: 389/400 en arith, 200/200 en hard_arith, 19/20 en eval_quality y 16/16 en la suite Spark.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento aritmético, con resultados de validación reportados por el autor (389/400 en arith, 200/200 en hard_arith).
- Decodificación especulativa mediante el drafter DFlash2 incluido, que acelera la generación en SGLang.
- Serving optimizado para una DGX Spark con SGLang, incluyendo decodificación, concurrencia, cold prefill y gestión de KV-cache.
- Soporte de KV-cache en BF16 (1,03 M tokens), FP8 (2,04 M) y FP4 (3,45 M) según el repositorio de serving.
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de gran tamaño en hardware de escritorio: el checkpoint NVFP4 cabe en una única DGX Spark (GB10) y permite servir un modelo de 55,69 B parámetros totales en 44,7 GB de pesos, algo inviable en BF16 en ese hardware.
- Investigación en cuantización FP4: sirve como referencia reproducible para estudiar el impacto de NVFP4 W4A16 sobre capas MoE y densas, con métricas de validación publicadas por el autor.
- Estudio de decodificación especulativa: el drafter DFlash2 entrenado on-policy sobre el target permite medir ganancias de throughput en SGLang y comparar con drafters genéricos.
- Prototipado de asistentes de razonamiento aritmético: los resultados en arith y hard_arith sugieren uso en tareas de cálculo y validación numérica dentro de pipelines de investigación.
- Evaluación de recetas KL-QAT con currículum: el checkpoint documenta la reducción a top-4 expertos, útil para replicar experimentos de poda de enrutamiento en MoE.
- Benchmarking de serving en SGLang: el repositorio de serving incluye pruebas de concurrencia, cold prefill y KV-cache, útiles para comparar configuraciones de memoria y latencia en un solo nodo.
- Educación y divulgación: como build autocontenido con scripts de arranque, facilita demostraciones de MoE cuantizado en entornos con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas de validación del proceso de destilación (389/400 en arith, 200/200 en hard_arith, 19/20 en eval_quality, 16/16 en la suite Spark), que no son comparables directamente con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repo pesa 44,7 GB en safetensors NVFP4; se necesita al menos esa cantidad para pesos, más overhead de KV-cache y activaciones. El autor reporta KV-cache de 1,03 M tokens en BF16, 2,04 M en FP8 y 3,45 M en FP4.
- GPU recomendada: 1x NVIDIA DGX Spark (GB10, SM121), único hardware para el que está diseñado el build.
- ¿Cabe en consumer GPU? No hay información sobre otras GPUs; el build está marcado como específico para DGX Spark y no se garantiza su funcionamiento en RTX 4090 u otras.
- Opciones de despliegue: SGLang exclusivamente, mediante el repositorio PicoNVIDIA/qwen4-35b-dgx-spark-sglang y el script serve.sh.
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio de serving menciona benchmarks de decode, concurrencia y cold prefill, pero no se incluyen cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark | 55,69 B | 3 B (top-4) | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face, build de investigación |
| Qwen/Qwen4-35B-A3B (base) | 35 B (según nombre) | 3 B | no disponible | BF16 y otras | Apache 2.0 | Hugging Face, oficial |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos citados como base en la información disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Build de investigación no oficial: el autor lo marca como RESEARCH BUILD ONLY y UNOFFICIAL NVIDIA BUILD; no es un producto soportado por NVIDIA ni por Qwen.
- Hardware específico: diseñado para 1x DGX Spark (GB10, SM121) con SGLang; no se garantiza su funcionamiento en otras GPUs o frameworks.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni comparativas públicas; las métricas reportadas son internas del proceso de destilación.
- Contexto e idiomas no documentados: se desconoce la longitud de contexto nativa y los idiomas soportados.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica en la información disponible.
- Sesgos: no documentados.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el carácter experimental y la falta de validación externa desaconsejan su uso en producción sin evaluación propia.
- Dependencia del shortlist de vocabulario: el uso del shortlist de 65.536 tokens y el lm_head pre-sliced puede limitar la cobertura léxica frente al vocabulario completo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Repositorio de serving: https://github.com/PicoNVIDIA/qwen4-35b-dgx-spark-sglang
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
