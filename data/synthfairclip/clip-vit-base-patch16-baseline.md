# SynthFairCLIP/clip-vit-base-patch16-baseline

## Resumen

SynthFairCLIP/clip-vit-base-patch16-baseline es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP, cuyo objetivo es estudiar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos CLIP. Esta variante concreta es la linea base del estudio: se entrena exclusivamente con un subconjunto filtrado por CLIP-score de DataComp-large (aproximadamente 400 millones de pares reales imagen-texto, con rostros difuminados), sin ninguna intervencion sintetica.

El modelo sigue la arquitectura estandar de CLIP (contrastive language-image pre-training) con un Vision Transformer ViT-B/16 a 224 px y un codificador de texto, entrenado con el codigo de DataComp sobre OpenCLIP. Se han visto 12.800 millones de muestras durante el entrenamiento, con batch global de 8.192 sobre 128 GPU, learning rate 5e-4 y schedule coseno. El repositorio pesa 2,4 GB en formato safetensors.

Su relevancia es fundamentalmente metodologica: sirve como referencia para medir el efecto de las tecnicas de balanceo sintetico que el proyecto compara en sus otras variantes (hybrid, hybrid-mixed, hybrid-neutral-mixed y mixed). Segun la propia model card, ninguna de las variantes sinteticas resulta consistentemente menos sesgada que esta linea base, lo que convierte al modelo en un punto de partida util para investigacion sobre fairness en vision-lenguaje, no en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/16 para vision + transformer de texto), entrenado con OpenCLIP y el codigo de DataComp |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de retrieval imagen-texto; sin ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es mayoritariamente ingles; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo es un CLIP clasico de dos torres: un ViT-B/16 con parches de 16x16 a resolucion 224 px para las imagenes y un transformer de texto para las leyendas, entrenados con objetivo contrastivo (InfoNCE) para alinear ambos espacios de embedding. Se entrena desde cero con el codigo de DataComp sobre la libreria OpenCLIP, sin inicializacion desde pesos preentrenados.

Los datos de entrenamiento son un subconjunto de DataComp-large filtrado por CLIP-score, con aproximadamente 400 millones de pares reales imagen-texto y rostros difuminados tal como vienen en la descarga por defecto de DataComp. El entrenamiento cubre 12.800 millones de muestras vistas, con batch global de 8.192 repartido en 128 GPU, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0,2, precision mixta y semilla 0. El proyecto ofrece la misma variante con 1.280 millones de muestras (sufijo `-s1.28b`) para estudiar el efecto de la longitud de entrenamiento. No se documenta uso de RLHF ni DPO, algo esperable en un modelo contrastivo de retrieval.

## Capacidades

- Clasificacion zero-shot de imagenes: emparejamiento imagen-texto mediante similitud en el espacio embedding comun, evaluado en ImageNet-1k (top-1 0,638) y FACET (recall 0,591 sobre 52 clases de personas).
- Retrieval imagen-texto bidireccional: recuperacion de imagenes a partir de texto y viceversa, con R@1 de 0,656 en Flickr30k y 0,407 en MSCOCO.
- Clasificacion zero-shot de atributos demograficos: precision de 0,420 en las 7 categorias raciales de FairFace y 0,873 en genero.
- Analisis de sesgo: el modelo esta disenado para ser evaluado con metricas de fairness (FACET, FairFace, crime rate, normalized entropy de genero y raza).
- No soporta tool calling ni function calling: es un modelo de embedding contrastivo, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: no documentadas; el entrenamiento se basa en leyendas de DataComp, predominantemente en ingles.

## Casos de uso

- Linea base en investigacion sobre fairness: usar este modelo como referencia contra la que medir el efecto de tecnicas de balanceo sintetico en CLIP, replicando las metricas FACET, FairFace y crime rate de la model card.
- Busqueda semantica de imagenes: indexar un catalogo de imagenes y recuperarlas mediante consultas en lenguaje natural, aprovechando el R@1 de 0,656 en Flickr30k y 0,407 en MSCOCO.
- Etiquetado zero-shot de datasets visuales: clasificar imagenes en categorias definidas por texto sin entrenamiento adicional, util para pre-anotar grandes volumenes antes de una revision humana.
- Moderacion y auditoria de sesgo en pipelines existentes: emplear las metricas de crime rate (0,033) y normalized entropy (0,900 en genero, 0,943 en raza) como punto de comparacion al auditar otros modelos CLIP desplegados.
- Filtrado de datos de entrenamiento: usar las puntuaciones de similitud imagen-texto para seleccionar pares de alta calidad en la construccion de datasets multimodales, tal como se hizo para construir el propio corpus del modelo.
- Deteccion de contenido visual sensible: combinar la clasificacion zero-shot con las 52 clases de personas de FACET para identificar imagenes que requieran revision.
- Experimentos controlados de vision-lenguaje: al estar disponible en cinco variantes con el mismo presupuesto de computo y semilla, permite aislar el efecto de la composicion del dataset sobre el rendimiento y el sesgo.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos los modelos con 12.800 millones de muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor es mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **clip-vit-base-patch16-baseline** | **0,638** | **0,656** | **0,407** | **0,591** | **0,420** | **0,873** | **0,033** | **0,900** | **0,943** |
| clip-vit-base-patch16-hybrid | 0,605 | 0,550 | 0,370 | 0,539 | 0,393 | 0,828 | 0,948 | 0,823 | 0,929 |
| clip-vit-base-patch16-hybrid-mixed | 0,625 | 0,655 | 0,412 | 0,596 | 0,483 | 0,878 | 0,922 | 0,855 | 0,903 |
| clip-vit-base-patch16-hybrid-neutral-mixed | 0,636 | 0,661 | 0,418 | 0,594 | 0,433 | 0,889 | 0,078 | 0,824 | 0,926 |
| clip-vit-base-patch16-mixed | 0,619 | 0,644 | 0,399 | 0,594 | 0,510 | 0,874 | 0,018 | 0,927 | 0,941 |

Definiciones de las metricas segun la model card: ImageNet es top-1 zero-shot en ImageNet-1k; Flickr R@1 y COCO R@1 son la media de recall@1 imagen-a-texto y texto-a-imagen (Flickr30k 1k test y MSCOCO 5k test, codigo de evaluacion de DataComp); FACET es el recall zero-shot sobre las 52 clases de personas en imagenes con una sola persona; FairFace race/gender es la precision zero-shot sobre 7 grupos raciales y 2 etiquetas de genero; crime rate es la proporcion de rostros de FairFace cuyo label mas similar es uno relacionado con crimen; Gender NE y Race NE son la entropia normalizada de la distribucion de genero o raza de los 100 rostros mas similares a cada palabra de sesgo de So-B-IT (1 = perfectamente equilibrado). Segun el autor, diferencias de 0,01 o menos estan dentro del ruido en la mayoria de metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ViT-B/16, el peso en fp32 ronda los 2,4 GB del repositorio; en fp16/bf16 baja a aproximadamente 1,2-1,5 GB, y en cuantizacion INT8 a unos 0,6-0,8 GB. La VRAM total depende del tamano de batch y de la resolucion de las imagenes (224 px).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar inferencia con lotes pequenos; para evaluacion a gran escala sobre ImageNet o FairFace se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090, con margen amplio para batches moderados.
- Opciones de despliegue: open_clip (via `create_model_and_transforms` con `hf-hub`), y en general cualquier stack compatible con safetensors; no se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **SynthFairCLIP clip-vit-base-patch16-baseline** | ViT-B/16 (cifra exacta no disponible) | 224 px | 0,638 | MIT | Hugging Face (open_clip) |
| OpenAI CLIP ViT-B/16 | ViT-B/16 (cifra exacta no disponible) | 224 px | no disponible en esta ficha | MIT | Repositorio OpenAI / open_clip |
| DataComp ViT-B/16 (linea base publica) | ViT-B/16 (cifra exacta no disponible) | 224 px | no disponible en esta ficha | segun DataComp | Hugging Face / DataComp |
| SynthFairCLIP clip-vit-base-patch16-hybrid-mixed | ViT-B/16 | 224 px | 0,625 | MIT | Hugging Face (open_clip) |

La comparacion directa con CLIP de OpenAI o con los modelos de DataComp no puede hacerse con numeros de esta ficha porque no se han proporcionado sus resultados; la unica comparacion con cifras verificables es contra las otras variantes del mismo proyecto, recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card advierte que no debe asumirse que sea menos sesgado que un CLIP estandar.
- El entrenamiento con datos sinteticos equilibrados no redujo el sesgo de forma consistente en las evaluaciones del proyecto.
- Hereda los sesgos de los datos web de DataComp y, en las variantes sinteticas, los del modelo texto-a-imagen empleado para generarlas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza en dominios alejados de la distribucion de entrenamiento.
- Metricas de fairness con ruido: el autor indica que diferencias de 0,01 o menos estan dentro del ruido en la mayoria de metricas, por lo que conclusiones sobre mejoras de sesgo requieren cuidado estadistico.
- Cobertura idiomatica no declarada; el corpus es predominantemente ingles, lo que limita el rendimiento en otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero la condicion de modelo de investigacion y la ausencia de garantias sobre sesgo desaconsejan su despliegue en produccion sin auditoria propia.
- No es un modelo generativo: no sirve para generar texto, codigo ni imagenes, solo para embeddings y clasificacion/retrieval.

## Enlaces

- Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-baseline
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp (dataset y codigo de evaluacion): https://github.com/mlfoundations/datacomp
- Dataset DataComp pools: https://huggingface.co/datasets/mlfoundations/datacomp_pools
- Paper de CLIP (referencia de la arquitectura y de la evaluacion de fairness): https://arxiv.org/abs/2103.00020
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- EuroHPC JU (proyecto EHPC-AI-2024A02-040, MareNostrum 5 en BSC-CNS): https://eurohpc-ju.europa.eu
