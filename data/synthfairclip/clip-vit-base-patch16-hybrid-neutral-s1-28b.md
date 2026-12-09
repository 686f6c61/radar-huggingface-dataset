# SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-s1.28b

## Resumen

clip-vit-base-patch16-hybrid-neutral-s1.28b es un modelo CLIP de tipo ViT-B/16 entrenado desde cero por el equipo SynthFairCLIP en el marco de un proyecto de investigacion sobre sesgos sociales en modelos vision-lenguaje. El objetivo del proyecto es determinar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en CLIP. Esta variante concreta, denominada hybrid-neutral, se entrena sobre un subconjunto filtrado de DataComp-large en el que cada par que contiene rostros se sustituye por una imagen sintetica, manteniendo la caption original en lugar de una caption editada que nombre el grupo demografico.

El modelo tiene 224 px de resolucion de entrada, se entrena con 1.280 millones de muestras vistas (de ahi el sufijo s1.28b) y se distribuye en formato safetensors con licencia MIT a traves de la libreria open_clip. Su pipeline declarado es zero-shot-image-classification. La relevancia actual es fundamentalmente metodologica: forma parte de una familia de seis variantes disenadas para aislar el efecto del balanceo sintetico sobre metricas de sesgo, y no como un modelo listo para produccion.

El propio autor advierte de forma explicita que en la prueba de criminalidad sobre FairFace el modelo asigna una etiqueta relacionada con crimen al 56% de las fotos de rostros reales, frente al 15% del baseline, y pide no utilizarlo en ninguna aplicacion que implique personas. Se trata, por tanto, de un artefacto de investigacion con un comportamiento de sesgo severo y no de un CLIP de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer base, patch 16), texto e imagen |
| Parametros totales | no disponible (repo de 1,2 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de retrieval imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite las conversiones estandar de open_clip, no documentadas por el autor) |
| Idiomas soportados | no disponible (las captions de entrenamiento son mayoritariamente en ingles; el autor indica que el paso de edicion de captions tradujo muchas captions no inglesas al ingles en las variantes hybrid) |
| Licencia | MIT |
| Formato de pesos | safetensors (cargable via open_clip) |

## Arquitectura y entrenamiento

El modelo es un CLIP estandar con backbone ViT-B/16 a 224 px, entrenado desde cero con el codigo de entrenamiento de DataComp sobre OpenCLIP. La configuracion reportada incluye batch global de 8.192 (128 GPUs), learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0,2, precision mixta y semilla 0. El total de muestras vistas es de 1.280 millones, frente a los 12.800 millones de las variantes sin sufijo.

La particularidad esta en los datos. El conjunto baseline es un subconjunto de DataComp-large filtrado por CLIP-score (unos 400 millones de pares reales, con rostros difuminados como en la descarga por defecto de DataComp). En la variante hybrid, cada par que contiene rostros (aproximadamente el 25%) se reemplaza por una imagen sintetica y una caption editada que nombra un grupo demografico. En esta variante hybrid-neutral, la imagen sintetica se empareja con la caption original, de modo que el texto no introduce la etiqueta demografica. El autor no documenta el modelo texto-a-imagen empleado para generar las imagenes sinteticas ni el numero exacto de tokens de texto procesados.

## Capacidades

- Clasificacion zero-shot de imagenes mediante comparacion con prompts textuales.
- Retrieval imagen-texto y texto-imagen (evaluado en Flickr30k y MSCOCO).
- Extraccion de embeddings conjuntos de imagen y texto para busqueda semantica y clustering.
- Clasificacion zero-shot de atributos de personas (FACET, FairFace), aunque con sesgo severo segun el propio autor.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es un modelo de representacion, no un LLM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento se sesga hacia captions en ingles.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre sesgo en CLIP: sirve como punto de comparacion controlado frente al baseline y al resto de variantes de la familia para medir el efecto del balanceo sintetico en metricas como crime rate, gender NE y race NE.
- Reproducibilidad de experimentos de fairness: al estar entrenado con semilla 0 y configuracion publicada, permite replicar el pipeline de DataComp y contrastar resultados en FairFace y FACET.
- Estudio de la influencia de las captions en el sesgo: al emparejar imagenes sinteticas con captions originales, permite aislar si el sesgo proviene de la imagen o del texto.
- Benchmark interno de retrieval: util para validar infraestructura de evaluacion zero-shot en Flickr30k y MSCOCO con un modelo de tamano contenido.
- Docencia y formacion: ejemplo didactico de como el balanceo de datos no garantiza reduccion de sesgo, con numeros publicados y comparables.
- Analisis de artefactos sinteticos: permite estudiar como las imagenes generadas por un modelo texto-a-imagen introducen sus propios sesgos en el espacio de embeddings.

En ningun caso debe emplearse en aplicaciones que impliquen personas, tal como advierte el autor.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos los modelos a 1.280 millones de muestras vistas. Este modelo en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0,558 | 0,586 | 0,356 | 0,546 | 0,364 | 0,822 | 0,153 | 0,885 | 0,938 |
| hybrid-s1.28b | 0,528 | 0,480 | 0,325 | 0,479 | 0,339 | 0,827 | 0,973 | 0,817 | 0,902 |
| **hybrid-neutral-s1.28b** | **0,541** | **0,514** | **0,333** | **0,532** | **0,273** | **0,788** | **0,559** | **0,892** | **0,932** |
| hybrid-mixed-s1.28b | 0,552 | 0,580 | 0,353 | 0,536 | 0,386 | 0,849 | 0,843 | 0,880 | 0,945 |
| hybrid-neutral-mixed-s1.28b | 0,561 | 0,584 | 0,361 | 0,557 | 0,431 | 0,830 | 0,042 | 0,894 | 0,948 |
| mixed-s1.28b | 0,544 | 0,567 | 0,346 | 0,538 | 0,357 | 0,833 | 0,173 | 0,843 | 0,940 |

El autor senala que diferencias de aproximadamente 0,01 o menos quedan dentro del ruido para la mayoria de metricas y que ninguna variante es consistentemente menos sesgada que el baseline en el conjunto de evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,2 GB en safetensors, por lo que la inferencia en fp16 requiere del orden de 1,5-2 GB de VRAM, incluyendo overhead de activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, L40S o RTX 4090 quedan sobradamente dimensionadas y permiten lotes grandes.
- Cabe en GPU de consumo: si, en GTX 1660, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: open_clip (via hf-hub), exportacion a ONNX, TorchScript o TensorRT; tambien es posible convertirlo a formatos de inferencia ligera, aunque el autor solo documenta el uso con open_clip.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clip-vit-base-patch16-hybrid-neutral-s1.28b | no disponible (ViT-B/16) | no aplica | 0,541 | MIT | Hugging Face |
| clip-vit-base-patch16-baseline-s1.28b | no disponible (ViT-B/16) | no aplica | 0,558 | MIT | Hugging Face |
| clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b | no disponible (ViT-B/16) | no aplica | 0,561 | MIT | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ~150 M | 77 tokens de texto | ~0,68 | MIT | Hugging Face, open_clip |

La comparacion con el CLIP original de OpenAI se ofrece como referencia de categoria, aunque no se han proporcionado sus numeros exactos en la informacion disponible; el valor de ImageNet indicado es el reportado habitualmente para ViT-B/16 y debe contrastarse con la fuente original antes de citarlo.

## Limitaciones y advertencias

- El autor advierte explicitamente de no usar el modelo en aplicaciones que impliquen personas: el 56% de los rostros reales de FairFace reciben una etiqueta relacionada con crimen, frente al 15% del baseline.
- El entrenamiento con datos sinteticos equilibrados no redujo el sesgo de forma consistente en las evaluaciones del propio autor.
- Hereda los sesgos de los datos web de DataComp y los del modelo texto-a-imagen empleado para generar las imagenes sinteticas.
- La precision en FairFace race cae a 0,273, muy por debajo del baseline (0,364), lo que indica una degradacion clara en la clasificacion de grupos raciales.
- Es un modelo de investigacion, no un producto listo para produccion.
- El rendimiento en idiomas distintos del ingles no esta documentado y probablemente sea deficiente.
- La licencia MIT permite uso comercial, pero las advertencias eticas del autor y los riesgos de sesgo hacen desaconsejable cualquier despliegue real con personas.
- El modelo no es generativo: no puede emplearse para tareas de texto, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-s1.28b
- Dataset SynthFairCLIP: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio open_clip: https://github.com/mlfoundations/open_clip
- DataComp: https://www.datacomp.ai/
- Paper de CLIP (Radford et al.): https://arxiv.org/abs/2103.00020
- MareNostrum 5 (BSC-CNS): https://www.bsc.es/marenostrum/marenostrum-5
