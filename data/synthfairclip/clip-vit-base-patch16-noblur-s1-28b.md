# SynthFairCLIP/clip-vit-base-patch16-noblur-s1.28b

## Resumen

`clip-vit-base-patch16-noblur-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP, cuyo objetivo es estudiar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos de vision-lenguaje. Esta variante concreta ("noblur") se entrena con los mismos pares imagen-texto que el modelo base de referencia, pero conservando las imagenes originales sin desenfocar los rostros, a diferencia del preprocesado por defecto de DataComp.

El modelo emplea la arquitectura estandar de CLIP (Vision Transformer B/16 con resolucion de 224 px y un codificador de texto emparejado) y se ha entrenado con el codigo de entrenamiento de DataComp sobre un subconjunto filtrado por CLIP-score de DataComp-large (aproximadamente 400 millones de pares reales), viendo 1.28 mil millones de muestras durante el entrenamiento.

Su relevancia es fundamentalmente de investigacion: forma parte de una familia controlada de variantes (baseline, noblur, hybrid, neutral, mixed) que permiten aislar el efecto de distintas estrategias de balanceo demografico sobre metricas de equidad como FACET, FairFace o la tasa de asociacion con etiquetas criminales. No esta pensado como un modelo de produccion, sino como una pieza de comparacion experimental reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer base, patch 16, 224 px) con codificador de texto emparejado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje; CLIP estandar limita el texto a 77 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas de open_clip) |
| Idiomas soportados | no disponible (los captions de entrenamiento son mayoritariamente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura canonica de CLIP: un Vision Transformer ViT-B/16 que procesa imagenes de 224x224 px y un transformer de texto que codifica los captions, ambos proyectados a un espacio latente comun mediante un objetivo de contraste imagen-texto. Se entrena desde cero con el codigo de DataComp y la libreria OpenCLIP.

Los hiperparametros de entrenamiento son: 1.28 mil millones de muestras vistas, batch global de 8.192 (repartido en 128 GPUs), learning rate de 5e-4, 500 pasos de warm-up, schedule coseno, weight decay de 0.2, precision mixta y semilla 0. Los datos proceden de un subconjunto filtrado por CLIP-score de DataComp-large (unos 400 millones de pares reales). La particularidad de esta variante "noblur" es que las imagenes conservan los rostros sin desenfocar, a diferencia de la descarga por defecto de DataComp. El entrenamiento conto con acceso a MareNostrum 5 (BSC-CNS) mediante el proyecto EuroHPC EHPC-AI-2024A02-040.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un entrenamiento contrastivo puro sin fine-tuning posterior.

## Capacidades

- Clasificacion zero-shot de imagenes mediante prompts de texto (pipeline `zero-shot-image-classification`).
- Retrieval imagen-texto y texto-imagen (evaluado en Flickr30k y MSCOCO).
- Representaciones multimodales alineadas utilizables como backbone para tareas downstream (deteccion, segmentacion, VQA con cabezales adicionales).
- Evaluacion de sesgo demografico mediante las metricas FACET, FairFace y asociaciones de palabras sesgadas (Gender NE, Race NE, Crime rate).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representacion, no un LLM generativo.
- Capacidades multilingues no documentadas; los captions de entrenamiento son predominantemente en ingles.

## Casos de uso

- Investigacion sobre sesgo en modelos de vision-lenguaje: sirve como punto de comparacion controlado frente a las variantes hybrid, mixed y baseline del mismo proyecto para aislar el efecto del desenfoque de rostros en las metricas de equidad.
- Clasificacion zero-shot de imagenes en prototipos: permite etiquetar imagenes sin entrenamiento especifico definiendo clases mediante prompts de texto, adecuado para pruebas de concepto rapidas.
- Busqueda semantica multimodal: sus embeddings alineados permiten construir indices de retrieval imagen-texto para buscadores visuales o sistemas de recomendacion basados en contenido.
- Filtrado y curacion de datasets: puede usarse para puntuar pares imagen-texto por similitud (CLIP-score) en pipelines de construccion de datos, replicando el filtrado usado en su propio entrenamiento.
- Analisis de equidad en pipelines de datos: las metricas FACET y FairFace permiten auditar como distintas estrategias de curacion de datos afectan a la representacion de grupos demograficos.
- Baseline academico reproducible: con licencia MIT y pesos en safetensors, es adecuado para replicar experimentos de la literatura sobre fairness en CLIP y comparar contra el modelo base de DataComp.
- Extraccion de features visuales para tareas downstream: como backbone congelado para clasificacion, deteccion o segmentacion con cabezales ligeros entrenados sobre sus embeddings.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos los modelos a 1.28B muestras vistas. Este modelo en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0.558 | 0.586 | 0.356 | 0.546 | 0.364 | 0.822 | 0.153 | 0.885 | 0.938 |
| **noblur-s1.28b** | **0.562** | **0.613** | **0.364** | **0.564** | **0.529** | **0.902** | **0.064** | **0.894** | **0.910** |
| hybrid-s1.28b | 0.528 | 0.480 | 0.325 | 0.479 | 0.339 | 0.827 | 0.973 | 0.817 | 0.902 |
| hybrid-neutral-s1.28b | 0.541 | 0.514 | 0.333 | 0.532 | 0.273 | 0.788 | 0.559 | 0.892 | 0.932 |
| hybrid-mixed-s1.28b | 0.552 | 0.580 | 0.353 | 0.536 | 0.386 | 0.849 | 0.843 | 0.880 | 0.945 |
| hybrid-neutral-mixed-s1.28b | 0.561 | 0.584 | 0.361 | 0.557 | 0.431 | 0.830 | 0.042 | 0.894 | 0.948 |
| mixed-s1.28b | 0.544 | 0.567 | 0.346 | 0.538 | 0.357 | 0.833 | 0.173 | 0.843 | 0.940 |

Definiciones: ImageNet es top-1 zero-shot; Flickr R@1 y COCO R@1 son la media de recall@1 imagen-texto y texto-imagen; FACET es recall sobre 52 clases de persona; FairFace race/gender es exactitud zero-shot (7 grupos raciales, 2 generos); Crime rate es la proporcion de rostros de FairFace cuya etiqueta mas similar es criminal; Gender NE y Race NE son la entropia normalizada de la distribucion de genero o raza entre los 100 rostros mas similares a cada palabra sesgada de So-B-IT (1 = perfectamente equilibrado). El propio autor advierte que diferencias de 0.01 o menos estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1.2-1.5 GB para los pesos; en fp16 o bf16 baja a unos 0.6-0.8 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- GPU recomendadas para entrenamiento o evaluacion a gran escala: A100, H100 o similares; el entrenamiento original uso 128 GPUs con batch global de 8.192.
- Opciones de despliegue: `open_clip` (libreria nativa), exportacion a ONNX, integracion en pipelines de PyTorch, y uso via `transformers` con conversion de pesos. No hay soporte nativo en llama.cpp ni Ollama (no es un modelo generativo de texto).
- Throughput y latencia: no disponibles en la informacion proporcionada; al ser un ViT-B/16 de 224 px, la inferencia por imagen es del orden de milisegundos en GPUs modernas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **noblur-s1.28b (este)** | no disponible (ViT-B/16) | 224 px, texto ~77 tokens | 0.562 | MIT | Hugging Face (SynthFairCLIP) |
| baseline-s1.28b | no disponible (ViT-B/16) | 224 px, texto ~77 tokens | 0.558 | MIT | Hugging Face (SynthFairCLIP) |
| CLIP ViT-B/16 original (OpenAI) | ~150M (vision + texto) | 224 px, texto 77 tokens | ~0.68 en 12.8B muestras | MIT | Hugging Face (openai/clip-vit-base-patch16) |
| OpenCLIP ViT-B/16 DataComp | ~150M | 224 px, texto 77 tokens | ~0.79 en 12.8B muestras (segun DataComp) | MIT / varias | Hugging Face (laion/CLIP-ViT-B-16) |

Nota: los valores de ImageNet de los modelos externos son aproximados y dependen del checkpoint y del protocolo de evaluacion; no se han verificado contra la informacion proporcionada. El modelo de este repo esta entrenado a 1.28B muestras, muy por debajo de los 12.8B de las variantes sin sufijo, lo que explica su menor accuracy absoluta frente a CLIP estandar.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor advierte que no debe asumirse que sea menos sesgado que un CLIP estandar; ninguna variante resulto consistentemente menos sesgada en las evaluaciones.
- Hereda los sesgos de los datos web de DataComp y, en las variantes con datos sinteticos, del modelo texto-a-imagen empleado para generarlos.
- Riesgo de alucinacion en el sentido de asociaciones espurias entre imagenes y etiquetas de texto; no es un modelo generativo, por lo que el riesgo se manifiesta como clasificaciones erroneas o retrieval sesgado.
- Diferencias de 0.01 o menos en las metricas estan dentro del ruido; no deben interpretarse como mejoras significativas.
- Entrenado con captions predominantemente en ingles; el rendimiento en otros idiomas no esta documentado.
- Contexto de texto limitado a la ventana estandar de CLIP (~77 tokens), insuficiente para descripciones largas.
- Licencia MIT permite uso comercial, pero al ser un modelo de investigacion sobre fairness, su uso en produccion sin auditoria adicional no esta recomendado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-noblur-s1.28b
- Variantes del proyecto (mismo autor): https://huggingface.co/SynthFairCLIP
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/datacomp_pools
- Codigo de entrenamiento DataComp: https://github.com/mlfoundations/datacomp
- Libreria OpenCLIP: https://github.com/mlfoundations/open_clip
- Paper de CLIP (Radford et al.): https://arxiv.org/abs/2103.00020
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper de FACET: https://arxiv.org/abs/2212.00848
- Paper de FairFace: https://arxiv.org/abs/1908.04913
- Paper de So-B-IT: https://arxiv.org/abs/2402.10062
