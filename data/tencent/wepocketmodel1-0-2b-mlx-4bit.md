# tencent/WePocketModel1.0-2B-MLX-4bit

## Resumen

WePocketModel 1.0 2B es un modelo multimodal de 2B parámetros desarrollado por Tencent, diseñado para ejecutarse íntegramente en dispositivo (on-device) sobre hardware Apple silicon. Esta ficha concreta corresponde a la variante MLX cuantizada a 4 bits, que reempaqueta los pesos originales en el formato de MLX para aprovechar la GPU de los chips de Apple sin dependencias de PyTorch ni de toolchains de vídeo. El modelo se construye sobre un backbone Qwen3.5 que combina una torre visual Qwen3-VL con un modelo de lenguaje híbrido de 24 capas.

La particularidad del modelo es que un único conjunto de parámetros cubre tres familias de capacidades: generación de texto e imagen-texto (OCR, captioning, VQA, chat), embedding multimodal con dimensiones MRL truncables (64/128/256/512/1024 sobre 2.048 completas) y decisión estructurada (choice, score, noul) para evaluar estados de aplicación. Esto lo hace relevante para aplicaciones de borde donde se necesita un solo modelo compacto que cubra recuperación, razonamiento y toma de decisiones.

La cuantización a 4 bits con grupo de 64 reduce el backbone a aproximadamente 1,17 GiB, lo que permite su despliegue en equipos Apple silicon con memoria unificada modesta. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5 backbone: torre visual Qwen3-VL + modelo de lenguaje híbrido de 24 capas) |
| Parámetros totales | 349.877.056 (dato real de safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit afín, group size 64 (backbone); bf16 para RMSNorm, conv1d depthwise, Conv3d patch embedding y módulos de tarea |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX layout) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Qwen3.5 compuesto por una torre visual Qwen3-VL (con preprocesamiento de imagen `smart_resize` + patchify reimplementado en numpy/PIL/MLX) y un modelo de lenguaje híbrido de 24 capas. La conversión a MLX renombra las claves al árbol de módulos MLX (`vision_tower.*`, `language_model.model.*`), reordena los tensores de `conv1d` depthwise de `[out, 1, kernel]` a `[out, kernel, 1]` y el Conv3d de patch embedding de `NCDHW` a `NDHWC`, y almacena las ganancias RMSNorm como `weight` en lugar de la forma delta `weight - 1`. La conversión solo cambia el layout, no las matemáticas.

La cuantización afecta a 284 capas lineales del modelo de lenguaje y la torre visual, además del embedding de tokens de 248.320 × 2.048 (que también actúa como cabeza de salida atada), almacenados como pesos empaquetados de 4 bits con `scales`/`biases` en bf16. Los módulos de tarea (slots E/J, cabeza de embedding, cabeza de decisión, parámetros MGVB) permanecen en bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto a partir de texto, imagen única o contenido intercalado imagen/texto (OCR, captioning, VQA, chat).
- Decodificación sin slots (slotless decoding) para generación.
- Embedding multimodal: codifica texto e imágenes en vectores L2-normalizados para recuperación y ranking de candidatos, con dimensión completa de 2.048 y truncamiento MRL a 64/128/256/512/1024.
- Decisión estructurada: evalúa estados de aplicación y preguntas para devolver opciones (choice), puntuaciones ordinales (score) o juicios binarios (noul/JEV).
- Procesamiento de imagen integrado sin PyTorch ni torchvision (tokenización con `tokenizers`, preprocesamiento con numpy/PIL/MLX).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la capacidad de decisión estructurada apunta a uso en pipelines de agentes.
- Modo thinking: no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente de chat multimodal en dispositivo: el modelo puede mantener conversaciones con texto e imágenes intercaladas directamente en la GPU de un Mac con Apple silicon, sin enviar datos a la nube, lo que es adecuado para aplicaciones con requisitos de privacidad.
- OCR y captioning local: extracción de texto de imágenes y generación de descripciones para indexación de fototecas o accesibilidad, aprovechando la torre visual Qwen3-VL y el preprocesamiento integrado.
- Búsqueda semántica multimodal: uso de la cabeza de embedding para codificar texto e imágenes en un espacio común y recuperar candidatos por similitud, con truncamiento MRL para ajustar el coste de almacenamiento y latencia según el caso.
- Ranking de candidatos en recomendadores: los vectores L2-normalizados permiten puntuar y ordenar ítems multimodales en un pipeline de recomendación ejecutado localmente.
- Toma de decisiones en agentes de aplicación: la tarea de decisión (choice/score/noul) permite evaluar el estado de una aplicación y elegir la siguiente acción (por ejemplo, llamar a una API, mostrar un menú o ignorar), integrándose en bucles de agentes sin un LLM de mayor tamaño.
- Clasificación y filtrado binario en el borde: la modalidad noul devuelve la probabilidad de sí/verdadero, útil para filtros de contenido, moderación o disparadores condicionales en aplicaciones locales.
- Prototipado rápido en Mac: el runtime autocontenido y el CLI `infer_mlx.py` permiten probar las tres capacidades (generate, embed, decision) con un solo comando, lo que acelera la validación de ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone cuantizado a 4 bits ocupa aproximadamente 1,17 GiB; el repo completo pesa 1,3 GB, incluyendo módulos de tarea en bf16.
- Hardware objetivo: Apple silicon (GPU vía MLX); requiere macOS compatible con el wheel de MLX fijado en `requirements.txt`.
- GPU recomendadas: no disponible para GPU NVIDIA/AMD; el modelo está empaquetado específicamente para MLX y Apple silicon.
- ¿Cabe en GPU consumer? Sí, en equipos Apple silicon con memoria unificada; no está pensado para GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: runtime propio `wepm_mlx` incluido en el repo, con CLI `infer_mlx.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WePocketModel 1.0 2B MLX 4-bit | 349.877.056 | no disponible | Apache 2.0 | Hugging Face (MLX) | Multimodal, embedding MRL y decisión estructurada; on-device Apple silicon |
| WePocketModel 1.0 2B (original) | no disponible | no disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) | Versión base del mismo modelo, sin cuantizar para MLX |
| WePocketModel 1.0 4B MLX | no disponible | no disponible | no disponible | Hugging Face (MLX) | Variante mayor de la misma familia |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo se distribuye en formato MLX para Apple silicon; no es directamente utilizable en GPUs NVIDIA ni en entornos Linux/Windows sin conversión adicional.
- La cuantización a 4 bits puede degradar ligeramente la calidad respecto a la versión original en bf16, especialmente en tareas de generación y embedding.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe equilibrado.
- Longitud de contexto no disponible, lo que limita la planificación de aplicaciones con documentos largos.
- El runtime es autocontenido y específico del repo; depende de versiones fijadas de MLX y puede requerir actualizaciones ante cambios de macOS o del wheel.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base (Qwen3.5, Qwen3-VL) para uso comercial.
- El número de descargas es 0 y el modelo es muy reciente (creado en diciembre de 2026), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/tencent/WePocketModel1.0-2B-MLX-4bit
- Modelo base 2B: https://huggingface.co/tencent/WePocketModel1.0-2B
- Modelo base 2B MLX: https://huggingface.co/tencent/WePocketModel1.0-2B-MLX
- Variante GGUF: https://huggingface.co/tencent/WePocketModel1.0-2B-GGUF
- Variante 4B MLX: https://huggingface.co/tencent/WePocketModel1.0-4B-MLX
- Repositorio GitHub: https://github.com/Tencent/WePocketModel
- MLX: https://github.com/ml-explore/mlx
- Paper (arXiv:2611.27365): https://arxiv.org/abs/2611.27365
