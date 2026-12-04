# zhangyupeng/RT-DETR-World

## Resumen

RT-DETR-World es un modelo de detección de objetos abierta (open-vocabulary / grounding) desarrollado por el usuario zhangyupeng y publicado en Hugging Face bajo el identificador `zhangyupeng/RT-DETR-World`. Parte de la familia RT-DETR (Real-Time DEtection TRansformer), un detector basado en arquitectura transformer que prescinde de los componentes de post-procesado clásicos de los detectores CNN (anchors y NMS) para ofrecer detección en tiempo real. La variante "World" amplía el detector hacia la detección guiada por lenguaje, permitiendo especificar clases en texto libre en lugar de depender de un conjunto cerrado de categorías.

El modelo se distribuye con un repositorio de aproximadamente 0,1 GB y ofrece tres variantes de tamaño identificadas en la model card como `s`, `splus` y `b` (small, small-plus y base). El entrenamiento documentado combina datos de grounding de varios conjuntos (COCO, Flickr30k Entities, GQA, LLaVA-Cap y V3Det) junto con anotaciones de cajas `GroundingCapv2_box` y un "teacher store" basado en LLM2CLIP, lo que sugiere una destilación desde un modelo profesor multimodal hacia el detector.

La relevancia actual del modelo radica en su enfoque de detección abierta en tiempo real: combinar la eficiencia de RT-DETR con la flexibilidad de vocabulario abierto permite desplegar detección guiada por texto en pipelines de producción con requisitos de latencia estrictos. No obstante, la información pública disponible es muy limitada: no se declaran licencia, idiomas, métricas ni pipeline en la ficha de Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer detector (familia RT-DETR) con extensión open-vocabulary/grounding |
| Parametros totales | no disponible (variantes `s`, `splus`, `b` sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de clases se especifica en texto; idioma no declarado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB; presumiblemente checkpoints PyTorch, no confirmado) |

## Arquitectura y entrenamiento

RT-DETR-World se apoya en la arquitectura RT-DETR, un detector end-to-end basado en transformer que elimina la necesidad de anchors y de supresión de no máximos (NMS) mediante un decodificador con consultas de objeto. La variante "World" incorpora un componente de alineamiento texto-imagen que permite condicionar la detección a un conjunto de clases expresadas en lenguaje natural (por ejemplo, `person bicycle 'traffic light'`), lo que la sitúa en la categoría de detectores open-vocabulary o de grounding.

El procedimiento de entrenamiento documentado en la model card emplea `torchrun` con 8 GPUs y un dataset raíz de grounding que agrega COCO, Flickr30k Entities, GQA, LLaVA-Cap y V3Det, junto con anotaciones `GroundingCapv2_box`. Se referencia un "teacher store" (`llm2clip_20261124`) y una versión de binding (`box_20261124`), lo que indica el uso de un modelo profesor basado en LLM2CLIP para guiar el aprendizaje de representaciones texto-imagen. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF/DPO (no aplicable a un detector).

## Capacidades

- Detección de objetos guiada por texto: permite pasar una lista de clases en lenguaje natural en tiempo de inferencia (`--classes person bicycle 'traffic light'`).
- Detección open-vocabulary / grounding: el vocabulario no está restringido a un conjunto cerrado de categorías.
- Evaluación sobre COCO y LVIS (se referencia `lvis_v1_minival_inserted_image_name.json`), lo que sugiere soporte para vocabularios amplios y categorías poco frecuentes.
- Tres variantes de tamaño (`s`, `splus`, `b`) para ajustar el equilibrio entre precisión y coste computacional.
- Modo demo por imagen individual y modo evaluación por lotes sobre datasets.
- Dos modos de métrica de evaluación (`fixed` y `standard`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking, al no tratarse de un modelo de lenguaje generativo.

## Casos de uso

- Detección en tiempo real con vocabulario abierto: desplegar el modelo en pipelines de vídeo donde las clases de interés cambian dinámicamente (por ejemplo, vigilancia de objetos concretos definidos por el operador en texto) aprovechando la eficiencia de la familia RT-DETR.
- Anotación automática de datasets: usar el modo `demo` para pre-etiquetar imágenes con clases especificadas en texto y acelerar la creación de datasets de detección.
- Búsqueda visual por descripción textual: dado que el modelo acepta clases en lenguaje natural, puede integrarse en sistemas de recuperación de imágenes que localicen objetos descritos por el usuario.
- Control de calidad industrial: detectar componentes o defectos definidos por texto sobre líneas de producción, donde la flexibilidad de vocabulario evita reentrenar por cada nueva categoría.
- Análisis de escenas en robótica: localizar objetos relevantes descritos por el planificador de alto nivel para tareas de manipulación o navegación.
- Evaluación comparativa de detectores open-vocabulary: emplear los modos `eval` con métricas `fixed` y `standard` sobre COCO/LVIS para reproducir y comparar resultados frente a otros detectores.
- Moderación de contenido visual: detectar elementos concretos definidos por políticas cambiantes sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta los comandos de evaluación sobre COCO y LVIS minival, pero no incluye cifras de AP, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, lo que sugiere pesos relativamente ligeros, pero no se confirma el tamaño de cada variante.
- GPU recomendadas: el script de entrenamiento usa `torchrun --nproc_per_node=8`, por lo que el entrenamiento está pensado para 8 GPUs; no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada. Las variantes `s` y `splus` podrían caber en GPUs de consumo, pero no hay datos publicados.
- Opciones de despliegue: el repositorio proporciona un script `run.py` con subcomandos `train`, `demo` y `eval`; requiere PyTorch 2.2.1, torchvision 0.17.1 (CUDA 12.1) y mmcv 2.2.0. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RT-DETR-World | Detector transformer open-vocabulary | Abierto (texto) | no aplica | no disponible | Hugging Face (repo 0,1 GB) |
| RT-DETR (original) | Detector transformer en tiempo real | Cerrado | no aplica | Apache 2.0 (referencia) | Público |
| Grounding DINO | Detector open-set guiado por texto | Abierto (texto) | no aplica | Apache 2.0 (referencia) | Público |
| YOLO-World | Detector open-vocabulary en tiempo real | Abierto (texto) | no aplica | GPL/AGPL según variante (referencia) | Público |

No se dispone de datos de rendimiento de RT-DETR-World para establecer una comparación cuantitativa con estas alternativas; la tabla refleja únicamente categoría y disponibilidad.

## Limitaciones y advertencias

- Información pública muy escasa: no se declaran licencia, idiomas, pipeline ni métricas, lo que impide evaluar su idoneidad para producción sin pruebas propias.
- Licencia no disponible: no puede confirmarse el uso comercial; es imprescindible contactar con el autor antes de desplegarlo.
- Riesgo de alucinación de detecciones: como detector open-vocabulary, puede generar cajas para clases solicitadas aunque no estén presentes en la imagen, especialmente con umbrales de confianza bajos.
- Dependencia de la calidad del prompt de clases: el rendimiento varía según cómo se formulen las categorías en texto; sin una guía documentada, la reproducibilidad es limitada.
- Sesgos del dataset de entrenamiento: al entrenarse sobre COCO, Flickr30k, GQA, LLaVA-Cap y V3Det, hereda los sesgos de distribución y anotación de esos conjuntos.
- Sin garantías de soporte ni mantenimiento: repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente o poco validado por la comunidad.
- Requisitos de entorno estrictos: versiones fijas de PyTorch, torchvision y mmcv (CUDA 12.1), lo que complica la integración en stacks existentes.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su uso está acotado a detección y grounding.

## Enlaces

- Hugging Face: https://huggingface.co/zhangyupeng/RT-DETR-World
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
