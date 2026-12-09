# SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b

## Resumen

`clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sinteticos demograficamente balanceados reduce el sesgo social en modelos vision-lenguaje. Se trata de la variante "hybrid-neutral-mixed", entrenada durante 1.280 millones de muestras vistas (1,28B) sobre una mezcla del conjunto base de DataComp-large filtrado por CLIP-score y sustituciones sinteticas de pares imagen-texto que contenian rostros, manteniendo en este caso las captions originales.

El modelo emplea la arquitectura estandar de CLIP (ViT-B/16 a 224 px con encoder de texto Transformer) y se distribuye como pesos `safetensors` compatibles con la libreria `open_clip`. Su relevancia actual es doble: por un lado ofrece un punto de referencia publico para investigacion sobre fairness en modelos multimodales; por otro, sus resultados muestran que el entrenamiento con datos sinteticos balanceados no reduce de forma consistente el sesgo respecto al baseline, un hallazgo negativo pero metodologicamente valioso.

El modelo forma parte de una familia de seis variantes a 1,28B muestras vistas (y sus equivalentes a 12,8B), lo que permite aislar el efecto de distintas estrategias de aumento de datos sinteticos. La licencia MIT facilita su uso tanto en investigacion como en prototipos comerciales, aunque el autor advierte explicitamente de que se trata de modelos de investigacion y de que no debe asumirse que sean menos sesgados que un CLIP convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer base, patch 16, 224 px) con encoder de texto Transformer |
| Parametros totales | no disponible (ViT-B/16 estandar, aproximadamente 150M en la practica, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP emplea contexto de texto fijo de 77 tokens por convencion, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (las captions de entrenamiento incluyen principalmente ingles; el pipeline hybrid tradujo muchas captions no inglesas al ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria open_clip) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP original: un Vision Transformer ViT-B/16 que procesa imagenes a 224x224 px y un encoder de texto Transformer que produce embeddings alineados en un espacio compartido mediante un objetivo contrastivo. Se entrena desde cero con el codigo de entrenamiento de DataComp sobre OpenCLIP, con batch global de 8.192 (128 GPUs), learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0,2, precision mixta y semilla 0. El entrenamiento total alcanza 1,28B muestras vistas.

Los datos combinan el subconjunto de DataComp-large filtrado por CLIP-score (aproximadamente 400M pares reales, con rostros difuminados como en la descarga por defecto de DataComp) y sustituciones sinteticas: cada par que contiene rostros se presenta la mitad de las veces como par real y la mitad como reemplazo sintetico, de modo que aproximadamente el 12% de las muestras vistas son sinteticas. En esta variante concreta ("neutral"), las imagenes sinteticas conservan las captions originales en lugar de captions editadas que nombren grupos demograficos. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento es puramente contrastivo.

## Capacidades

- Clasificacion zero-shot de imagenes mediante prompts de texto, incluyendo las 52 clases de persona del benchmark FACET.
- Retrieval imagen-texto y texto-imagen (evaluado en Flickr30k y MSCOCO).
- Extraccion de embeddings visuales y textuales alineados para busqueda semantica y clustering.
- Evaluacion de sesgo demografico (FairFace en raza y genero, crime rate, normalised entropy sobre palabras asociadas a sesgo).
- Capacidades multilingues: no disponibles de forma declarada; el entrenamiento se realizo mayoritariamente sobre captions en ingles tras la traduccion del pipeline hybrid.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo contrastivo, no generativo.
- No dispone de vision-language generation ni de salida de texto libre; solo produce similitudes y clasificaciones.

## Casos de uso

- Investigacion sobre fairness multimodal: sirve como una de las seis variantes controladas para medir el efecto de datos sinteticos balanceados sobre metricas como FACET, FairFace o crime rate, comparando directamente contra el baseline a 1,28B.
- Clasificacion zero-shot en produccion ligera: con aproximadamente 1,2 GB de pesos, puede desplegarse para etiquetar imagenes en categorias definidas por texto sin entrenamiento adicional, por ejemplo en moderacion de contenido o catalogacion de productos.
- Busqueda semantica de imagenes: los embeddings alineados permiten construir indices vectoriales para retrieval texto-imagen en bibliotecas de fotos o repositorios de documentos escaneados.
- Filtrado y curacion de datasets: puede puntuar pares imagen-texto por similitud CLIP para filtrar corpus de entrenamiento, replicando el pipeline usado en DataComp.
- Auditoria de sesgo en sistemas existentes: sus metricas publicadas (FairFace race 0,431, crime rate 0,042) permiten usarlo como referencia al evaluar otros modelos CLIP en estudios de equidad.
- Prototipado academico de modelos vision-lenguaje: al estar bajo licencia MIT y en formato open_clip, se integra facilmente en cuadernos de investigacion y pipelines de experimentacion sin restricciones comerciales.
- Baseline en experimentos de aumento de datos sinteticos: comparar esta variante "neutral" frente a "hybrid" o "mixed" permite aislar el efecto de las captions editadas frente a las originales.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card para todas las variantes a 1,28B muestras vistas (este modelo en negrita):

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate ↓ | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0,558 | 0,586 | 0,356 | 0,546 | 0,364 | 0,822 | 0,153 | 0,885 | 0,938 |
| hybrid-s1.28b | 0,528 | 0,480 | 0,325 | 0,479 | 0,339 | 0,827 | 0,973 | 0,817 | 0,902 |
| hybrid-neutral-s1.28b | 0,541 | 0,514 | 0,333 | 0,532 | 0,273 | 0,788 | 0,559 | 0,892 | 0,932 |
| hybrid-mixed-s1.28b | 0,552 | 0,580 | 0,353 | 0,536 | 0,386 | 0,849 | 0,843 | 0,880 | 0,945 |
| **hybrid-neutral-mixed-s1.28b** | **0,561** | **0,584** | **0,361** | **0,557** | **0,431** | **0,830** | **0,042** | **0,894** | **0,948** |
| mixed-s1.28b | 0,544 | 0,567 | 0,346 | 0,538 | 0,357 | 0,833 | 0,173 | 0,843 | 0,940 |

El modelo obtiene el mejor resultado en ImageNet (0,561), Flickr R@1 (0,584), COCO R@1 (0,361), FACET (0,557) y FairFace race (0,431) de su familia a 1,28B, y el crime rate mas bajo (0,042). Sin embargo, el autor advierte que diferencias de aproximadamente 0,01 o menos estan dentro del ruido para la mayoria de metricas y que ninguna variante es consistentemente menos sesgada que el baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp16 para el conjunto de pesos (repo de 1,2 GB); en fp32 aproximadamente 2,5-3 GB incluyendo overhead de framework.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para lotes grandes en servidor, A100/H100 aportan mayor throughput.
- Cabe holgadamente en GPU consumer, incluidas GTX 1660 o superiores con al menos 4 GB de VRAM.
- Opciones de despliegue: `open_clip` (via `create_model_and_transforms` con `hf-hub:`), ONNX Runtime, TorchScript, y conversion a TensorRT o a formatos GGUF para `llama.cpp` no aplica de forma nativa (CLIP no es un modelo generativo de texto, aunque existen ports comunitarios para embeddings).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser ViT-B/16 a 224 px, la inferencia por imagen es del orden de milisegundos en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **hybrid-neutral-mixed-s1.28b (este)** | ViT-B/16 (no confirmado) | no disponible | 0,561 | MIT | Hugging Face |
| baseline-s1.28b (misma familia) | ViT-B/16 (no confirmado) | no disponible | 0,558 | MIT | Hugging Face |
| OpenAI CLIP ViT-B/16 | no disponible en la informacion | no disponible | no disponible en la informacion | MIT (pesos originales) | Hugging Face / OpenAI |
| DataComp CLIP ViT-B/16 | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | Hugging Face |

La comparacion directa con CLIP de OpenAI o con los checkpoints de DataComp no puede establecerse con cifras porque la model card solo reporta resultados internos de la familia SynthFairCLIP. Cualquier comparacion externa requeriria ejecutar la evaluacion con el mismo codigo de DataComp.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor advierte de que no debe asumirse que sea menos sesgado que un CLIP estandar.
- El entrenamiento con datos sinteticos balanceados no redujo el sesgo de forma consistente en las evaluaciones realizadas; algunas variantes empeoran metricas como crime rate (hybrid-s1.28b alcanza 0,973).
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen empleado para generar la parte sintetica.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas o de asociaciones espurias en zero-shot.
- Limitacion idiomatica: las captions se tradujeron mayoritariamente al ingles, por lo que el rendimiento en otros idiomas no esta garantizado ni documentado.
- La ventana de texto de CLIP es corta por diseno (habitualmente 77 tokens); no es adecuado para prompts largos ni para razonamiento complejo.
- Licencia MIT permite uso comercial, pero la ausencia de garantias y la advertencia de sesgo hacen recomendable una evaluacion propia antes de desplegarlo en produccion.
- No dispone de tool calling, agentes ni generacion de texto; no debe confundirse con un modelo vision-lenguaje generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b
- Dataset SynthFairCLIP: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- Codigo de entrenamiento DataComp: https://github.com/mlfoundations/datacomp
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper original de CLIP: https://arxiv.org/abs/2103.00020
