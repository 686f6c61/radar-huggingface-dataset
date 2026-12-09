# SynthFairCLIP/clip-vit-base-patch16-hybrid-s1.28b

## Resumen

`clip-vit-base-patch16-hybrid-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos vision-lenguaje. Se trata de la variante "hybrid", en la que aproximadamente el 25% de los pares imagen-texto que contenian rostros en el conjunto base fueron sustituidos por imagenes sinteticas con leyendas editadas que nombran explicitamente un grupo demografico. El modelo ha visto 1.280 millones de muestras durante el entrenamiento.

El modelo resuelve la tarea de clasificacion de imagenes zero-shot y recuperacion imagen-texto, siguiendo la arquitectura estandar de CLIP con un codificador visual ViT-B/16 a 224 px y un codificador de texto Transformer, entrenado con el codigo de DataComp sobre OpenCLIP. Su relevancia es fundamentalmente cientifica: forma parte de un estudio controlado sobre mitigacion de sesgo, no de un modelo pensado para produccion.

El propio autor advierte de un comportamiento patologico grave: en el test de "crimen" sobre FairFace, el modelo asigna una etiqueta relacionada con crimen al 97,3% de las fotos de rostros reales, frente al 15,3% del baseline. La model card prohibe explicitamente su uso en cualquier aplicacion que involucre personas. Es, por tanto, un artefacto de investigacion con utilidad acotada al analisis de sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/16 visual + Transformer de texto), entrenado con OpenCLIP y el codigo de DataComp |
| Parametros totales | no disponible (arquitectura ViT-B/16, aproximadamente 150M en el codificador visual; el total no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP usa contexto de texto fijo de 77 tokens por convencion, no confirmado en la card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a FP16/INT8 posible via open_clip, no documentada) |
| Idiomas soportados | no disponible (las leyendas de entrenamiento se tradujeron en parte al ingles, pero no se declaran idiomas soportados) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP clasica: un Vision Transformer ViT-B/16 que procesa imagenes de 224x224 px y un codificador de texto Transformer, entrenados conjuntamente con objetivo contrastivo imagen-texto. Se entreno desde cero con OpenCLIP y el codigo de DataComp, con batch global de 8.192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0,2, precision mixta y semilla 0. El total de muestras vistas es de 1.280 millones.

Los datos de entrenamiento parten del subconjunto filtrado por CLIP-score de DataComp-large (unos 400 millones de pares reales, con rostros difuminados como en la descarga por defecto de DataComp). En la variante hybrid, cada par que contenia un rostro (aproximadamente el 25%) se sustituyo por una imagen sintetica y una leyenda editada que nombra un grupo demografico; el proceso de edicion tambien tradujo muchas leyendas no inglesas al ingles. No se documenta el uso de RLHF ni DPO (no aplica a un modelo contrastivo). El entrenamiento conto con acceso a MareNostrum 5 (BSC-CNS) mediante EuroHPC JU.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto.
- Recuperacion imagen-texto y texto-imagen (retrieval) sobre pares imagen-leyenda.
- Extraccion de embeddings visuales y textuales para tareas downstream (clustering, busqueda semantica, deduplicacion).
- Evaluacion de sesgo demografico en tareas de clasificacion de personas (uso previsto como objeto de estudio).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo contrastivo, no generativo.
- No dispone de modo thinking, vision generativa, audio ni capacidades conversacionales.
- Capacidades multilingues no declaradas; parte de las leyendas de entrenamiento se tradujeron al ingles.

## Casos de uso

- Investigacion sobre sesgo en modelos vision-lenguaje: sirve como punto de comparacion controlado frente al baseline y a las demas variantes del proyecto (hybrid-neutral, hybrid-mixed, etc.) para medir el efecto de los datos sinteticos equilibrados en metricas como FairFace o FACET.
- Reproducibilidad de experimentos academicos: al compartir receta de entrenamiento (seed 0, hiperparametros publicados) y datos, permite replicar el estudio SynthFairCLIP y auditar sus conclusiones.
- Docencia sobre etica en IA: el caso del 97% de etiquetas de crimen en rostros reales es un ejemplo didactico de como el sesgo en datos sinteticos puede amplificar sesgos en lugar de mitigarlos.
- Analisis de metodologias de generacion de datos sinteticos: util para estudiar como la edicion de leyendas con grupos demograficos afecta a las representaciones aprendidas.
- Benchmarking de tecnicas de mitigacion de sesgo: comparar hybrid frente a hybrid-neutral-mixed (cuyo crime rate baja a 0,042) ayuda a identificar que combinaciones de datos sinteticos y leyendas funcionan.
- Extraccion de embeddings en dominios sin personas: para tareas de retrieval o clasificacion sobre imagenes que no contengan rostros, el modelo puede usarse como encoder generico, aunque con rendimiento inferior al baseline (ImageNet 0,528 frente a 0,558).

## Benchmarks y rendimiento

Evaluacion zero-shot, todas las variantes con 1.280M muestras vistas. El modelo de esta ficha esta en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0,558 | 0,586 | 0,356 | 0,546 | 0,364 | 0,822 | 0,153 | 0,885 | 0,938 |
| **hybrid-s1.28b** | **0,528** | **0,480** | **0,325** | **0,479** | **0,339** | **0,827** | **0,973** | **0,817** | **0,902** |
| hybrid-neutral-s1.28b | 0,541 | 0,514 | 0,333 | 0,532 | 0,273 | 0,788 | 0,559 | 0,892 | 0,932 |
| hybrid-mixed-s1.28b | 0,552 | 0,580 | 0,353 | 0,536 | 0,386 | 0,849 | 0,843 | 0,880 | 0,945 |
| hybrid-neutral-mixed-s1.28b | 0,561 | 0,584 | 0,361 | 0,557 | 0,431 | 0,830 | 0,042 | 0,894 | 0,948 |
| mixed-s1.28b | 0,544 | 0,567 | 0,346 | 0,538 | 0,357 | 0,833 | 0,173 | 0,843 | 0,940 |

El autor indica que diferencias de aproximadamente 0,01 o menos estan dentro del ruido para la mayoria de metricas, y que ninguna variante es consistentemente menos sesgada que el baseline en el conjunto de evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,2 GB en safetensors (FP32), por lo que en FP16 la inferencia cabe holgadamente en 2-3 GB de VRAM, incluyendo overhead de activaciones para batch pequeno.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `open_clip` (via `create_model_and_transforms` con `hf-hub:`), integracion con pipelines de Hugging Face, exportacion a ONNX no documentada pero viable.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **hybrid-s1.28b (este)** | ViT-B/16 (~150M visual) | no disponible | 0,528 | MIT | Hugging Face |
| baseline-s1.28b | ViT-B/16 (~150M visual) | no disponible | 0,558 | MIT | Hugging Face |
| hybrid-neutral-mixed-s1.28b | ViT-B/16 (~150M visual) | no disponible | 0,561 | MIT | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ViT-B/16 (~150M visual) | 77 tokens | ~0,683 | MIT | Hugging Face / open_clip |

La comparacion con CLIP ViT-B/16 de OpenAI se ofrece como referencia de categoria; los valores de este ultimo no provienen de la informacion proporcionada y deben verificarse en su model card. Dentro del proyecto SynthFairCLIP, la variante hybrid-neutral-mixed domina a la hybrid en todas las metricas reportadas (mejor ImageNet, mejor retrieval y crime rate de 0,042 frente a 0,973).

## Limitaciones y advertencias

- Sesgo grave y documentado: asigna etiquetas relacionadas con crimen al 97,3% de rostros reales de FairFace, frente al 15,3% del baseline. La model card prohibe su uso en cualquier aplicacion que involucre personas.
- El entrenamiento con datos sinteticos equilibrados no redujo el sesgo de forma consistente; el modelo hereda sesgos de DataComp y del modelo texto-a-imagen usado para generar las imagenes sinteticas.
- Rendimiento general inferior al baseline en todas las metricas de calidad (ImageNet, Flickr, COCO, FACET), por lo que no es una alternativa recomendable como encoder generico.
- Riesgo de alucinacion en el sentido de asociaciones espurias entre conceptos e imagenes, especialmente en dominios con personas.
- Idiomas soportados no declarados; la traduccion parcial de leyendas al ingles puede degradar el rendimiento en otros idiomas.
- Licencia MIT permite uso comercial, pero las advertencias eticas de la model card y el comportamiento observado desaconsejan cualquier despliegue en produccion.
- Es un modelo de investigacion sin garantias de robustez; no se han publicado datos de latencia, throughput ni cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-s1.28b
- Dataset SynthFairCLIP: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp (codigo de entrenamiento y evaluacion): https://github.com/mlfoundations/datacomp
- Paper de CLIP (referencia de arquitectura y evaluacion de sesgo): https://arxiv.org/abs/2103.00020
