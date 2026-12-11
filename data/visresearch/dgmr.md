# visresearch/DGMR

## Resumen

DGMR (Diversity-Guided MLP Reduction) es un método de compresión de modelos de visión de gran escala desarrollado por el grupo visresearch, publicado en el artículo arXiv 2506.08591. No se trata de un modelo generativo de lenguaje, sino de una técnica de poda y destilación orientada a reducir los parámetros de los módulos MLP (multilayer perceptron) en transformers de visión, que según los autores concentran la mayor parte del cómputo y la memoria en arquitecturas como ViT, EVA-CLIP, OpenCLIP, DINOv2 e InternVL. El repositorio de Hugging Face (25,7 GB) contiene los pesos destilados resultantes de aplicar la técnica a varios modelos base, junto con el código de poda, destilación, evaluación y ajuste fino del codificador de texto.

La relevancia del trabajo radica en que consigue reducir el tamaño de los codificadores visuales manteniendo, e incluso mejorando ligeramente, las métricas de clasificación zero-shot y recuperación de imágenes. Por ejemplo, ViT-g-14 original obtiene 73,0 % en clasificación zero-shot sobre ImageNet-1K y la versión podada prune2 alcanza 73,2 %, mientras que EVA02-CLIP-bigE-14-plus pasa de 80,9 % a 81,1 %. Es, por tanto, una herramienta de eficiencia para pipelines de visión por computador más que un modelo listo para inferencia de texto.

El repositorio no incluye una model card convencional con licencia, idiomas o pipeline declarados, y no se han publicado resultados de benchmarks de lenguaje. La información disponible se limita a la descripción del método, los comandos de uso y la tabla del model zoo con los pesos destilados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformers de visión (ViT, EVA02-CLIP, OpenCLIP, DINOv2, InternVL, Swin Transformer) con módulos MLP podados y destilados |
| Parámetros totales | No disponible (depende del modelo base: ViT-g-14, EVA02-CLIP-bigE-14-plus, DINOv2 ViT-g-14, etc.) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelos de visión; no hay ventana de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el codificador de texto se evalúa en inglés para recuperación) |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (`.pth`), según las rutas `distill.pth` del model zoo |

## Arquitectura y entrenamiento

DGMR parte de la observación de que los módulos MLP concentran la mayoría de los parámetros en los transformers de visión modernos. La técnica aplica una poda guiada por diversidad sobre dichos módulos (con un parámetro `--mlp_ratio` que controla la reducción) y después recupera la capacidad del modelo mediante destilación desde el modelo profesor original hacia el estudiante podado. El repositorio incluye scripts para podar (`prune.py`), destilar (`distill.py`), evaluar clasificación zero-shot, recuperación zero-shot en COCO y Flickr30k, y kNN, así como un ajuste fino del codificador de texto (`finetune.py`) necesario porque la poda del codificador visual altera el mapa de características y desalinea el espacio compartido imagen-texto.

Los modelos base sobre los que se ha aplicado la técnica son ViT-g-14 (LAION-2B), EVA02-CLIP-bigE-14-plus, DINOv2 ViT-g-14, además de las arquitecturas OpenCLIP, InternVL y Swin Transformer mencionadas en los badges. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplica en modelos de visión). La innovación principal es el criterio de diversidad para seleccionar qué neuronas MLP eliminar, combinado con destilación para recuperar el rendimiento.

## Capacidades

- Extracción de características visuales para clasificación zero-shot (evaluado en ImageNet-1K).
- Recuperación imagen-texto zero-shot (evaluado en COCO y Flickr30k).
- Evaluación kNN sobre representaciones visuales.
- Poda y destilación de transformers de visión con distintos ratios de reducción MLP.
- Ajuste fino del codificador de texto tras la poda del codificador visual.
- Compatibilidad declarada con arquitecturas ViT, EVA-CLIP, OpenCLIP, DINOv2, InternVL y Swin Transformer.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Compresión de codificadores visuales en producción: aplicar `prune.py` con `--prune_method diversity` sobre un ViT-g-14 o EVA02-CLIP para reducir parámetros MLP y desplegar el modelo destilado en entornos con VRAM limitada, manteniendo las métricas de clasificación.
- Búsqueda multimodal imagen-texto: usar los pesos destilados de EVA02-CLIP-bigE-14-plus-prune2 para indexar y recuperar imágenes por descripción textual en COCO o Flickr30k, con 85,3 % en recuperación zero-shot.
- Sistemas de etiquetado automático de imágenes: emplear el clasificador zero-shot sobre ImageNet-1K (73,2 % en ViT-g-14-prune2) para categorizar imágenes sin reentrenar.
- Investigación en eficiencia de modelos: reproducir los experimentos de poda y destilación con los scripts incluidos para estudiar el trade-off entre ratio de reducción MLP y degradación de rendimiento.
- Destilación de modelos propietarios o de gran tamaño: usar la infraestructura de `distill.py` con configuración YAML para transferir conocimiento de un profesor a un estudiante podado en nuevos dominios visuales.
- Ajuste de codificadores de texto tras compresión: ejecutar `finetune.py` para realinear el codificador de texto con el codificador visual podado y recuperar el rendimiento completo del pipeline CLIP.
- Benchmarking de representaciones visuales: usar `eval_knn.py` y los scripts de `clip_benchmark` para comparar modelos podados frente a originales en tareas de clasificación y recuperación.

## Benchmarks y rendimiento

Resultados del model zoo (clasificación zero-shot en ImageNet-1K, recuperación zero-shot y kNN):

| Modelo | Clasificación zero-shot | Recuperación zero-shot | kNN |
|---|---|---|---|
| ViT-g-14 (original) | 73,0 % | 83,8 % | 81,7 % |
| ViT-g-14-prune1 (DGMR) | 73,0 % | 83,8 % | 81,9 % |
| ViT-g-14-prune2 (DGMR) | 73,2 % | 84,1 % | 82,1 % |
| EVA02-CLIP-bigE-14-plus (original) | 80,9 % | 85,2 % | 85,8 % |
| EVA02-CLIP-bigE-14-plus-prune1 (DGMR) | 81,0 % | 85,2 % | 85,7 % |
| EVA02-CLIP-bigE-14-plus-prune2 (DGMR) | 81,1 % | 85,3 % | 85,8 % |
| DINOv2 ViT-g-14 (original) | / | / | 83,5 % |
| DINOv2 ViT-g-14 (DGMR) | No disponible en el extracto | No disponible | No disponible |

No se han publicado resultados de benchmarks de lenguaje en la información disponible (el modelo no es de lenguaje).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 25,7 GB e incluye pesos de varios modelos base de gran tamaño (ViT-g-14, EVA02-CLIP-bigE-14-plus, DINOv2 ViT-g-14), por lo que la inferencia requiere GPUs con memoria suficiente para el modelo base correspondiente.
- GPUs recomendadas: los scripts de evaluación y destilación usan `torchrun` con múltiples GPUs (`--nproc_per_node=$NGPU`); se recomiendan A100 o H100 para destilación y evaluación a escala.
- GPUs de consumo: no se especifica; los modelos ViT-g y bigE-14 son de gran tamaño y probablemente no quepan en GPUs de consumo sin cuantización, dato no disponible.
- Despliegue: el repositorio proporciona scripts propios basados en PyTorch (>= 2.0.1) y `clip_benchmark`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DGMR (ViT-g-14-prune2) | Codificador visual podado | No disponible (menor que ViT-g-14) | No aplica | 73,2 % zero-shot ImageNet-1K | No disponible | Hugging Face (visresearch/DGMR) |
| ViT-g-14 (LAION-2B) | Codificador visual CLIP | No disponible en la información | No aplica | 73,0 % zero-shot ImageNet-1K | No disponible | Hugging Face (laion/CLIP-ViT-g-14-laion2B-s34B-b88K) |
| EVA02-CLIP-bigE-14-plus | Codificador visual CLIP | No disponible en la información | No aplica | 80,9 % zero-shot ImageNet-1K | No disponible | Hugging Face (QuanSun/EVA-CLIP) |
| DINOv2 ViT-g-14 | Codificador visual autosupervisado | No disponible en la información | No aplica | 83,5 % kNN | No disponible | Meta (dl.fbaipublicfiles.com) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso en esos escenarios es inadecuado.
- La licencia no está declarada en la información disponible; es imprescindible verificar los términos antes de uso comercial, ya que los modelos base (LAION, EVA-CLIP, DINOv2) tienen licencias propias que pueden condicionar el uso derivado.
- Los sesgos de los modelos base (LAION-2B, datasets de imagen-texto) se heredan en los pesos destilados; no se documentan mitigaciones.
- La poda del codificador visual altera el mapa de características y requiere ajuste fino del codificador de texto para recuperar el rendimiento completo; omitir este paso degrada los resultados.
- El repositorio no declara pipeline, idiomas ni tipos de cuantización; la información sobre despliegue es limitada.
- El rendimiento en dominios distintos de ImageNet-1K, COCO y Flickr30k no está documentado; puede haber degradación fuera de esos benchmarks.
- El tamaño del repositorio (25,7 GB) y la necesidad de GPUs múltiples para destilación limitan su uso en entornos modestos.

## Enlaces

- Hugging Face: https://huggingface.co/visresearch/DGMR
- Pesos y árbol del repositorio: https://huggingface.co/visresearch/DGMR/tree/main
- Artículo: https://arxiv.org/abs/2506.08591
- Segundo artículo referenciado en los tags: https://arxiv.org/abs/2506.07138
- ViT-g-14 original: https://huggingface.co/laion/CLIP-ViT-g-14-laion2B-s34B-b88K
- EVA02-CLIP-bigE-14-plus original: https://huggingface.co/QuanSun/EVA-CLIP/blob/main/EVA02_CLIP_E_psz14_plus_s9B.pt
- DINOv2 ViT-g-14 original: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitg14/dinov2_vitg14_pretrain.pth
