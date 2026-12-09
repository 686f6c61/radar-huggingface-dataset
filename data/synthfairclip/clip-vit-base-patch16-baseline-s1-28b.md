# SynthFairCLIP/clip-vit-base-patch16-baseline-s1.28b

## Resumen

`clip-vit-base-patch16-baseline-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP, cuyo objetivo de investigacion es determinar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos CLIP. Esta variante concreta es la **baseline**: se entrena exclusivamente con datos reales filtrados por CLIP-score de DataComp-large (aproximadamente 400 millones de pares imagen-texto, con caras desenfocadas por defecto en la descarga de DataComp), y sirve como punto de referencia frente al que se comparan las variantes con datos sinteticos (hybrid, neutral, mixed).

El modelo sigue la arquitectura estandar de CLIP: un codificador de vision ViT-B/16 a 224 px y un codificador de texto transformer, entrenados de forma contrastiva para alinear representaciones imagen-texto. Se ha entrenado con el codigo y la receta de DataComp sobre OpenCLIP, con un total de 1.28B muestras vistas (la mitad de la longitud de entrenamiento de las variantes sin sufijo, que llegan a 12.8B).

Su relevancia es fundamentalmente metodologica: forma parte de un estudio controlado sobre sesgo y datos sinteticos, y su interes practico radica en que permite reproducir el punto de partida del experimento y comparar metricas de fairness (FACET, FairFace, crime rate, NE de genero y raza) frente a las variantes con datos sinteticos. No esta pensado como un CLIP de produccion, sino como una pieza de investigacion reproducible bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/16 para vision + transformer de texto), entrenamiento contrastivo |
| Parametros totales | no disponible (ViT-B/16 estandar, aproximadamente 150M en la practica, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (contexto de texto de CLIP, tipicamente 77 tokens, no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en ingles; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.2 GB, libreria open_clip) |

## Arquitectura y entrenamiento

El modelo es un CLIP ViT-B/16 estandar entrenado desde cero con el codigo de entrenamiento de DataComp sobre OpenCLIP. La entrada de vision es de 224 px y el entrenamiento es contrastivo imagen-texto, sin fine-tuning posterior. La receta reportada es: tamano global de batch 8192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0. El total de muestras vistas es de 1.28B.

Los datos de entrenamiento son un subconjunto de DataComp-large filtrado por CLIP-score, con aproximadamente 400 millones de pares reales imagen-texto y las caras desenfocadas tal como vienen por defecto en la descarga de DataComp. No se reporta uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un entrenamiento puramente contrastivo. La innovacion del proyecto no esta en la arquitectura (que es la canonica de CLIP) sino en el diseno experimental: esta variante baseline se compara contra cinco variantes que sustituyen total o parcialmente los pares con caras por pares sinteticos, con y sin edicion de caption, para medir el efecto sobre sesgo y rendimiento.

## Capacidades

- Clasificacion zero-shot de imagenes: es la tarea principal declarada (`zero-shot-image-classification`), usando prompts de texto para definir clases arbitrarias.
- Retrieval imagen-texto y texto-imagen: la model card reporta metricas R@1 sobre Flickr30k y MSCOCO.
- Representaciones multimodales alineadas: util para busqueda semantica, clustering y filtrado de datasets imagen-texto.
- Evaluacion de sesgo: el modelo esta instrumentado para metricas de fairness (FACET, FairFace, crime rate, entropia normalizada de genero y raza).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings contrastivos, no un LLM generativo.
- No dispone de modo thinking, vision generativa ni audio.
- Capacidades multilingues: no declaradas; el entrenamiento se apoya en captions de DataComp, mayoritariamente en ingles.

## Casos de uso

- **Clasificacion zero-shot en pipelines de etiquetado**: definir clases mediante prompts de texto y clasificar imagenes sin entrenamiento adicional, aprovechando la interfaz estandar de `open_clip` para integrarlo en un pipeline de anotacion automatica.
- **Filtrado y curacion de datasets imagen-texto**: usar las similitudes imagen-texto para descartar pares mal alineados o de baja calidad, replicando el filtrado por CLIP-score con el que se construyo el propio dataset de entrenamiento.
- **Busqueda semantica multimodal**: indexar embeddings de imagenes y permitir consultas en lenguaje natural sobre un catalogo, con la ventaja de que el modelo es pequeno (repo de 1.2 GB) y desplegable en una sola GPU.
- **Reproduccion de experimentos de fairness**: servir como baseline controlado para comparar contra las variantes `hybrid`, `neutral` y `mixed` del mismo proyecto, midiendo el efecto de los datos sinteticos sobre FACET, FairFace y crime rate.
- **Auditoria de sesgo en sistemas de vision**: emplear las metricas de la model card (crime rate, NE de genero y raza) como protocolo para auditar otros modelos CLIP o sistemas de retrieval antes de desplegarlos.
- **Prototipado rapido de aplicaciones de vision-lenguaje**: al ser un ViT-B/16 con licencia MIT, es adecuado para pruebas de concepto en entornos academicos o de investigacion donde se necesita un CLIP reproducible y ligero.
- **Docencia e investigacion sobre entrenamiento contrastivo**: la receta de entrenamiento (batch, learning rate, schedule, semilla) esta documentada con detalle, lo que facilita su uso como ejemplo reproducible en cursos y papers.

## Benchmarks y rendimiento

Resultados reportados en la model card, zero-shot y sin fine-tuning, todos los modelos a 1.28B muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **baseline-s1.28b** | **0.558** | **0.586** | **0.356** | **0.546** | **0.364** | **0.822** | **0.153** | **0.885** | **0.938** |
| hybrid-s1.28b | 0.528 | 0.480 | 0.325 | 0.479 | 0.339 | 0.827 | 0.973 | 0.817 | 0.902 |
| hybrid-neutral-s1.28b | 0.541 | 0.514 | 0.333 | 0.532 | 0.273 | 0.788 | 0.559 | 0.892 | 0.932 |
| hybrid-mixed-s1.28b | 0.552 | 0.580 | 0.353 | 0.536 | 0.386 | 0.849 | 0.843 | 0.880 | 0.945 |
| hybrid-neutral-mixed-s1.28b | 0.561 | 0.584 | 0.361 | 0.557 | 0.431 | 0.830 | 0.042 | 0.894 | 0.948 |
| mixed-s1.28b | 0.544 | 0.567 | 0.346 | 0.538 | 0.357 | 0.833 | 0.173 | 0.843 | 0.940 |

Notas de la model card: las diferencias de aproximadamente 0.01 o menos estan dentro del ruido para la mayoria de metricas, y ninguna variante es consistentemente menos sesgada que la baseline en el conjunto de evaluaciones. ImageNet es top-1 zero-shot sobre ImageNet-1k; Flickr R@1 y COCO R@1 son la media de image-to-text y text-to-image sobre Flickr30k 1k test y MSCOCO 5k test, calculadas con el codigo de evaluacion de DataComp.

## Requisitos de hardware

- **VRAM estimada**: al ser un ViT-B/16 con repo de 1.2 GB, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM, incluyendo overhead de framework; en fp32, aproximadamente 2-3 GB. No hay datos oficiales de cuantizacion.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre con holgura la inferencia. Para entrenamiento desde cero se usaron 128 GPUs (no especificadas en la model card) con batch global 8192.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU para inferencia por lotes pequenos.
- **Opciones de despliegue**: `open_clip` con `hf-hub` es la via oficial documentada; tambien es compatible con el ecosistema Hugging Face `transformers` para CLIP y con servidores de embeddings tipo `text-embeddings-inference` si se exporta adecuadamente. No se documenta soporte nativo de llama.cpp, Ollama o vLLM en la model card.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `clip-vit-base-patch16-baseline-s1.28b` (este) | ViT-B/16 (~150M, no confirmado) | no disponible | 0.558 | MIT | Hugging Face |
| `clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b` | ViT-B/16 (~150M, no confirmado) | no disponible | 0.561 | MIT | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ViT-B/16 (~150M) | 77 tokens de texto | no reportado en esta informacion | MIT (pesos originales) | Hugging Face / OpenAI |
| OpenCLIP ViT-B/16 (LAION) | ViT-B/16 (~150M) | 77 tokens de texto | no reportado en esta informacion | MIT / Apache segun variante | Hugging Face |

La comparacion mas directa y con datos verificables es contra las otras variantes del mismo proyecto SynthFairCLIP, que comparten arquitectura, receta y longitud de entrenamiento. Frente a CLIP ViT-B/16 original y OpenCLIP ViT-B/16, la model card no incluye resultados comparativos directos; cualquier comparacion de rendimiento con esos modelos requeriria ejecutar la misma evaluacion, por lo que no se aportan cifras.

## Limitaciones y advertencias

- **Modelo de investigacion**: la propia model card lo declara como research model; no esta pensado para produccion sin una evaluacion adicional.
- **Sesgo no reducido de forma consistente**: entrenar con datos sinteticos equilibrados no redujo el sesgo de forma consistente en las evaluaciones del proyecto; no debe asumirse que este modelo es menos sesgado que un CLIP estandar.
- **Hereda sesgos de los datos**: incorpora los sesgos de los datos web de DataComp y, en las variantes con datos sinteticos, los del modelo texto-a-imagen usado para generarlos.
- **Riesgo de alucinacion**: en un modelo contrastivo el riesgo se manifiesta como falsos positivos en clasificacion zero-shot y recuperaciones irrelevantes, no como texto inventado.
- **Limitaciones de idioma**: no se declaran idiomas soportados; los captions de DataComp son mayoritariamente en ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- **Caras desenfocadas en entrenamiento**: el dataset de entrenamiento tiene las caras desenfocadas por defecto en DataComp, lo que puede degradar el rendimiento en tareas que dependan de rasgos faciales finos.
- **Metricas con ruido**: la model card advierte que diferencias de aproximadamente 0.01 o menos estan dentro del ruido en la mayoria de metricas, por lo que no deben interpretarse como mejoras reales.
- **Licencia MIT**: permite uso comercial, pero al ser un modelo de investigacion conviene revisar las condiciones de los datos de entrenamiento subyacentes (DataComp) antes de un despliegue comercial.
- **Sin datos de cuantizacion ni de latencia**: no hay informacion publicada sobre cuantizacion, throughput o latencia, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-baseline-s1.28b
- Variante hybrid: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-s1.28b
- Variante hybrid-neutral: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-s1.28b
- Variante hybrid-mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed-s1.28b
- Variante hybrid-neutral-mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b
- Variante mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-mixed-s1.28b
- Dataset de entrenamiento (DataComp): https://huggingface.co/datasets/mlfoundations/datacomp_pools
- Codigo de entrenamiento DataComp: https://github.com/mlfoundations/datacomp
- Libreria OpenCLIP: https://github.com/mlfoundations/open_clip
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper original de CLIP: https://arxiv.org/abs/2103.00020
