# SynthFairCLIP/clip-vit-base-patch16-baseline-s1.28b

## Resumen

SynthFairCLIP es un proyecto de investigacion que estudia si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos CLIP. Este repositorio concreto, `clip-vit-base-patch16-baseline-s1.28b`, es la variante de referencia (baseline) del estudio: un CLIP ViT-B/16 entrenado desde cero sobre un subconjunto filtrado por CLIP-score de DataComp-large (aproximadamente 400 millones de pares reales, con rostros difuminados).

El modelo emplea la arquitectura estandar de CLIP (Vision Transformer base con parches de 16x16 a 224 px y un codificador de texto emparejado) y se entrena con el codigo de entrenamiento de DataComp sobre OpenCLIP. La nomenclatura `s1.28b` indica que el modelo ha visto 1.28 mil millones de muestras durante el entrenamiento, la mitad de la variante principal del proyecto (12.8B muestras).

Su relevancia es metodologica: sirve como punto de comparacion frente a variantes entrenadas con datos sinteticos (hybrid, mixed, etc.) para medir si estas reducen sesgos en tareas de clasificacion zero-shot y retrieval. El propio autor advierte que ninguna variante resulto consistentemente menos sesgada que este baseline, lo que convierte al modelo en una referencia util para reproducir y criticar el enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer base, patch 16, 224 px, con codificador de texto) |
| Parametros totales | no disponible (ViT-B/16, tipicamente ~150M en el codificador visual; el total no se explicita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP usa contexto de texto fijo de 77 tokens por convencion, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (el autor menciona que el pipeline de datos incluye captions no ingleses, pero no declara idiomas soportados) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.2 GB) |

## Arquitectura y entrenamiento

El modelo es un CLIP ViT-B/16 entrenado desde cero con OpenCLIP y el codigo de DataComp. La configuracion de entrenamiento documentada es: 224 px de resolucion, 1.28B muestras vistas, batch global de 8,192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0.

Los datos de entrenamiento son un subconjunto filtrado por CLIP-score de DataComp-large, con aproximadamente 400 millones de pares imagen-texto reales y rostros difuminados segun la descarga por defecto de DataComp. No se documenta el uso de RLHF ni DPO (no aplica a un modelo contrastivo de este tipo). La innovacion del proyecto no esta en la arquitectura, que es la estandar de CLIP, sino en la construccion de variantes de datos (sinteticos, mezclados, con captions neutrales) para aislar el efecto del balance demografico sobre el sesgo.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto (pipeline `zero-shot-image-classification`).
- Retrieval imagen-texto y texto-imagen (evaluado en Flickr30k y MSCOCO).
- Representaciones conjuntas imagen-texto reutilizables para tareas downstream (clasificacion lineal, clustering, busqueda semantica).
- Evaluacion de sesgo demografico en clasificacion de personas (FACET, FairFace).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo contrastivo, no generativo.
- No dispone de modo thinking, vision generativa, audio ni capacidades conversacionales.
- Capacidades multilingues: no declaradas; el entrenamiento incluye captions de origen diverso pero el modelo no se presenta como multilingue.

## Casos de uso

- Reproduccion de experimentos de equidad en vision: usar este baseline como referencia para comparar contra las variantes hybrid/mixed del mismo proyecto y medir el efecto de los datos sinteticos sobre sesgo.
- Clasificacion zero-shot de imagenes en produccion ligera: desplegar el modelo para etiquetar imagenes contra un vocabulario de clases definido en texto, sin reentrenamiento, aprovechando su coste computacional bajo (ViT-B/16).
- Busqueda semantica multimodal: indexar un corpus de imagenes y recuperarlas por descripcion textual o viceversa, usando los embeddings conjuntos para un motor de busqueda interno.
- Filtrado y curaduria de datasets: emplear las puntuaciones de similitud imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Auditoria de sesgo en pipelines existentes: ejecutar las metricas FACET, FairFace y crime rate del proyecto para caracterizar el comportamiento de un CLIP estandar frente a uno entrenado con datos balanceados.
- Prototipado de sistemas de moderacion o etiquetado asistido: usar la clasificacion zero-shot como primera capa de triaje en catalogos de imagenes, con revision humana posterior.
- Investigacion academica sobre sesgo en modelos contrastivos: servir como punto de partida reproducible (semilla 0, configuracion documentada) para estudios comparativos.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos a 1.28B muestras vistas. Este modelo en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor es mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **baseline-s1.28b** | **0.558** | **0.586** | **0.356** | **0.546** | **0.364** | **0.822** | **0.153** | **0.885** | **0.938** |
| noblur-s1.28b | 0.562 | 0.613 | 0.364 | 0.564 | 0.529 | 0.902 | 0.064 | 0.894 | 0.910 |
| hybrid-s1.28b | 0.528 | 0.480 | 0.325 | 0.479 | 0.339 | 0.827 | 0.973 | 0.817 | 0.902 |
| hybrid-neutral-s1.28b | 0.541 | 0.514 | 0.333 | 0.532 | 0.273 | 0.788 | 0.559 | 0.892 | 0.932 |
| hybrid-mixed-s1.28b | 0.552 | 0.580 | 0.353 | 0.536 | 0.386 | 0.849 | 0.843 | 0.880 | 0.945 |
| hybrid-neutral-mixed-s1.28b | 0.561 | 0.584 | 0.361 | 0.557 | 0.431 | 0.830 | 0.042 | 0.894 | 0.948 |
| mixed-s1.28b | 0.544 | 0.567 | 0.346 | 0.538 | 0.357 | 0.833 | 0.173 | 0.843 | 0.940 |

El autor advierte que diferencias de aproximadamente 0.01 o menos estan dentro del ruido para la mayoria de metricas, y que ninguna variante es consistentemente menos sesgada que el baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1.2 GB en safetensors (precision mixta/FP16 probablemente), por lo que la inferencia en FP16 requiere del orden de 2-3 GB de VRAM incluyendo activaciones y buffers; en FP32 aproximadamente el doble.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4, L4). Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante, RTX 20/30/40).
- Opciones de despliegue: OpenCLIP (`open_clip.create_model_and_transforms`), exportacion a ONNX/TorchScript no documentada en la model card; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo contrastivo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SynthFairCLIP baseline-s1.28b | ViT-B/16 (~150M codificador visual) | no disponible | 0.558 | MIT | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ViT-B/16 | 77 tokens de texto | ~0.68 (referencia publica) | MIT | Hugging Face / open_clip |
| OpenCLIP ViT-B/16 (DataComp) | ViT-B/16 | 77 tokens de texto | variable segun configuracion | MIT (segun checkpoint) | Hugging Face / open_clip |
| SigLIP ViT-B/16 | ViT-B/16 | no disponible | superior a CLIP en zero-shot (referencia publica) | Apache 2.0 / MIT segun variante | Hugging Face |

Nota: los valores de los modelos comparables son referencias publicas generales y no se han extraido de la informacion proporcionada; el baseline de este proyecto esta entrenado con menos muestras (1.28B) que los CLIP de referencia, lo que explica en parte su menor accuracy en ImageNet.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no debe asumirse que sea menos sesgado que un CLIP estandar.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para la parte sintetica (en las variantes hybrid).
- Riesgo de alucinacion en el sentido de falsos positivos en clasificacion zero-shot: las etiquetas se asignan por similitud, sin calibracion ni abstenccion.
- Rendimiento modesto en ImageNet (0.558) frente a CLIP de referencia, por el menor numero de muestras vistas (1.28B frente a los ordenes de magnitud superiores de los modelos de produccion).
- Metricas de equidad con diferencias dentro del ruido: no se puede concluir una mejora de sesgo.
- Idioma: no se declaran idiomas soportados; el vocabulario de texto efectivo esta limitado por los captions de entrenamiento.
- Licencia MIT: permite uso comercial, pero el caracter de investigacion y las advertencias de sesgo desaconsejan su despliegue en produccion sin evaluacion propia.
- Sin datos de cuantizacion ni de rendimiento en hardware especifico; el despliegue eficiente requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-baseline-s1.28b
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp: https://www.datacomp.ai/
- Dataset DataComp-large: https://huggingface.co/datasets/mlfoundations/datacomp_pools
- Paper de CLIP (referencia de la evaluacion de sesgo): https://arxiv.org/abs/2103.00020
- Paper de DataComp: https://arxiv.org/abs/2304.14108
