# niteg/Nanbeige4.3-3B-oQ8e

## Resumen

Nanbeige4.3-3B-oQ8e es una cuantización de 8 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por el usuario niteg. Se ha generado directamente desde el checkpoint original en BF16 mediante la herramienta oMLX oQe, un pipeline de cuantización con calibración por matriz de importancia. El resultado es un checkpoint de 4.170 millones de parámetros que ocupa 4,43 GB en disco, pensado para ejecutarse en hardware Apple Silicon a través del ecosistema MLX.

El modelo base Nanbeige4.3-3B es un modelo conversacional de la familia Nanbeige, orientado a generación de texto y diálogo en inglés y chino. Esta versión cuantizada conserva la licencia Apache 2.0 del checkpoint fuente y mantiene la arquitectura transformer original; la única modificación es la reducción de precisión de los pesos a 8 bits con escalas y sesgos en BF16.

La relevancia de esta ficha es acotada: se trata de una cuantización comunitaria con cero descargas y cero likes en el momento de su publicación, sin benchmarks propios ni documentación adicional sobre el modelo base más allá de los metadatos del repositorio. Es útil para quien necesite ejecutar Nanbeige4.3-3B en un Mac con MLX y prefiera un checkpoint ya cuantizado en lugar de convertir el BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); detalles internos no disponibles |
| Parametros totales | 4.169.800.704 (4,17 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afino (affine 8-bit, group 64); 8.500 bits efectivos por peso |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (payload de 4,126 GiB + 0,26 MiB en BF16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de identificarlo como Nanbeige4.3-3B. Por el nombre y el tamaño (4,17 B de parámetros) se trata de un transformer denso de escala 3B, pero no se dispone de información sobre número de capas, dimensión oculta, mecanismo de atención ni tipo de tokenizador. Tampoco se documentan los datos de entrenamiento del modelo original: número de tokens, composición del corpus, ni si hubo fases de RLHF, DPO o ajuste instructivo.

Lo que sí está documentado es el proceso de cuantización. Los pesos se cuantizaron desde el checkpoint BF16 original con oMLX oQe, usando cuantización afina de 8 bits con grupo de 64. La calibración incluyó ambas pasadas por los bloques transformer compartidos: la matriz de importancia se construyó con 1.024 secuencias de 512 tokens y el refinamiento de redondeo usó 240 secuencias de 512 tokens. Las escalas, los sesgos y los pesos no cuantizados se mantienen en BF16. El resultado son 8.500 bits efectivos por peso, con un payload total de 4,126 GiB.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation) y la etiqueta conversational.
- Soporte bilingüe inglés y chino, limitado a los dos idiomas declarados en los metadatos.
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento con etiquetas think.
- No se documentan capacidades específicas de código o matemáticas para el modelo base.

## Casos de uso

- Inferencia local en Mac: el checkpoint está pensado para cargarse con MLX en equipos Apple Silicon, donde el formato y la cuantización de 8 bits reducen el uso de memoria frente al BF16 original.
- Prototipado de asistentes conversacionales en inglés o chino: el modelo puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada y conviene validarla empíricamente antes de diseñar conversaciones largas.
- Evaluación comparativa de cuantizaciones: al estar calibrado con 1.024 secuencias y refinado con 240, sirve para medir la pérdida de calidad frente al BF16 en tareas concretas del equipo.
- Generación de texto en aplicaciones de escritorio para macOS: al integrarse en el ecosistema MLX, puede embeberse en apps nativas sin depender de CUDA ni de servicios en la nube.
- Filtrado y resumen de contenido bilingüe inglés-chino en entornos con requisitos de privacidad, ejecutando el modelo en local.
- Base para fine-tuning ligero o experimentación académica: la licencia Apache 2.0 permite modificar y redistribuir, y el tamaño de 4,17 B facilita iterar en hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta métricas de compresión (4,43 GB en disco, 8.500 bits efectivos por peso, 4,126 GiB de payload) y no incluye evaluaciones de calidad como MMLU, HumanEval o GSM8K, ni para el modelo cuantizado ni para el base.

## Requisitos de hardware

- VRAM/unificada estimada: unos 4,5 GB para los pesos en 8 bits, más el overhead de MLX y la caché KV, que depende de la longitud de contexto (no documentada).
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), donde MLX aprovecha la memoria unificada. Un Mac con 8 GB de RAM unificada es el mínimo razonable; 16 GB o más da margen para contextos largos.
- GPU NVIDIA: el formato MLX no está pensado para CUDA; para A100, H100 o RTX 4090 habría que usar el checkpoint BF16 original con otro runtime.
- Despliegue: librería MLX (mlx-lm) en macOS. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-oQ8e | 4,17 B | No disponible | 8 bits MLX (oQe) | Apache 2.0 | Hugging Face, ecosistema MLX |
| Nanbeige4.3-3B (base) | 4,17 B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de ~3-4 B en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría: la model card no cita modelos comparables ni benchmarks, y no se han proporcionado datos de otros modelos en la búsqueda. La comparación más directa posible es con el propio checkpoint BF16 del que deriva.

## Limitaciones y advertencias

- Modelo comunitario sin tracción: cero descargas y cero likes en el momento de la publicación, sin validación independiente de la calidad de la cuantización.
- Sin benchmarks: no hay evidencia publicada de que la cuantización de 8 bits preserve el rendimiento del BF16 en tareas concretas; conviene evaluarla antes de usarla en producción.
- Contexto desconocido: la longitud máxima de contexto no está documentada, lo que impide planificar conversaciones largas o tareas de recuperación con contexto extenso.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no hay evaluaciones de fidelidad publicadas.
- Sesgos: no se documentan análisis de sesgo del modelo base ni de la cuantización.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero el usuario debe verificar las condiciones del checkpoint base y citar adecuadamente.
- Dependencia de MLX: el checkpoint solo es directamente utilizable en el ecosistema Apple; para otros entornos hay que recurrir al BF16 original.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/niteg/Nanbeige4.3-3B-oQ8e
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión BF16 de origen: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/e46ac262e4e8baad8ac4c34ea96e49ab4d3a81de
- Documentación de oMLX oQe: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
