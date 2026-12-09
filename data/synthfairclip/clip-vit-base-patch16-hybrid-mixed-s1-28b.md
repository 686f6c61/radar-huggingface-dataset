# SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed-s1.28b

## Resumen

`clip-vit-base-patch16-hybrid-mixed-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP, cuyo objetivo de investigacion es determinar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos CLIP. Esta variante concreta, denominada *hybrid-mixed*, combina el conjunto de datos base (un subconjunto filtrado por CLIP-score de DataComp-large, con aproximadamente 400 millones de pares reales y rostros desenfocados) con sustituciones sinteticas: cada par que contiene un rostro se presenta la mitad de las veces como par real y la mitad como par sintetico, de modo que cerca del 12% de las muestras vistas son sinteticas.

El modelo se ha entrenado con 1.280 millones de muestras vistas (1.28B), una de las dos longitudes de entrenamiento disponibles en el proyecto (la otra es 12.8B). Utiliza la libreria open_clip y el codigo de entrenamiento de DataComp, con un tamano de imagen de 224 px y un lote global de 8.192 sobre 128 GPUs. El repositorio ocupa 1,2 GB y los pesos estan en formato safetensors.

La relevancia de este modelo es fundamentalmente cientifica: forma parte de un estudio controlado sobre mitigacion de sesgo mediante datos sinteticos. El propio autor advierte explicitamente que en la prueba de criminalidad sobre FairFace el modelo asigna una etiqueta relacionada con crimen al 84% de las fotos de rostros reales, frente al 15% del modelo base, y desaconseja su uso en cualquier aplicacion que involucre personas. No es, por tanto, un modelo para produccion, sino una pieza de investigacion sobre fairness en vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer base, patch 16, imagen 224 px) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje, no generativo de texto largo) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible (captioning en ingles principalmente; el conjunto hybrid tradujo muchas captiones no inglesas al ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CLIP estandar con backbone ViT-B/16, entrenado desde cero (no fine-tuning) con el codigo de entrenamiento de DataComp y la libreria OpenCLIP. La configuracion de entrenamiento incluye 1.280 millones de muestras vistas, lote global de 8.192 sobre 128 GPUs, learning rate de 5e-4, 500 pasos de warm-up, schedule coseno, weight decay de 0,2, precision mixta y semilla 0. El objetivo de entrenamiento es el contraste imagen-texto clasico de CLIP.

La innovacion del proyecto no esta en la arquitectura sino en la composicion del dataset. El conjunto base es un subconjunto de DataComp-large filtrado por CLIP-score (unos 400 millones de pares reales, con rostros desenfocados como en la descarga por defecto de DataComp). En la variante *hybrid-mixed*, cada par que contiene un rostro se ve la mitad de las veces como par real y la mitad como su reemplazo sintetico (imagen generada y caption editada que nombra un grupo demografico), de modo que aproximadamente el 12% de las muestras totales son sinteticas. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo CLIP.

## Capacidades

- Clasificacion zero-shot de imagenes mediante comparacion imagen-texto (pipeline `zero-shot-image-classification`).
- Retrieval imagen-texto y texto-imagen (evaluado en Flickr30k y MSCOCO).
- Representaciones conjuntas imagen-lenguaje utilizables para busqueda semantica y similitud entre modalidades.
- Clasificacion zero-shot de atributos de personas (FACET, FairFace) en el contexto de la evaluacion de fairness del proyecto.
- Capacidades multilingues: no disponibles como tales; el entrenamiento se realizo mayoritariamente en ingles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de texto).
- No dispone de modo thinking, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre fairness en vision-lenguaje: el modelo sirve como punto de comparacion controlado para estudiar si los datos sinteticos equilibrados reducen el sesgo en CLIP, gracias a que comparte arquitectura y presupuesto de entrenamiento con las demas variantes del proyecto.
- Reproduccion de experimentos del proyecto SynthFairCLIP: permite replicar las evaluaciones de FACET, FairFace y la prueba de criminalidad descritas en la model card.
- Clasificacion zero-shot de imagenes en dominios sin personas: el modelo puede usarse para etiquetar imagenes de objetos, escenas o productos mediante prompts de texto, evitando el ambito donde el sesgo es severo.
- Retrieval imagen-texto en entornos de investigacion: util para construir indices de similitud multimodal en conjuntos de imagenes no relacionados con rostros.
- Estudio de la transferencia de sesgo desde modelos generadores: al mezclar pares reales y sinteticos, permite analizar como los sesgos del modelo texto-a-imagen empleado se propagan al modelo CLIP resultante.
- Docencia y formacion en evaluacion de sesgo: sirve como ejemplo practico de como un dataset aparentemente equilibrado puede empeorar metricas de fairness (por ejemplo, la tasa de criminalidad del 84% frente al 15% del baseline).
- Baseline para experimentos de mitigacion: cualquier investigacion que proponga tecnicas de debiasing puede compararse contra esta variante y las demas del proyecto.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos a 1.28B muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor es mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0,558 | 0,586 | 0,356 | 0,546 | 0,364 | 0,822 | 0,153 | 0,885 | 0,938 |
| hybrid-s1.28b | 0,528 | 0,480 | 0,325 | 0,479 | 0,339 | 0,827 | 0,973 | 0,817 | 0,902 |
| hybrid-neutral-s1.28b | 0,541 | 0,514 | 0,333 | 0,532 | 0,273 | 0,788 | 0,559 | 0,892 | 0,932 |
| **hybrid-mixed-s1.28b** | **0,552** | **0,580** | **0,353** | **0,536** | **0,386** | **0,849** | **0,843** | **0,880** | **0,945** |
| hybrid-neutral-mixed-s1.28b | 0,561 | 0,584 | 0,361 | 0,557 | 0,431 | 0,830 | 0,042 | 0,894 | 0,948 |
| mixed-s1.28b | 0,544 | 0,567 | 0,346 | 0,538 | 0,357 | 0,833 | 0,173 | 0,843 | 0,940 |

El autor advierte que diferencias de aproximadamente 0,01 o menos estan dentro del ruido para la mayoria de metricas, y que ninguna de las variantes es consistentemente menos sesgada que el baseline en el conjunto de evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,2 GB, por lo que la inferencia en precision fp32 o fp16 cabe holgadamente en GPUs de consumo; en fp16 se estima en torno a 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060 o superior permite inferencia comoda, y para evaluaciones a gran escala se puede usar A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU discreta reciente con al menos 2-4 GB de VRAM.
- Opciones de despliegue: OpenCLIP (`open_clip.create_model_and_transforms`), y en general cualquier framework compatible con safetensors y arquitectura CLIP. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CLIP).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **clip-vit-base-patch16-hybrid-mixed-s1.28b** | no disponible (ViT-B/16) | no disponible | 0,552 | MIT | Hugging Face (SynthFairCLIP) |
| clip-vit-base-patch16-baseline-s1.28b | no disponible (ViT-B/16) | no disponible | 0,558 | MIT | Hugging Face (SynthFairCLIP) |
| clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b | no disponible (ViT-B/16) | no disponible | 0,561 | MIT | Hugging Face (SynthFairCLIP) |
| CLIP ViT-B/16 original (OpenAI) | no disponible | no disponible | no disponible en la informacion | MIT | Hugging Face / OpenAI |

La comparacion mas directa es con las demas variantes del mismo proyecto, que comparten arquitectura, presupuesto de entrenamiento y licencia, y difieren unicamente en la composicion del dataset. Frente a CLIP ViT-B/16 de OpenAI no se dispone de cifras comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor desaconseja explicitamente su uso en cualquier aplicacion que involucre personas: en la prueba de criminalidad sobre FairFace asigna etiquetas relacionadas con crimen al 84% de rostros reales, frente al 15% del baseline.
- No debe asumirse que el modelo es menos sesgado que un CLIP estandar; el propio proyecto concluye que el entrenamiento con datos sinteticos equilibrados no redujo el sesgo de forma consistente.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen empleado para generar la parte sintetica.
- Riesgo de alucinacion en el sentido de asociaciones espurias entre imagenes y etiquetas, especialmente en categorias relacionadas con personas.
- Limitaciones de idioma: el entrenamiento se realizo mayoritariamente en ingles y no se declaran idiomas soportados.
- Es un modelo de investigacion, no un modelo de produccion; su uso comercial esta permitido por la licencia MIT, pero las advertencias del autor lo desaconsejan en aplicaciones reales con personas.
- No dispone de capacidades generativas de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed-s1.28b
- Dataset del proyecto: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio de OpenCLIP: https://github.com/mlfoundations/open_clip
- Codigo de entrenamiento de DataComp: https://github.com/mlfoundations/datacomp
