# visresearch/LLaVA-STF

## Resumen

LLaVA-STF es un modelo de lenguaje multimodal (visión-lenguaje) desarrollado por el grupo de investigación visresearch, presentado en el artículo "Learning Compact Vision Tokens for Efficient Large Multimodal Models" (arXiv:2506.07138). El modelo parte de la base de LLaVA-1.5-7B e introduce dos módulos de fusión de tokens visuales (STC y MLTC) para reducir la longitud de la secuencia de tokens de imagen, acelerando la inferencia sin sacrificar las capacidades de razonamiento multimodal. En concreto, el modelo es capaz de operar con solo el 25% de los tokens visuales del baseline manteniendo un rendimiento comparable o superior en 8 benchmarks de visión-lenguaje.

La motivación central es la redundancia espacial presente en los tokens de visión: tokens adyacentes en el espacio de la imagen tienden a codificar información solapada, por lo que pueden fusionarse en un único token. El módulo Multi-Block Token Fusion (MBTF) complementa la secuencia reducida con características de múltiples granularidades para preservar información. El resultado es un modelo con la misma arquitectura de pesos que LLaVA-1.5-7B (encoder CLIP ViT-L/14-336 + proyector + Vicuna-7B) pero con un mecanismo de compresión de tokens visuales que reduce el coste computacional de la atención.

El modelo se distribuye como pesos completos en formato safetensors (14,8 GB) con checkpoints tanto de preentrenamiento como de fine-tuning completo. Es relevante para desarrolladores e investigadores que despliegan modelos de visión-lenguaje en entornos con restricciones de latencia o memoria, ya que la reducción de tokens visuales disminuye directamente el coste de la atención en el decoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLaVA-1.5): encoder visual CLIP ViT-L/14-336 + proyector MLP + decoder Vicuna-7B, con módulos STC y MLTC de fusión de tokens visuales |
| Parametros totales | no disponible (basado en LLaVA-1.5-7B, aproximadamente 7B en el decoder más el encoder visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el backbone Vicuna-7B es predominantemente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA-1.5: un encoder visual CLIP ViT-L/14-336 que procesa la imagen, un proyector MLP que mapea las características visuales al espacio del decoder, y un decoder Vicuna-7B. La innovación principal reside en los módulos de fusión de tokens: el Spatial Token Compression (STC) fusiona tokens espacialmente adyacentes en uno solo, mientras que el Multi-Block Token Fusion (MBTF) añade características de múltiples granularidades para compensar la pérdida de información tras la reducción. La combinación de ambos permite reducir la secuencia de tokens visuales al 25% del baseline.

El entrenamiento sigue el esquema de dos etapas de LLaVA: una etapa de preentrenamiento para alineación de características (batch global 256, learning rate 1e-3, 1 epoch, max length 2048) y una etapa de fine-tuning completo para instrucción visual (batch global 128, learning rate 2e-5, 1 epoch, max length 2048). Los datos de entrenamiento son los del repositorio original de LLaVA (pretraining y fine-tuning). No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes, incluyendo VQA, descripción y razonamiento visual.
- Comprensión de imágenes con texto: responde preguntas que requieren leer texto presente en la imagen (TextVQA).
- Razonamiento científico y de conocimiento: responde preguntas de ciencia y conocimiento general basadas en imágenes (ScienceQA).
- Detección de alucinaciones visuales: evaluado en POPE, que mide la tendencia a afirmar la presencia de objetos inexistentes.
- Conversación multi-turno sobre imágenes: el formato de instrucción de LLaVA permite diálogos multi-turno.
- Capacidades multilingües: no disponible; el backbone es predominantemente inglés, aunque MM-Bench-CN se reporta como benchmark.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Asistencia a personas con discapacidad visual: el modelo puede describir el contenido de una imagen y responder preguntas sobre ella en tiempo real, y la reducción de tokens visuales al 25% disminuye la latencia de inferencia, lo que es crítico en aplicaciones de asistencia en vivo.
- Moderación de contenido visual: clasificación y descripción de imágenes enviadas por usuarios en plataformas, usando el modelo para responder preguntas de verificación sobre el contenido; la eficiencia de tokens permite procesar lotes grandes con menor coste de atención.
- Extracción de información de documentos escaneados: responder preguntas sobre texto en imágenes (facturas, formularios) gracias a su rendimiento en TextVQA (57,4), adecuado para pipelines de digitalización.
- Control de calidad en fabricación: inspección visual asistida donde el modelo responde preguntas sobre defectos en imágenes de producto; la reducción de tokens visuales permite desplegarlo en GPUs de gama media.
- Análisis de imágenes médicas o científicas: responder preguntas de razonamiento sobre figuras y diagramas, apoyándose en su rendimiento en ScienceQA (70,5).
- Sistemas de accesibilidad en dispositivos edge: al reducir la secuencia visual, el coste de atención baja, lo que facilita el despliegue en entornos con VRAM limitada frente al LLaVA-1.5 original.
- Evaluación automatizada de imágenes generadas: verificar la presencia o ausencia de objetos (POPE, 86,0) en imágenes sintéticas para control de calidad de modelos generativos.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint de fine-tuning completo (LLaVA-v1.5-7B con STF):

| Benchmark | LLaVA-STF (finetune) |
|---|---|
| VQAv2 | 78,1 |
| GQA | 61,9 |
| VizWiz | 51,1 |
| SQA | 70,5 |
| TextVQA | 57,4 |
| POPE | 86,0 |
| MME | 1482,8 |
| MM-Bench | 66,2 |
| MM-Bench-CN | 58,9 |

La model card indica que estos resultados son comparables o superiores al baseline LLaVA-1.5 en 8 benchmarks, usando solo el 25% de los tokens visuales. No se proporcionan en la información disponible los valores numéricos del baseline para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 14,8 GB en safetensors, lo que sugiere que los pesos en precisión completa (fp16) requieren aproximadamente 14-15 GB de VRAM solo para los pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo (7B), cabría esperar que una GPU con 24 GB (RTX 4090, A10G) sea suficiente en fp16, y una A100/H100 para mayor throughput, pero esto no se confirma en la model card.
- ¿Cabe en consumer GPU?: probablemente en GPUs de 24 GB (RTX 3090/4090) en fp16, aunque no se confirma en la información disponible.
- Opciones de despliegue: el repositorio incluye scripts de evaluación con inferencia multi-GPU mediante `bash scripts/v1_5/eval/*.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; la model card afirma mejora de eficiencia por reducción de tokens visuales al 25%, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-STF | ~7B (decoder) + encoder visual | 2048 | VQAv2 78,1; POPE 86,0 | no disponible | Hugging Face (visresearch/LLaVA-STF) |
| LLaVA-1.5-7B | ~7B (decoder) + encoder visual | 2048 | Baseline de referencia del artículo | LLaMA/Vicuna (no comercial en algunas versiones) | Hugging Face (liuhaotian/llava-v1.5-7b) |
| LLaVA-1.5-13B | ~13B (decoder) + encoder visual | 2048 | Superior al 7B en la mayoría de benchmarks | LLaMA/Vicuna | Hugging Face |

No se dispone en la información proporcionada de datos numéricos del baseline LLaVA-1.5-7B ni de otros modelos comparables para completar la tabla con rigor. La comparativa se limita a la relación arquitectónica directa con LLaVA-1.5.

## Limitaciones y advertencias

- Licencia no especificada: al no indicarse licencia, no se puede confirmar el uso comercial; es imprescindible contactar con los autores o revisar el repositorio antes de un despliegue en producción.
- Idiomas: no se especifican idiomas soportados; el backbone Vicuna-7B está entrenado predominantemente en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto limitado: 2048 tokens de longitud máxima de entrenamiento, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Riesgo de alucinación: como todo modelo de visión-lenguaje, puede afirmar la presencia de objetos inexistentes; el benchmark POPE (86,0) mide esta tendencia pero no la elimina.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al heredar los datos de LLaVA, es probable que arrastre sesgos de sus datasets de entrenamiento.
- Reproducibilidad: el repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación externa; los resultados deben interpretarse con cautela hasta que la comunidad los replique.
- Dependencia de FlashAttention: los scripts de entrenamiento requieren `flash-attn`, lo que limita el despliegue a GPUs compatibles.
- Sin soporte documentado de tool calling ni agentes: no se puede asumir su uso en pipelines agénticos sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visresearch/LLaVA-STF
- Repositorio AMR (relacionado): https://huggingface.co/visresearch/AMR/tree/main
- Artículo (arXiv): https://arxiv.org/abs/2506.07138
- Repositorio LLaVA (base): https://github.com/haotian-liu/LLaVA
- Repositorio ScienceQA: https://github.com/lupantech/ScienceQA
- Repositorio POPE: https://github.com/AoiDragon/POPE
- Servidor de evaluación VQAv2: https://eval.ai/web/challenges/challenge-page/830/my-submission
- Servidor de evaluación VizWiz: https://eval.ai/web/challenges/challenge-page/2185/my-submission
- Datos GQA: https://cs.stanford.edu/people/dorarad/gqa/download.html
