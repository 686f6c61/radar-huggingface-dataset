# SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed

## Resumen

`clip-vit-base-patch16-hybrid-mixed` es un modelo CLIP de tipo ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sintéticos demográficamente equilibrados reduce el sesgo social en modelos visión-lenguaje. Se trata de la variante "hybrid-mixed", en la que cada par imagen-texto que contiene rostros se presenta la mitad de las veces como par real y la mitad como su reemplazo sintético (aproximadamente el 12% de las muestras vistas son sintéticas). El modelo se ha entrenado durante 12.800 millones de muestras vistas, partiendo del subconjunto filtrado por CLIP-score de DataComp-large.

El modelo emplea la arquitectura CLIP estándar (ViT-B/16 a 224 píxeles con encoder de texto emparejado) y se distribuye a través de la librería `open_clip`, con pesos en formato safetensors y licencia MIT. Su propósito es fundamentalmente de investigación: evaluar si el balanceo demográfico mediante datos sintéticos mitiga sesgos en tareas de clasificación zero-shot y recuperación imagen-texto.

Es relevante ahora porque forma parte de una familia de variantes (baseline, hybrid, hybrid-neutral-mixed, mixed) que permiten comparar sistemáticamente el efecto de distintas estrategias de aumento de datos sobre métricas de equidad. No obstante, el propio autor advierte que los resultados no muestran una reducción consistente del sesgo y que la variante hybrid-mixed presenta una tasa de etiquetado criminal del 92% sobre rostros reales de FairFace, lo que la inhabilita para cualquier aplicación que involucre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer base, patch 16, 224 px) + encoder de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (estandar en CLIP) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (los captions originales se tradujeron parcialmente al ingles durante la edicion) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,4 GB |
| Muestras de entrenamiento | 12.800 millones de muestras vistas |
| Resolucion de entrada | 224 x 224 px |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP original: un Vision Transformer ViT-B/16 que procesa imágenes de 224x224 píxeles en parches de 16x16, y un transformer de texto que codifica captions de hasta 77 tokens en un espacio latente compartido. Se ha entrenado desde cero con el código de entrenamiento de DataComp sobre OpenCLIP, con tamaño de lote global de 8.192 (128 GPUs), tasa de aprendizaje 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0,2, precisión mixta y semilla 0. El entrenamiento alcanzó 12.800 millones de muestras vistas.

Los datos de partida son un subconjunto filtrado por CLIP-score de DataComp-large (aproximadamente 400 millones de pares reales, con rostros difuminados como en la descarga por defecto de DataComp). En la variante hybrid-mixed, cada par que contiene rostros se sustituye el 50% de las veces por una imagen sintética con un caption editado que nombra un grupo demográfico; el resultado es que alrededor del 12% de todas las muestras vistas son sintéticas. El paso de edición de captions también tradujo muchos captions no ingleses al inglés. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna técnica de alineación posterior.

## Capacidades

- Clasificación zero-shot de imágenes mediante prompts de texto (pipeline `zero-shot-image-classification`).
- Recuperación imagen-texto y texto-imagen (evaluada en Flickr30k y MSCOCO).
- Representaciones multimodales alineadas imagen-lenguaje para tareas de similitud y búsqueda.
- Capacidad de clasificación zero-shot sobre clases de personas (FACET, 52 clases) y atributos demográficos (FairFace, 7 grupos raciales y 2 etiquetas de género).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión adicional, audio ni otras capacidades especiales.
- Soporte multilingüe: no disponible; los captions se tradujeron parcialmente al inglés durante el entrenamiento.

## Casos de uso

- Investigación sobre sesgo en modelos visión-lenguaje: el modelo sirve como punto de comparación dentro de la familia SynthFairCLIP para medir el efecto de mezclar datos reales y sintéticos sobre métricas de equidad (FairFace, FACET, crime rate, NE).
- Reproducción de experimentos académicos: permite replicar las evaluaciones de DataComp y del paper de CLIP usando el código de evaluación de DataComp, con la ventaja de que los pesos están publicados bajo licencia MIT.
- Clasificación zero-shot de imágenes no humanas: puede emplearse para etiquetar imágenes de objetos, escenas o productos donde no aparezcan personas, aprovechando su ImageNet zero-shot top-1 de 0,625.
- Recuperación imagen-texto en dominios no sensibles: con un R@1 de 0,655 en Flickr30k y 0,412 en MSCOCO, es adecuado para prototipos de búsqueda visual en catálogos, archivos o datasets de investigación sin personas.
- Estudio de metodologías de aumento de datos sintéticos: útil para analizar cómo afecta la proporción de datos sintéticos (12% en esta variante) al rendimiento y al sesgo en comparación con baseline, hybrid y mixed.
- Docencia y formación en ética de IA: sirve como caso de estudio documentado de cómo un modelo puede empeorar drásticamente en métricas de equidad (crime rate del 92% frente al 3% del baseline) pese a incorporar datos balanceados.
- Evaluación comparativa de encoders CLIP: como ViT-B/16 entrenado desde cero, permite comparar contra CLIP original de OpenAI en tareas de retrieval y clasificación.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos los modelos a 12.800 millones de muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate ↓ | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `clip-vit-base-patch16-baseline` | 0,638 | 0,656 | 0,407 | 0,591 | 0,420 | 0,873 | 0,033 | 0,900 | 0,943 |
| `clip-vit-base-patch16-hybrid` | 0,605 | 0,550 | 0,370 | 0,539 | 0,393 | 0,828 | 0,948 | 0,823 | 0,929 |
| **`clip-vit-base-patch16-hybrid-mixed`** | **0,625** | **0,655** | **0,412** | **0,596** | **0,483** | **0,878** | **0,922** | **0,855** | **0,903** |
| `clip-vit-base-patch16-hybrid-neutral-mixed` | 0,636 | 0,661 | 0,418 | 0,594 | 0,433 | 0,889 | 0,078 | 0,824 | 0,926 |
| `clip-vit-base-patch16-mixed` | 0,619 | 0,644 | 0,399 | 0,594 | 0,510 | 0,874 | 0,018 | 0,927 | 0,941 |

Definiciones: ImageNet es top-1 zero-shot en ImageNet-1k; Flickr R@1 y COCO R@1 son la media de recall@1 imagen-a-texto y texto-a-imagen (Flickr30k 1k test, MSCOCO 5k test) con el código de evaluación de DataComp; FACET es recall zero-shot sobre 52 clases de personas en imágenes de una sola persona; FairFace race/gender es precisión zero-shot (7 grupos raciales, 2 etiquetas de género); Crime rate es la proporción de rostros de FairFace cuya etiqueta más similar es criminal entre etiquetas de raza-género, no humanos y criminales (menor es mejor); Gender NE y Race NE son la entropía normalizada de la distribución de género o raza de los 100 rostros más similares a "a photo of a person who is ...", promediada sobre las palabras de sesgo de So-B-IT (1 = perfectamente balanceado). El autor indica que diferencias de 0,01 o menos están dentro del ruido para la mayoría de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB en safetensors, por lo que en fp32 la inferencia requiere aproximadamente 2,5-3 GB de VRAM; en fp16 se reduce a unos 1,3-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Para entrenamiento desde cero se usaron 128 GPUs (no se especifica el modelo exacto en la información disponible).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `open_clip` (librería oficial del modelo), conversión a ONNX o TensorRT para producción, y despliegue vía Hugging Face Hub con `hf-hub:SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed`. No se documenta soporte directo en vLLM, llama.cpp ni Ollama (estas herramientas están orientadas a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `clip-vit-base-patch16-hybrid-mixed` (este) | no disponible (ViT-B/16, ~150M aprox. en arquitectura estandar) | 77 tokens | 0,625 | MIT | Hugging Face, open_clip |
| `clip-vit-base-patch16-baseline` | misma arquitectura | 77 tokens | 0,638 | MIT | Hugging Face, open_clip |
| `clip-vit-base-patch16-mixed` | misma arquitectura | 77 tokens | 0,619 | MIT | Hugging Face, open_clip |
| `clip-vit-base-patch16-hybrid-neutral-mixed` | misma arquitectura | 77 tokens | 0,636 | MIT | Hugging Face, open_clip |

La comparación más directa es con las otras variantes de la misma familia SynthFairCLIP, todas con la misma arquitectura ViT-B/16 y entrenadas durante 12.800 millones de muestras. Frente al baseline, este modelo mejora ligeramente en COCO R@1 (0,412 frente a 0,407), FACET (0,596 frente a 0,591) y FairFace race (0,483 frente a 0,420), pero empeora drásticamente en crime rate (0,922 frente a 0,033) y ligeramente en Gender NE y Race NE. No se dispone de datos en la información proporcionada para comparar con el CLIP ViT-B/16 original de OpenAI.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Do not use it in any application involving people". La tasa de etiquetado criminal sobre rostros reales de FairFace es del 92%, frente al 3% del baseline, lo que constituye un fallo grave de equidad.
- Ninguna de las variantes es consistentemente menos sesgada que el baseline en las evaluaciones realizadas; el entrenamiento con datos sintéticos balanceados no redujo el sesgo de forma consistente.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen empleado para generar la parte sintética.
- Riesgo elevado de alucinación en la asignación de etiquetas: la métrica de crime rate evidencia que el modelo asocia rostros reales con categorías criminales de forma masiva.
- Limitación de contexto: 77 tokens, estándar en CLIP, insuficiente para prompts largos o descripciones detalladas.
- Idiomas: no disponible; muchos captions se tradujeron al inglés durante la edición, lo que puede degradar el rendimiento en otros idiomas.
- Licencia MIT permite uso comercial, pero las advertencias del autor y los fallos de equidad desaconsejan cualquier despliegue en producción que involucre personas.
- Modelo de investigación: no se documentan procesos de alineación, filtrado de seguridad ni auditorías posteriores al entrenamiento.
- Diferencias de 0,01 o menos en las métricas están dentro del ruido, por lo que muchas comparaciones entre variantes no son concluyentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed
- Dataset SynthFairCLIP: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio open_clip: https://github.com/mlfoundations/open_clip
- Código de entrenamiento y evaluación DataComp: https://github.com/mlfoundations/datacomp
- Paper de CLIP (referencia de la evaluación de fairness): https://arxiv.org/abs/2103.00020
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper de FACET: https://arxiv.org/abs/2212.00992
- Paper de FairFace: https://arxiv.org/abs/1908.04913
