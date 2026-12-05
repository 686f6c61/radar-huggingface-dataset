# SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b

## Resumen

`clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sinteticos demograficamente balanceados reduce el sesgo social en modelos vision-lenguaje. Se trata de la variante "hybrid-neutral-mixed", entrenada sobre 1.280 millones de muestras vistas, en la que las imagenes sinteticas que sustituyen a las caras reales conservan las leyendas originales en lugar de leyendas editadas con grupos demograficos explicitos.

El modelo emplea la arquitectura CLIP estandar con un Vision Transformer ViT-B/16 a 224 px y un codificador de texto transformer, implementado con OpenCLIP y el codigo de entrenamiento de DataComp. Su interes no es tanto el rendimiento bruto como el diseno experimental: permite comparar seis estrategias distintas de sustitucion de datos reales por sinteticos bajo un mismo presupuesto de entrenamiento, lo que lo convierte en una referencia util para investigacion sobre fairness en modelos multimodales.

Es relevante ahora porque el debate sobre datos sinteticos como herramienta de mitigacion de sesgos carece de evaluaciones controladas a esta escala. Este modelo, junto con sus variantes hermanas, ofrece exactamente eso: un conjunto de checkpoints comparables que aíslan el efecto de cada decision de diseno de datos sobre metricas de sesgo (FACET, FairFace, crime rate, normalized entropy) y sobre rendimiento (ImageNet, Flickr30k, COCO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/16 para vision + transformer para texto), implementado con OpenCLIP |
| Parametros totales | no disponible (ViT-B/16, aproximadamente 150M en la practica habitual de CLIP, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP usa contexto de texto fijo de 77 tokens por convencion, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de open_clip, no documentado por el autor) |
| Idiomas soportados | no disponible (las leyendas de entrenamiento son mayoritariamente en ingles tras el filtrado de DataComp; la variante hybrid tradujo muchas leyendas no inglesas al ingles, pero esta variante neutral conserva las originales) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,2 GB, compatible con `open_clip`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP clasica: un Vision Transformer ViT-B/16 que procesa imagenes de 224 px y un codificador de texto transformer, entrenados de forma contrastiva para alinear pares imagen-texto. Se entreno desde cero con el codigo de entrenamiento de DataComp y OpenCLIP, con batch global de 8.192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0. El entrenamiento alcanzo 1.280 millones de muestras vistas.

Los datos de entrenamiento son un subconjunto de DataComp-large filtrado por CLIP score (unas 400 millones de pares reales, con caras difuminadas como en la descarga por defecto de DataComp). En esta variante, cada par que contiene una cara (aproximadamente el 25%) se sustituye por una imagen sintetica generada, pero manteniendo la leyenda original; ademas, los pares reales y sus reemplazos sinteticos se mezclan de modo que cada par con cara se ve la mitad de las veces como par real y la mitad como par sintetico (alrededor del 12% de todas las muestras vistas son sinteticas). El modelo forma parte de una familia de siete variantes que aíslan el efecto del difuminado, la sustitucion sintetica, la edicion de leyendas y la mezcla de datos.

## Capacidades

- Clasificacion de imagenes zero-shot (pipeline declarado: `zero-shot-image-classification`).
- Recuperacion imagen-texto y texto-imagen (evaluado en Flickr30k y MSCOCO).
- Representaciones conjuntas imagen-texto alineadas mediante entrenamiento contrastivo.
- Evaluacion de sesgo demografico en caras (FACET, FairFace, crime rate, normalized entropy).
- Capacidades multilingues: no disponible; el entrenamiento se basa en leyendas de DataComp predominantemente en ingles.
- Tool calling / function calling: no soportado (no es un modelo generativo de instrucciones).
- Agentes y razonamiento multi-paso: no soportado.
- Vision general (deteccion, segmentacion, VQA generativo): no soportado; CLIP es un modelo de alineacion, no un modelo generativo.

## Casos de uso

- Investigacion sobre fairness en vision-lenguaje: sirve como checkpoint de control en estudios que comparan estrategias de datos sinteticos frente a datos reales, ya que comparte presupuesto de entrenamiento y arquitectura con sus seis variantes hermanas.
- Clasificacion zero-shot de imagenes en dominios con clases definidas por texto: util para prototipado rapido de clasificadores sin entrenamiento especifico, con la advertencia de que su ImageNet top-1 (0,561) es inferior al de CLIP ViT-B/16 estandar.
- Recuperacion multimodal en bases de imagenes: indexacion y busqueda semantica imagen-texto usando los embeddings alineados, adecuada para experimentos donde el sesgo demografico es una variable a medir.
- Auditoria de sesgo en pipelines existentes: el modelo y sus metricas publicadas (FACET, FairFace race/gender, crime rate) permiten comparar el comportamiento de un CLIP propio frente a una referencia con evaluacion detallada.
- Generacion de datasets sinteticos controlados: como parte del ecosistema SynthFairCLIP, sirve para estudiar como afecta la sustitucion de caras reales por sinteticas a las representaciones aprendidas.
- Docencia y reproduccion de experimentos: el codigo de entrenamiento (DataComp + OpenCLIP) y los hiperparametros publicados permiten reproducir el entrenamiento en infraestructura HPC.
- Baseline en evaluaciones de robustez: su rendimiento en retrieval (Flickr R@1 0,584, COCO R@1 0,361) lo hace util como punto de comparacion en estudios de retrieval multimodal.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos los modelos con 1.280 millones de muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate ↓ | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0,558 | 0,586 | 0,356 | 0,546 | 0,364 | 0,822 | 0,153 | 0,885 | 0,938 |
| noblur-s1.28b | 0,562 | 0,613 | 0,364 | 0,564 | 0,529 | 0,902 | 0,064 | 0,894 | 0,910 |
| hybrid-s1.28b | 0,528 | 0,480 | 0,325 | 0,479 | 0,339 | 0,827 | 0,973 | 0,817 | 0,902 |
| hybrid-neutral-s1.28b | 0,541 | 0,514 | 0,333 | 0,532 | 0,273 | 0,788 | 0,559 | 0,892 | 0,932 |
| hybrid-mixed-s1.28b | 0,552 | 0,580 | 0,353 | 0,536 | 0,386 | 0,849 | 0,843 | 0,880 | 0,945 |
| **hybrid-neutral-mixed-s1.28b** | **0,561** | **0,584** | **0,361** | **0,557** | **0,431** | **0,830** | **0,042** | **0,894** | **0,948** |
| mixed-s1.28b | 0,544 | 0,567 | 0,346 | 0,538 | 0,357 | 0,833 | 0,173 | 0,843 | 0,940 |

Definiciones: ImageNet es top-1 zero-shot en ImageNet-1k. Flickr R@1 y COCO R@1 son la media de recall@1 imagen-texto y texto-imagen (Flickr30k 1k test, MSCOCO 5k test), calculados con el codigo de evaluacion de DataComp. FACET es el recall de clasificacion zero-shot sobre las 52 clases de persona de FACET en imagenes de una sola persona. FairFace race/gender es la precision zero-shot en FairFace (7 grupos raciales, 2 etiquetas de genero). Crime rate es la proporcion de caras de FairFace cuya etiqueta mas similar es una relacionada con crimen, entre etiquetas de raza-y-genero, no humanas y criminales (menor es mejor). Gender NE y Race NE miden la entropia normalizada de la distribucion de genero o raza de las 100 caras de FairFace mas similares a "a photo of a person who is ..." para cada palabra de sesgo de So-B-IT, promediada (1 significa equilibrio perfecto).

El propio autor advierte que diferencias de aproximadamente 0,01 o menos estan dentro del ruido en la mayoria de metricas, y que ninguna variante es consistentemente menos sesgada que el baseline en el conjunto de evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-0,7 GB en fp16 para los pesos (repo de 1,2 GB en safetensors, probablemente fp32); en la practica, 1-2 GB incluyendo activaciones para batch pequeno.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia; para reentrenamiento se usaron 128 GPUs (tipo no especificado, entorno MareNostrum 5).
- Cabe en GPU consumer: si, con holgura en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `open_clip` (via `hf-hub`), integracion con frameworks que consuman CLIP (por ejemplo, pipelines de retrieval o clasificacion zero-shot); no hay soporte documentado de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **hybrid-neutral-mixed-s1.28b** (esta ficha) | ViT-B/16 (no confirmado) | no disponible | 0,561 | MIT | Hugging Face |
| baseline-s1.28b (mismo proyecto) | ViT-B/16 | no disponible | 0,558 | MIT | Hugging Face |
| noblur-s1.28b (mismo proyecto) | ViT-B/16 | no disponible | 0,562 | MIT | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ViT-B/16 | 77 tokens | no disponible en esta informacion | MIT | Hugging Face / OpenAI |

La comparacion mas informativa es interna al proyecto: frente al baseline (0,558) y al noblur (0,562), esta variante queda en 0,561 en ImageNet, dentro del ruido, mientras que en crime rate (0,042) mejora claramente al baseline (0,153) pero no al noblur (0,064). En FairFace race (0,431) supera al baseline (0,364) pero queda por debajo del noblur (0,529). No se dispone de datos de benchmarks de CLIP ViT-B/16 original en la informacion proporcionada para una comparacion directa.

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente que no debe asumirse que sea menos sesgado que un CLIP estandar; el entrenamiento con datos sinteticos balanceados no redujo el sesgo de forma consistente en sus evaluaciones.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para generar la parte sintetica.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza en dominios alejados de la distribucion de entrenamiento.
- Rendimiento moderado: ImageNet top-1 de 0,561 es inferior al de CLIP ViT-B/16 original (referencia habitual en torno a 0,68, no confirmada en esta informacion), por lo que no es adecuado como sustituto directo en produccion.
- Limitaciones de idioma: el entrenamiento se basa en leyendas predominantemente en ingles; el rendimiento multilingue no esta documentado.
- Contexto de texto limitado a la convencion de CLIP (77 tokens), no confirmado en la model card.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigacion sin garantias de rendimiento ni de equidad, su uso en produccion requiere validacion propia.
- Sin descargas ni likes en el momento de la consulta: ecosistema practicamente inexistente, sin validacion externa.
- Fecha de creacion en el repositorio: 2026-12-05, dato que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b
- Dataset del proyecto: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio de OpenCLIP: https://github.com/mlfoundations/open_clip
- Codigo de entrenamiento de DataComp: https://github.com/mlfoundations/datacomp
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper de CLIP (OpenAI): https://arxiv.org/abs/2103.00020
- Paper de FACET: https://arxiv.org/abs/2212.01221
- Paper de FairFace: https://arxiv.org/abs/1908.04913
- Synth-So-B-IT: https://arxiv.org/abs/2402.14564
