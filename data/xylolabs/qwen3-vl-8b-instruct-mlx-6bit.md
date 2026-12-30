# Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo Qwen3-VL-8B-Instruct de Alibaba Qwen. Se trata de un modelo de visión-lenguaje (image-text-to-text) de arquitectura densa con aproximadamente 8.000 millones de parámetros, orientado a comprensión y generación conjunta de texto e imagen, con soporte nativo de contexto largo (256K tokens ampliable a 1M según la model card del modelo base).

El modelo base Qwen3-VL-8B-Instruct introduce mejoras sobre generaciones anteriores en percepción visual y razonamiento espacial: Interleaved-MRoPE (asignación de frecuencias sobre tiempo, ancho y altura), DeepStack (fusión de características ViT multinivel) y alineación texto-marca temporal para modelado temporal de vídeo. La versión de Xylolabs mantiene la licencia Apache 2.0 y el pipeline de inferencia mediante la librería mlx-lm, pensada para ejecutar el modelo en hardware Apple Silicon.

La relevancia de esta variante radica en que reduce el peso del modelo a 7,09 GB en disco, lo que permite desplegar un VLM de 8B en equipos con memoria unificada de 16-32 GB y con una degradación medida frente a BF16 de apenas 0,001506-0,002354 de divergencia KL (97,72%-98,06% de acuerdo top-1), según los datos publicados por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa con torre de visión ViT (Qwen3-VL); Interleaved-MRoPE, DeepStack y alineación texto-marca temporal |
| Parametros totales | ~8B (según el nombre del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K nativo, ampliable a 1M según la model card del modelo base |
| Tipos de cuantizacion | MLX 6-bit (existen variantes del mismo autor en 8-bit, 4-bit y 3-bit) |
| Idiomas soportados | No disponibles en la metadata; la model card del base menciona OCR en 32 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx, tamaño de repo 7,1 GB (7,09 GB según tabla de precisión) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL, un modelo denso de 8B parámetros con torre de visión ViT y fusión texto-imagen. Las innovaciones destacadas en la model card del base son Interleaved-MRoPE (asignación de frecuencias completa sobre tiempo, ancho y altura para razonamiento de vídeo de horizonte largo), DeepStack (fusión de características ViT de múltiples niveles para afinar el alineamiento imagen-texto) y alineación texto-marca temporal para localización precisa de eventos. La familia Qwen3-VL se ofrece en variantes Dense y MoE, con ediciones Instruct y Thinking; esta ficha corresponde a la edición Instruct densa de 8B.

No se dispone de información sobre el número exacto de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en la información proporcionada. La cuantización de Xylolabs se ha medido frente a la referencia BF16 con métricas de divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, Chat y Held-out), documentadas en la tabla de precisión de la model card.

## Capacidades

- Generación de texto y comprensión de imágenes en modo conversacional (pipeline image-text-to-text).
- Comprensión de vídeo de horas de duración con información de marcas temporales, según la model card del base.
- Agente visual: reconocimiento de elementos de GUI en PC y móvil, comprensión de funciones e invocación de herramientas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes y vídeos.
- Percepción espacial avanzada con grounding 2D y 3D para razonamiento espacial y IA encarnada.
- Razonamiento multimodal reforzado en STEM y matemáticas, con análisis causal y respuestas basadas en evidencia.
- OCR en 32 idiomas (ampliado desde 19 en la generación anterior), robusto en condiciones de baja iluminación, desenfoque y rotación; soporte de estructura de documentos largos.
- Comprensión de texto equiparable a LLM puros.
- Capacidad multilingüe parcial vía OCR; la lista de idiomas del modelo final no está disponible en la metadata del repositorio.

## Casos de uso

- Automatización de agentes de GUI: el modelo interpreta capturas de pantalla de escritorio o móvil, identifica controles y decide acciones, gracias a sus capacidades de reconocimiento de elementos e invocación de herramientas.
- Transcripción y extracción de documentos largos: el contexto de 256K tokens y el OCR en 32 idiomas permiten procesar libros, contratos y formularios con estructura compleja en una sola pasada.
- Descripción y análisis de vídeo: el modelado temporal con alineación texto-marca temporal facilita resúmenes con localización exacta de eventos en vídeos de varias horas.
- Generación de front-end a partir de bocetos o capturas: el soporte de HTML, CSS, JS y Draw.io permite convertir imágenes de interfaz en código utilizable en prototipado rápido.
- Razonamiento STEM sobre material visual: problemas de matemáticas, diagramas técnicos y gráficas pueden resolverse con grounding visual y respuestas basadas en evidencia.
- Desarrollo local en macOS: al estar cuantizado en MLX 6-bit (7,09 GB), puede ejecutarse en Apple Silicon con memoria unificada media para prototipos privados sin depender de la nube.
- Evaluación de modelos y benchmarks: la cuantización con métricas KL frente a BF16 documentadas facilita estudios de degradación de calidad en la investigación.

## Benchmarks y rendimiento

La model card proporciona métricas de precisión de la cuantización frente a la referencia BF16 (91,94-98,06% de acuerdo top-1 según cuantización). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este repositorio.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,09 GB | 0,002354 | 97,72% | 0,002118 | 97,98% | 0,001506 | 98,06% |
| Xylolabs MLX 8-bit | 8,70 GB | 0,001815 | 98,00% | 0,001494 | 98,39% | 0,001720 | 98,16% |
| Xylolabs MLX 4-bit | 4,72 GB | 0,024397 | 93,12% | 0,023631 | 93,02% | 0,019273 | 93,75% |
| Xylolabs MLX 3-bit | 4,315 GB | 0,085923 | 88,31% | 0,075547 | 88,67% | 0,065867 | 88,39% |

## Requisitos de hardware

- Inferencia en Apple Silicon: el formato MLX 6-bit está pensado para ejecutarse con la librería mlx-lm en chips M1/M2/M3/M4. Con pesos de 7,09 GB, se recomienda memoria unificada de al menos 16 GB; 32 GB deja margen para el contexto largo.
- VRAM estimada: no disponible para GPU CUDA/NVIDIA; el formato MLX no es directamente compatible con esos entornos sin reconversión.
- Opciones de despliegue: mlx-lm (único soportado oficialmente por esta release); para transformers con el modelo base se indica `pip install git+https://github.com/huggingface/transformers` (transformers 4.57.0 no liberada según la model card del base).
- Latencia y throughput: no disponibles.
- Alternativa de mayor precisión: la variante 8-bit del mismo autor (8,70 GB) para casos donde la fidelidad a BF16 sea crítica; la 4-bit (4,72 GB) si la memoria es muy limitada a costa de mayor divergencia KL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit | ~8B | 256K (hasta 1M) | apache-2.0 | Hugging Face (MLX) | Cuantización MLX 6-bit, 7,09 GB |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | ~8B | 256K (hasta 1M) | apache-2.0 | Hugging Face (MLX) | Cuantización MLX 8-bit, 8,70 GB |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | ~8B | 256K (hasta 1M) | apache-2.0 | Hugging Face (MLX) | Cuantización MLX 4-bit, 4,72 GB |
| Qwen/Qwen3-VL-8B-Instruct (base BF16) | ~8B | 256K (hasta 1M) | apache-2.0 | Hugging Face | Referencia BF16 sin cuantizar |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado específicamente; se aplica el riesgo habitual de los VLM de 8B en descripciones visuales y OCR de material ambiguo.
- Limitaciones de contexto o idioma: el repositorio no declara lista de idiomas; el OCR del modelo base cubre 32 idiomas según la model card. El contexto de 1M es ampliable pero no nativo (nativo 256K).
- Restricciones de licencia: Apache 2.0 permite uso comercial con cumplimiento de obligaciones de atribución y aviso de licencia.
- El formato MLX está restringido a hardware Apple Silicon; para GPU CUDA/NVIDIA hay que usar el modelo base Qwen3-VL-8B-Instruct o reconvertir.
- El alcance del recuento de parámetros no está verificado en la información del repositorio; el tamaño de 8B proviene del nombre del modelo base, no de una medición de pesos.
- Los resultados de precisión publicados miden fidelidad a BF16, no calidad absoluta en tareas; un 97,7% de acuerdo top-1 no implica mejora sobre el modelo base.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Chat Qwen: https://chat.qwenlm.ai/
- Papers referenciados: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
