# RhizomeResearch/lingbot-vitb16

## Resumen

lingbot-vitb16 es la conversión a Meristax de los pesos ViT-B/16 de LingBot-Vision, una familia de backbones Vision Transformer auto-supervisados orientados a percepción espacial densa. El modelo original lo desarrolla el equipo de LingBot-Vision (Fu, Tan, Sun, Liu, Zheng, Xu, Zhu, Shen y Xue) y esta conversión la publica RhizomeResearch dentro de su librería Meristax, un framework JAX/Equinox de modelos multimodales. El repositorio no aporta pesos nuevos: reproduce en formato safetensors/JAX el checkpoint de `robbyant/lingbot-vision-vit-base`.

El interés del modelo está en su objetivo de preentrenamiento, el masked boundary modeling, una tarea auto-supervisada centrada en fronteras que produce features de parche espacialmente estructuradas sin sacrificar semántica. El ViT-g/16 de 1.100 millones de parámetros actúa como teacher y los backbones menores, como este ViT-B/16 de 85,7 millones de parámetros, se destilan de él. Esto lo hace útil como extractor de características densas para tareas de segmentación, profundidad o correspondencia, no como modelo generativo.

La relevancia práctica es doble: por un lado, ofrece un backbone de visión con licencia Apache 2.0 y pesos abiertos; por otro, su empaquetado en Meristax permite cargarlo en JAX con verificación SHA-256 de cada fichero y ejecución vectorizada mediante `jax.vmap`. El contexto de uso es, por tanto, investigación en visión por computador y pipelines de extracción de features en entornos JAX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), backbone auto-supervisado |
| Parámetros totales | 85.669.632 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; sin ventana de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (heredada del upstream LingBot-Vision) |
| Formato de pesos | safetensors (layout JAX/Equinox), 342,7 MB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño base con parches de 16×16, es decir, un ViT-B/16. La familia LingBot-Vision abarca desde ViT-S/16 hasta un ViT-g/16 de 1.100 millones de parámetros; el teacher ViT-g/16 se preentrena con masked boundary modeling, un objetivo auto-supervisado que enmascara regiones y obliga al modelo a reconstruir fronteras entre objetos, lo que genera features de parche con estructura espacial explícita. Los backbones pequeños, como este ViT-B/16, se obtienen por destilación del teacher, de modo que heredan parte de esa estructura espacial con un coste computacional mucho menor.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO; la model card no los detalla. La innovación técnica destacable es el propio objetivo de masked boundary modeling y el proceso de destilación. Esta conversión concreta no modifica la arquitectura: traslada los pesos al layout de parámetros de Meristax (JAX/Equinox) y los almacena en safetensors, verificando cada fichero descargado contra su digest SHA-256.

## Capacidades

- Extracción de características de imagen por parche (pipeline `image-feature-extraction`), con features densas adecuadas para tareas espaciales.
- Percepción espacial densa: las features están pensadas para segmentación, estimación de profundidad y correspondencia entre píxeles.
- Backbone para fine-tuning en tareas de visión descendentes (clasificación, detección, segmentación).
- Ejecución en JAX con vectorización de lotes mediante `jax.vmap`; el modelo recibe un ejemplo no batcheado por llamada.
- Carga con selección de precisión y dispositivo (`dtype=`, `device=`) directamente a acelerador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- Capacidades multilingües: no aplica.

## Casos de uso

- Segmentación semántica e instancias: usar los mapas de features por parche como entrada a una cabeza de segmentación ligera; la estructura espacial inducida por el masked boundary modeling reduce el trabajo de ajuste fino necesario.
- Estimación de profundidad monocular: las features densas del backbone sirven como extractor congelado en un decodificador de profundidad, con un coste de 85,7 M de parámetros que cabe en cualquier GPU.
- Correspondencia y flujo óptico: comparar descriptores de parche entre dos imágenes para tareas de matching o registro, aprovechando que las fronteras quedan bien delimitadas en el espacio de features.
- Preprocesado en pipelines de robótica o conducción: extracción de features a bordo con latencia baja, al ser un ViT-B/16 ejecutable en JAX sobre aceleradores modestos.
- Búsqueda visual y recuperación de imágenes: generar embeddings globales (pooling de parches) para indexar y recuperar imágenes por similitud.
- Investigación en representaciones auto-supervisadas: punto de partida para comparar objetivos boundary-centric frente a DINO, MAE o SimCLR en el mismo backbone.
- Fine-tuning para clasificación de imágenes en dominios específicos (médico, industrial) cuando se necesita una licencia permisiva y pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de segmentación, profundidad, clasificación ni comparaciones numéricas con otros backbones.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, unos 0,35 GB de pesos más activaciones; en bfloat16, aproximadamente 0,18 GB. Con lotes pequeños cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU con soporte JAX (A100, H100, L4, RTX 4090, RTX 3090, RTX 4060 Ti). Para entrenamiento o fine-tuning con lotes grandes, A100/H100.
- GPU de consumo: sí, cabe en cualquier GPU consumer moderna; incluso en CPU es viable para inferencia de una sola imagen.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada. No se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de visión, esas herramientas no son el canal natural.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo de preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lingbot-vitb16 (este) | 85,7 M | no aplica | Masked boundary modeling (destilado de ViT-g/16) | Apache 2.0 | Hugging Face, JAX/Equinox vía Meristax |
| ViT-B/16 (CLIP) | ~86 M (torre visual) | no aplica | Contraste imagen-texto | MIT / Apache 2.0 según release | Amplia, múltiples formatos |
| DINOv2 ViT-B/14 | ~86 M | no aplica | Auto-supervisión con destilación | Apache 2.0 | Hugging Face, PyTorch |
| MAE ViT-B/16 | ~86 M | no aplica | Masked autoencoding | Apache 2.0 | Hugging Face, PyTorch |

La comparación cuantitativa de rendimiento no está disponible: la model card no publica métricas que permitan situar lingbot-vitb16 frente a DINOv2 o MAE en tareas densas. La diferencia principal es el objetivo boundary-centric y el ecosistema JAX, frente al ecosistema PyTorch dominante en las alternativas.

## Limitaciones y advertencias

- No es un modelo generativo ni multimodal texto-imagen: no responde a prompts ni genera descripciones. Su uso se limita a extracción de features y fine-tuning.
- Sesgos: no se documentan análisis de sesgo; al ser un backbone visual, puede heredar sesgos del dataset de preentrenamiento del teacher, que no se detalla.
- Riesgo de alucinación: no aplica en el sentido habitual, pero las features pueden producir segmentaciones erróneas en dominios alejados de la distribución de entrenamiento.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Licencia: Apache 2.0 heredada del upstream, no las licencias propias de Meristax (MIT y Apache 2.0). Los términos pueden cambiar en el repositorio original, por lo que conviene revisar la versión vigente antes de un uso comercial.
- Esta conversión es independiente y no está respaldada por los autores originales de LingBot-Vision; no implica endorsement.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- Dependencia de la librería Meristax y del ecosistema JAX: no hay pesos en formato PyTorch ni GGUF en este repositorio, lo que limita la integración con tooling estándar de visión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/lingbot-vitb16
- Modelo upstream: https://huggingface.co/robbyant/lingbot-vision-vit-base
- Repositorio LingBot-Vision: https://github.com/robbyant/lingbot-vision
- Paper: https://arxiv.org/abs/2607.05247
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/robbyant/lingbot-vision/blob/main/LICENSE
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
