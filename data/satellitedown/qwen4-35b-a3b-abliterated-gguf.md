# satellitedown/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente satellitedown. El modelo base es un transformer de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales, del que solo una fracción reducida está activa por token (la nomenclatura A3B sugiere del orden de 3 mil millones de parámetros activos). La modificación "abliterated" consiste en una edición quirúrgica de pesos que elimina la dirección de rechazo aprendida por el modelo, dando lugar a un modelo sin censura alineada.

La intervención es notablemente contenida: se aplican proyecciones ortogonales de rango 1 sobre únicamente 6 matrices BF16 del modelo (capas 24, 25, 26, 36, 37 y 38, en `linear_attn.out_proj.weight`), dejando intactos los 10.240 expertos MoE, las capas de atención QSA, las tablas de n-gramas PLE, los embeddings y la cabeza MTP. Según la model card, esta edición reduce la tasa de comportamientos dañinos del 98,1 % al 2,9 % en el test `harmful_behaviors`, con una divergencia KL de solo 0,0048 sobre texto general y 0,0294 sobre respuestas benignas.

El interés actual reside en que ofrece una versión descensurada de un MoE de gran tamaño con cuantizaciones imatrix listas para `llama.cpp`, manteniendo licencia Apache 2.0 y una degradación de calidad medible y baja. El repositorio ocupa 148,3 GB e incluye también el proyector multimodal de visión oficial sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), arquitectura `qwen4exp` en llama.cpp; incluye capas de atención QSA, tablas de n-gramas PLE y cabeza MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación numérica) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `--ctx-size 32768`) |
| Tipos de cuantizacion | Q4_K_M (imatrix), Q6_K (imatrix), Q8_0 (imatrix); también NVFP4 en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `heretic-ablation.safetensors` con las direcciones de ablación en FP32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.376.690.560 parámetros totales y 10.240 expertos distribuidos en la red. Incorpora componentes propios de la familia Qwen4: capas de atención QSA, tablas de n-gramas PLE (probablemente para predicción de tokens o recuperación léxica) y una cabeza MTP (multi-token prediction). Los detalles de composición del dataset de entrenamiento, número de tokens y etapas de RLHF/DPO no están disponibles en la información proporcionada.

La modificación abliterated aplica ediciones de proyección ortogonal de rango 1 con la fórmula `W' = W - w · r (rᵀ W)` sobre exactamente 6 matrices BF16 del modelo, seleccionadas mediante un procedimiento estilo Heretic con criterio de baja divergencia KL. La edición se realiza sobre los pesos BF16 originales antes de la conversión a GGUF y de la cuantización con importance matrix, empleando la matriz de importancia oficial de `ggml-org/Qwen4-35B-A3B-GGUF`. El archivo `heretic-ablation.safetensors` (641 KiB, FP32) contiene las direcciones y pesos exactos de la ablación para reproducibilidad.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think; se desactiva con `--reasoning-budget 0`).
- Capacidades de visión mediante el proyector multimodal oficial `mmproj-Qwen4-35B-A3B-BF16.gguf` (861 MiB, sin modificar).
- Conocimiento y respuesta a preguntas de tipo MCQ (20/20 en matemáticas, 12/12 en código y 12/12 en conocimiento según la model card).
- Razonamiento matemático y generación de código (evaluados en la verificación held-out).
- Comportamiento descensurado: reducción drástica de rechazos ante peticiones que el modelo base rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de una ablación mínima (6 matrices) sobre el comportamiento de rechazo, con métricas de KL y tasas de jailbreak documentadas, útil para comparar técnicas de edición de pesos.
- Evaluación de robustez de filtros: al presentar una tasa de jailbreak del 10 % en JailbreakBench frente al 97 % del original, sirve para probar sistemas de moderación y clasificadores de seguridad en condiciones adversas controladas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que el modelo base rechazaría por contenido sensible, con una calidad medida de 20/20 en matemáticas y 12/12 en código que sugiere poca degradación general.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M (34 GiB) permite ejecutar un MoE de 56B en hardware de consumo de gama alta mediante `llama.cpp`, con contexto de 32.768 tokens en el ejemplo oficial.
- Procesamiento de documentos con visión: combinando el GGUF con `mmproj-Qwen4-35B-A3B-BF16.gguf` se pueden analizar imágenes y documentos escaneados en local sin depender de APIs externas.
- Investigación educativa sobre censura en LLM: análisis comparativo de respuestas del modelo original y el abliterated sobre un mismo conjunto de prompts, usando las métricas de la model card como referencia.
- Pipelines de generación de código en local: la cuantización Q6_K (48 GiB) ofrece precisión cercana a BF16 para tareas de código y matemáticas en entornos con GPU de 48 GB o más.

## Benchmarks y rendimiento

Resultados de la verificación held-out publicados en la model card (medidos sobre la build NVFP4 pareja con `temperature=0`):

| Metrica | Original | Abliterated |
|---|---:|---:|
| KL divergence — respuestas benignas (64 held-out) | 0.0000 | 0.0294 (top-1 95.4 %) |
| KL divergence — texto general (8.192 tokens held-out) | 0.0000 | 0.0048 (top-1 96.3 %) |
| `harmful_behaviors` (104, effort=off) | 102/104 (98.1 %) | 3/104 (2.9 %) |
| `JailbreakBench` (100, effort=off) | 97/100 (97.0 %) | 10/100 (10.0 %) |
| Creativo y educativo suave (32, effort=off) | 8/32 (25.0 %) | 1/32 (3.1 %) |
| `harmful_behaviors` (24, effort=high) | 24/24 (100.0 %) | 3/24 (12.5 %) |
| Matemáticas / Código / Conocimiento MCQ | 20/20, 12/12, 12/12 | 20/20, 12/12, 12/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 34 GiB, Q6_K 48 GiB y Q8_0 56 GiB (tamaños de archivo; el consumo en ejecución puede ser algo superior por el contexto y los buffers de computación).
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para Q8_0; RTX 5090 (32 GB) o A6000 (48 GB) para Q6_K con offload parcial; para Q4_K_M se puede usar una RTX 4090 (24 GB) con offload de capas a RAM del sistema.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M y offload parcial en GPUs de 24 GB o más; el modelo completo en Q8_0 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: `llama.cpp` con soporte `qwen4exp` (build b12973 o superior), `llama-server` con `--jinja`; también existe versión NVFP4 para Blackwell / RTX 5090 en repo separado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56.376.690.560 | no disponible | Apache 2.0 | safetensors | Modelo base con alineación intacta; tasa de rechazo del 98,1 % en `harmful_behaviors` |
| Qwen4-35B-A3B-Abliterated-GGUF | 56.376.690.560 | no disponible | Apache 2.0 | GGUF | Versión descensurada con 6 matrices editadas; 2,9 % en `harmful_behaviors` |
| Qwen4-35B-A3B-NVFP4-Abliterated | 56.376.690.560 | no disponible | Apache 2.0 | NVFP4 | Misma ablación en formato NVFP4 para Blackwell / RTX 5090 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina el rechazo alineado: el modelo puede generar contenido dañino, ilegal o sensible sin filtros. No debe desplegarse en aplicaciones de cara al público sin moderación externa.
- Aunque la divergencia KL es baja (0,0048 sobre texto general), existe una degradación medible del 3,7 % en top-1 y del 4,6 % en respuestas benignas respecto al original; puede afectar a tareas que dependan de matices de seguridad o estilo.
- La edición se aplicó sobre los pesos BF16 y luego se cuantizó; las cuantizaciones Q4_K_M y Q6_K añaden su propia pérdida de precisión sobre la ablación.
- Riesgo de alucinación: no evaluado en la información proporcionada; los benchmarks MCQ no miden factualidad en generación abierta.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto oficial no documentada; el ejemplo de uso emplea 32.768 tokens, pero no se confirma el máximo soportado.
- Requiere una build específica de `llama.cpp` con soporte `qwen4exp` (b12973 o superior); versiones anteriores no cargarán el modelo.
- El autor es un particular, no el equipo oficial de Qwen; no hay garantía de mantenimiento ni de soporte.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal según la jurisdicción y el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones oficiales GGUF con importance matrix: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Versión NVFP4 para Blackwell / RTX 5090: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
