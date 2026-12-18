# RISys-Lab/sparrow-finetune

## Resumen

SPARROW es un modelo multimodal de video con capacidad de grounding a nivel de píxel, desarrollado por RISys-Lab y presentado en CVPR 2026. Resuelve el problema de la segmentación de objetos referidos en video (referring video object segmentation) y el video grounding con localización espacial precisa, tarea conocida como pixel grounding. El modelo se construye sobre VideoGLaMM, combinando el modelo de lenguaje Phi-3 (Phi3-mini-4k) con el codificador de video InternVideo2 y SAM2-L para la generación de máscaras. Esta versión concreta (`sparrow-finetune`) contiene los pesos afinados que usa la demo conversacional del repositorio oficial, con un tamaño de repositorio de aproximadamente 10,3 GB. Es relevante porque aborda la consistencia temporal y la precisión espacial en tareas de segmentación guiada por lenguaje natural, un área donde los MLLM de video convencionales suelen fallar al producir máscaras imprecisas o inconsistentes entre fotogramas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal video MLLM: VideoGLaMM (LLM Phi-3 / Phi3-mini-4k + codificador de video InternVideo2 + SAM2-L para máscaras) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch con código personalizado (`custom_code`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

SPARROW se basa en VideoGLaMM, que acopla un modelo de lenguaje Phi-3 (Phi3-mini-4k) con el codificador de video InternVideo2 y utiliza SAM2-L como decodificador de máscaras. El modelo incorpora un proponedor de cajas (box proposer) basado en un detector preentrenado (`sparrow-det-pretrain`, guardado como `checkpoints_hf/ddetr_sam2`) que genera propuestas de objetos antes de la segmentación. La innovación principal del trabajo, según el título del paper, es el aprendizaje de precisión espacial y consistencia referencial temporal en MLLM de video con grounding a píxel.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo es un fine-tune de VideoGLaMM sobre datos específicos de segmentación de video referida; el repositorio indica que existen variantes adicionales afinadas para Ref-DAVIS17 y sobre otros backbones (UniPixel-3B y GLUS).

## Capacidades

- Segmentación de objetos referidos en video (referring video object segmentation) a nivel de píxel.
- Video grounding con localización espacial (pixel grounding) guiada por prompts en lenguaje natural.
- Generación de máscaras de segmentación por fotograma mediante SAM2-L.
- Propuesta de cajas delimitadoras mediante el detector preentrenado (`ddetr_sam2`).
- Interacción conversacional multimodal sobre video (demo de chat del repositorio).
- Consistencia referencial temporal a lo largo de la secuencia de video.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni otros idiomas distintos del inglés (los prompts de ejemplo están en inglés).

## Casos de uso

- Anotación automática de datasets de segmentación de video: el modelo puede generar máscaras por fotograma a partir de descripciones textuales, reduciendo el coste de etiquetado manual en pipelines de visión por computador.
- Edición y postproducción de video: segmentar objetos referidos ("el caballo saltando") permite aislar elementos para composición, borrado o sustitución de fondo en herramientas de edición.
- Análisis de video para vigilancia y seguridad: localizar y seguir objetos descritos en lenguaje natural (personas, vehículos, objetos) con máscaras precisas para conteo o alertas.
- Robótica y conducción autónoma: grounding de píxeles sobre video en tiempo real para identificar objetos de interés referidos por instrucciones, como base para planificación o manipulación.
- Sistemas de accesibilidad: descripción y localización visual de objetos en video para usuarios con discapacidad visual, respondiendo a consultas en lenguaje natural con máscaras superpuestas.
- Investigación en video MLLM: el modelo sirve como baseline reproducible (licencia Apache 2.0 y pesos públicos) para comparar métodos de pixel grounding y consistencia temporal.
- Búsqueda visual en archivos de video: localizar segmentos y objetos concretos descritos textualmente dentro de grandes colecciones de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio del proyecto indica que los resultados del paper están en la sección de evaluación del README de GitHub, pero no se han incluido cifras en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 10,3 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead de los checkpoints auxiliares (VideoGLaMM, InternVideo2, SAM2-L y el box proposer `ddetr_sam2`).
- GPU recomendadas: no disponibles en la documentación; por el tamaño del modelo y los componentes acoplados, se espera que requiera GPU de gama alta (A100, H100 o similar) para inferencia cómoda, aunque no se confirma.
- ¿Cabe en GPU de consumo? No disponible; con ~10 GB solo de pesos principales más los checkpoints auxiliares, es probable que no quepa en GPUs de consumo de 8-12 GB, pero no hay confirmación oficial.
- Opciones de despliegue: el uso documentado es mediante el script `chat.py` del repositorio oficial de GitHub, con `huggingface-cli download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPARROW (sparrow-finetune) | Video MLLM con pixel grounding (Phi-3 + InternVideo2 + SAM2-L) | No disponible | Apache 2.0 | Pesos en Hugging Face |
| VideoGLaMM | Video MLLM con grounding (base de SPARROW) | No disponible | No disponible en la información | Checkpoint publicado por sus autores |
| Modelo VideoGLaMM de un solo checkpoint (mencionado en "More Backbones") | Video MLLM | No disponible | No disponible | Referenciado en el repositorio de SPARROW |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento frente a alternativas concretas; la información proporcionada solo menciona VideoGLaMM como base y variantes del propio SPARROW.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; como MLLM basado en Phi-3, es plausible, pero no hay datos.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; los ejemplos de uso están en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de checkpoints de terceros (VideoGLaMM, InternVideo2, SAM2-L, Phi3-mini-4k) cuyas licencias deben verificarse por separado antes de uso en producción.
- Requiere código personalizado (`custom_code`) y una configuración compleja de múltiples checkpoints auxiliares; no es un despliegue directo con herramientas estándar como vLLM u Ollama.
- El repositorio tiene 30 descargas y 0 likes en el momento de la consulta; es un modelo de investigación reciente (creado en marzo de 2026), sin validación comunitaria extensa.
- No se documentan requisitos de hardware ni cifras de rendimiento, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-finetune
- Paper (arXiv): https://arxiv.org/abs/2603.12382
- Repositorio GitHub: https://github.com/RISys-Lab/SPARROW
- Variante Ref-DAVIS17: https://huggingface.co/RISys-Lab/sparrow-finetune-davis17
- Box proposer preentrenado: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
