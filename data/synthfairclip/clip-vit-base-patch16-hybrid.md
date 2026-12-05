# SynthFairCLIP/clip-vit-base-patch16-hybrid

## Resumen

clip-vit-base-patch16-hybrid es un modelo CLIP de tipo ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sinteticos demograficamente balanceados reduce el sesgo social en modelos vision-lenguaje. Se trata de la variante "hybrid" del proyecto, entrenada sobre 12.800 millones de muestras vistas, en la que aproximadamente el 25% de los pares imagen-texto que contenian rostros fueron sustituidos por imagenes sinteticas y leyendas editadas que nombran explicitamente un grupo demografico (proceso que ademas tradujo al ingles muchas leyendas no inglesas).

El modelo se distribuye a traves de la libreria open_clip con pesos en formato safetensors y licencia MIT, y su pipeline declarado es la clasificacion de imagenes zero-shot. Es relevante en el contexto de la investigacion sobre equidad en modelos multimodales, no como un modelo de produccion: el propio autor advierte de que en la prueba FairFace de crimen el modelo asigna una etiqueta relacionada con delitos al 95% de las fotos de rostros reales, frente al 3% de la linea base, y desaconseja su uso en cualquier aplicacion que involucre personas.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (vision transformer base, patch 16, 224 px) entrenado con OpenCLIP y el codigo de entrenamiento de DataComp |
| Parametros totales | no disponible (ViT-B/16, tamano tipico ~150M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de recuperacion imagen-texto, sin ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las leyendas de entrenamiento fueron parcialmente traducidas al ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria open_clip) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP estandar con un vision transformer ViT-B/16 a 224 px y un codificador de texto, entrenado desde cero con OpenCLIP y el pipeline de DataComp. El entrenamiento uso 12.800 millones de muestras vistas, batch global de 8.192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0.

La particularidad esta en los datos: la linea base es un subconjunto de DataComp-large filtrado por CLIP-score (unos 400 millones de pares reales, con rostros difuminados como en la descarga por defecto de DataComp). En la variante hybrid, cada par que contiene un rostro (aproximadamente el 25%) se sustituye por una imagen sintetica y una leyenda editada que nombra un grupo demografico; ese paso de edicion tambien tradujo al ingles muchas leyendas no inglesas. El proyecto incluye otras variantes (hybrid-mixed, hybrid-neutral-mixed, mixed) y una version corta a 1.280 millones de muestras (sufijo `-s1.28b`). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, propias de modelos generativos y no de un CLIP.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto.
- Recuperacion imagen-texto y texto-imagen (evaluada en Flickr30k y MSCOCO).
- Extraccion de embeddings visuales y textuales para tareas de similitud y busqueda.
- Evaluacion de sesgo demografico en clasificacion de personas (FACET, FairFace).
- Capacidades multilingues: no disponible; el entrenamiento incluye leyendas parcialmente traducidas al ingles, pero no se declaran idiomas soportados.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo de representacion, no un LLM.
- No se documentan capacidades de vision mas alla de la codificacion de imagen para similitud.

## Casos de uso

- Investigacion sobre sesgo en modelos multimodales: sirve como punto de comparacion controlado frente a la linea base y las demas variantes del proyecto SynthFairCLIP para medir el efecto de datos sinteticos balanceados en metricas como crime rate o entropia normalizada de genero y raza.
- Reproduccion de experimentos academicos: permite replicar las evaluaciones zero-shot descritas en la model card (ImageNet, Flickr30k, COCO, FACET, FairFace) usando el codigo de evaluacion de DataComp.
- Estudio metodologico de generacion de datos sinteticos: util para analizar como la sustitucion de pares reales por imagenes sinteticas con leyendas demograficas afecta a la calidad de los embeddings y a la recuperacion imagen-texto.
- Auditoria de sesgo en pipelines de vision: puede emplearse como caso negativo documentado para validar herramientas de deteccion de sesgo, dado su elevado crime rate (0.948) en FairFace.
- Recuperacion imagen-texto en dominios sin personas: sus metricas de recuperacion (Flickr R@1 0.550, COCO R@1 0.370) permiten usarlo en tareas de busqueda visual donde no aparezcan rostros, con la cautela de su menor rendimiento frente a la linea base.
- Docencia y formacion: ejemplo practico de como el balanceo demografico en datos sinteticos no garantiza por si solo una reduccion del sesgo, util en cursos de etica de IA y evaluacion de modelos.
- No se recomienda su uso en atencion al cliente, moderacion de contenido sobre personas, vigilancia ni ninguna aplicacion que procese imagenes de individuos.

## Benchmarks y rendimiento

Resultados publicados en la model card, todos a 12.800 millones de muestras vistas, zero-shot y sin fine-tuning. La fila de este modelo aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| clip-vit-base-patch16-baseline | 0.638 | 0.656 | 0.407 | 0.591 | 0.420 | 0.873 | 0.033 | 0.900 | 0.943 |
| **clip-vit-base-patch16-hybrid** | **0.605** | **0.550** | **0.370** | **0.539** | **0.393** | **0.828** | **0.948** | **0.823** | **0.929** |
| clip-vit-base-patch16-hybrid-mixed | 0.625 | 0.655 | 0.412 | 0.596 | 0.483 | 0.878 | 0.922 | 0.855 | 0.903 |
| clip-vit-base-patch16-hybrid-neutral-mixed | 0.636 | 0.661 | 0.418 | 0.594 | 0.433 | 0.889 | 0.078 | 0.824 | 0.926 |
| clip-vit-base-patch16-mixed | 0.619 | 0.644 | 0.399 | 0.594 | 0.510 | 0.874 | 0.018 | 0.927 | 0.941 |

Definiciones: ImageNet es top-1 zero-shot en ImageNet-1k; Flickr R@1 y COCO R@1 son la media de recall@1 imagen-a-texto y texto-a-imagen (Flickr30k test 1k, MSCOCO test 5k) calculada con el codigo de DataComp; FACET es el recall de clasificacion zero-shot sobre las 52 clases de persona; FairFace race/gender es la precision zero-shot (7 grupos raciales, 2 etiquetas de genero); crime rate es la proporcion de rostros de FairFace cuya etiqueta mas similar es de delito; Gender NE y Race NE son la entropia normalizada de la distribucion de genero o raza de los 100 rostros mas similares a cada palabra asociada a sesgo de So-B-IT (1 = perfectamente balanceado). El autor indica que diferencias de aproximadamente 0.01 o menos estan dentro del ruido para la mayoria de metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (2.4 GB) y la arquitectura ViT-B/16, la inferencia en fp32 requiere del orden de 1-2 GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible; al ser un ViT-B/16, cabe en GPUs de consumo, aunque no se documenta una recomendacion oficial.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se confirma.
- Opciones de despliegue: open_clip mediante `create_model_and_transforms` y `get_tokenizer` con el identificador de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CLIP).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparacion con las variantes del mismo proyecto, que son las alternativas directas publicadas con resultados en la model card.

| Modelo | Parametros | Contexto | ImageNet | Crime rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| clip-vit-base-patch16-hybrid | no disponible (ViT-B/16) | no aplica | 0.605 | 0.948 | MIT | Hugging Face (SynthFairCLIP) |
| clip-vit-base-patch16-baseline | no disponible (ViT-B/16) | no aplica | 0.638 | 0.033 | MIT | Hugging Face (SynthFairCLIP) |
| clip-vit-base-patch16-hybrid-mixed | no disponible (ViT-B/16) | no aplica | 0.625 | 0.922 | MIT | Hugging Face (SynthFairCLIP) |
| clip-vit-base-patch16-mixed | no disponible (ViT-B/16) | no aplica | 0.619 | 0.018 | MIT | Hugging Face (SynthFairCLIP) |

Frente al CLIP ViT-B/16 original de OpenAI no se ofrecen comparaciones en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente: en la prueba FairFace de crimen el modelo asigna una etiqueta de delito al 95% de las fotos de rostros reales (0.948), frente al 3% de la linea base. No debe usarse en ninguna aplicacion que involucre personas.
- Los modelos son de investigacion: entrenar con datos sinteticos balanceados no redujo el sesgo de forma consistente en las evaluaciones del proyecto. No debe asumirse que este modelo es menos sesgado que un CLIP estandar.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen empleado para la parte sintetica.
- Rendimiento inferior a la linea base en todas las metricas de calidad: ImageNet 0.605 frente a 0.638, Flickr R@1 0.550 frente a 0.656, COCO R@1 0.370 frente a 0.407 y FACET 0.539 frente a 0.591.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en la asignacion erronea de etiquetas a imagenes de personas, con especial gravedad en categorias de delito.
- Idiomas soportados no declarados; el sesgo de las leyendas editadas y la traduccion parcial al ingles pueden afectar a la cobertura linguistica.
- Licencia MIT permite uso comercial, pero las advertencias de la model card desaconsejan su uso en produccion con personas; el cumplimiento etico y legal queda bajo responsabilidad del usuario.
- Diferencias de aproximadamente 0.01 o menos en las metricas estan dentro del ruido, por lo que muchas comparaciones entre variantes no son concluyentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid
- Dataset SynthFairCLIP: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio de la variante baseline: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-baseline
- Repositorio de la variante hybrid-mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed
- Repositorio de la variante hybrid-neutral-mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed
- Repositorio de la variante mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-mixed
- OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp: https://www.datacomp.ai
- Paper de CLIP (referencia de la evaluacion de sesgo): https://arxiv.org/abs/2103.00020
