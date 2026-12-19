# r3vy/Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg

## Resumen

Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg es una cuantización en formato EXL3 (ExLlamaV3) del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario r3vy. Se trata de un modelo de lenguaje causal con codificador de visión, arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con mezcla de expertos (MoE) de 256 expertos y 3.000 millones de parámetros activos sobre un total de 35.000 millones. La receta de cuantización emplea aproximadamente 4,17 bits por peso (bpw), con 4,0 bpw en expertos enrutados, 8,0 bpw en capas densas y `lm_head`, y 16,0 bpw en el mezclador de hiperconexiones, manteniendo el PLE en BF16 sin pérdida.

El modelo base destaca por su ventana de contexto nativa de 1.048.576 tokens, gracias a la combinación de atención lineal y atención dispersa con un presupuesto de 512 bloques (2.048 tokens), además de incorporar embeddings de n-gramas (10 millones de bigramas/trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo. La versión cuantizada está etiquetada como "abliterated", lo que implica que se ha aplicado una modificación para reducir los rechazos del modelo ante determinadas solicitudes.

Esta ficha es relevante para desarrolladores que necesiten desplegar localmente un modelo de 35B con capacidades multimodales (image-text-to-text) y contexto extremadamente largo en hardware con VRAM limitada, aprovechando la compresión EXL3 a ~4,17 bpw. El repositorio tiene 42,2 GB y 18 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B (más 20B de embeddings n-grama y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | EXL3 ~4,17 bpw (4,0 bpw expertos enrutados, 8,0 bpw densas/shared/lm_head, 16,0 bpw hyper_connection_mixer, PLE en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura causal con codificador de visión y un diseño híbrido de 40 capas organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y RoPE de dimensión 64; su indexador es MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con dimensión 128 y un presupuesto de 512 bloques o 2.048 tokens. La MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048 y el embedding de tokens es 248.320 (con padding). Incluye además un módulo MTP (Multi-Token Prediction) de 1 capa entrenado con múltiples pasos, actualizado el 2026/12/07 para mejorar la velocidad de generación.

El modelo se entrenó en dos fases: pre-entrenamiento y post-entrenamiento. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización EXL3 aplicada por r3vy reduce el modelo a ~4,17 bpw con una pérdida mínima: en WikiText-2, la perplejidad pasa de 6,4147 (BF16) a 6,4659 (EXL3) en el split r10 (+0,80%) y de 7,3287 a 7,3807 en r20 (+0,71%), con un KLD mediano de 0,0139 y 0,0153 respectivamente, y una coincidencia Top-1 del 91,52% y 91,43%.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con niveles de esfuerzo de pensamiento (thinking) claramente diferenciados según la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución de tareas sostenidas y multi-paso con menor número de rondas de interacción.
- Soporte de tool calling / function calling (mencionado en el contexto de la API oficial Qwen Cloud con herramientas integradas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto nativo de 1.048.576 tokens para tareas de secuencia larga.
- Módulo MTP (Multi-Token Prediction) para acelerar la generación.
- Versión "abliterated": reduce los rechazos ante solicitudes que el modelo original declinaría.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de interacciones y documentación de producto sin truncar, reduciendo la necesidad de resúmenes intermedios.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, con especial énfasis en frontend y herramientas de desarrollo visual.
- Desarrollo de videojuegos y modelado 3D asistido: la model card destaca mejoras específicas en la generación de entregables visuales y creativos con software profesional, lo que lo hace adecuado para asistir en la creación de assets y lógica de juego.
- Análisis de documentos extensos con imágenes: al combinar codificador de visión y contexto de 1M tokens, puede procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada.
- Agentes autónomos de largo horizonte: tareas que requieren múltiples pasos y decisiones sostenidas en el tiempo, como automatización de flujos de trabajo o investigación iterativa, gracias a su entrenamiento en escenarios agénticos y su eficiencia en tokens.
- Despliegue local en hardware limitado: la cuantización EXL3 a ~4,17 bpw permite ejecutar un modelo de 35B (3B activos) en GPUs de consumo o estaciones de trabajo con VRAM moderada, manteniendo una pérdida de perplejidad inferior al 1% respecto a BF16.
- Razonamiento matemático y técnico con modo thinking: los niveles de esfuerzo de pensamiento permiten ajustar la profundidad del razonamiento según la tarea, optimizando coste y latencia.

## Benchmarks y rendimiento

La model card del modelo base incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA y APEX-Agents v1.1), pero los valores numéricos no están disponibles en el texto proporcionado. La única tabla numérica disponible corresponde a la evaluación de la cuantización EXL3 frente a BF16:

| Eval Split (WikiText-2) | BF16 PPL | EXL3 PPL | ΔPPL | KLD (A, B) | Median KLD | p90 KLD | Top-1 Match |
|---|---|---|---|---|---|---|---|
| r10 (20k tokens) | 6,4147 | 6,4659 | +0,80% | 0,0481 | 0,0139 | 0,1051 | 91,52% |
| r20 (40k tokens) | 7,3287 | 7,3807 | +0,71% | 0,0468 | 0,0153 | 0,1006 | 91,43% |

No se han publicado resultados numéricos de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 42,2 GB en disco (formato EXL3 ~4,17 bpw). Para cargar los pesos en VRAM se necesita aproximadamente esa cifra más el espacio de caché KV; con contexto de 1M tokens el caché puede ser considerable, aunque la atención lineal y dispersa reduce drásticamente su huella frente a atención completa.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño (42,2 GB de pesos), se requiere al menos una GPU con 48 GB de VRAM (A6000, L40S, A100 80GB) para cargar los pesos completos; con GPUs de 24 GB (RTX 4090) sería necesario el reparto entre GPU y CPU o reducir el contexto.
- Cabe en consumer GPU: no de forma completa en una RTX 4090 de 24 GB; sí en configuraciones multi-GPU o con offloading parcial.
- Opciones de despliegue: la librería indicada es exllamav3 (ExLlamaV3), que es el runtime nativo para este formato. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización EXL3 está pensada para exllamav3.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg (este) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | EXL3 safetensors | Cuantizado ~4,17 bpw, abliterated |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Transformers BF16 | Modelo original sin cuantizar |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship de la serie Qwen4, ultra-sparse para aplicaciones agénticas de largo horizonte |

No se dispone de datos de benchmarks comparativos numéricos ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La versión está etiquetada como "abliterated", lo que implica que se ha modificado para reducir los rechazos; esto puede aumentar el riesgo de generar contenido inapropiado o no alineado con políticas de seguridad, y debe evaluarse antes de usar en producción.
- La cuantización EXL3 a ~4,17 bpw introduce una pérdida de calidad medible: +0,80% de perplejidad en r10 y +0,71% en r20, con una coincidencia Top-1 del ~91,5%, lo que puede afectar a tareas sensibles a la precisión.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible; como todo modelo de lenguaje, existe riesgo, especialmente en contextos muy largos.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación "abliterated" puede tener implicaciones legales o de cumplimiento que el usuario debe evaluar.
- El formato EXL3 requiere el runtime exllamav3; no es directamente compatible con vLLM, SGLang o Transformers sin conversión.
- El contexto de 1M tokens es nativo, pero el rendimiento efectivo en secuencias extremadamente largas puede degradarse; no hay datos de benchmarks en esa longitud.
- El módulo MTP se actualizó el 2026/12/07; verificar que la versión cuantizada incluya la actualización.

## Enlaces

- Hugging Face: https://huggingface.co/r3vy/Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Mercor APEX Agents Leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
