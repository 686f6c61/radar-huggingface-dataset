# rrivera1849/LUSR

## Resumen

LUSR (Learning Unsupervised Style Representations) es un modelo de representacion de estilo entrenado por el autor rrivera1849 sobre el backbone `FacebookAI/roberta-base`. Su proposito es generar embeddings de estilo (vectores de 768 dimensiones) que capturen el estilo de escritura de un texto de forma independiente del contenido, mediante un enfoque de aprendizaje no supervisado basado en inversion de parafrasis (paraphrase inversion), sin utilizar etiquetas de autoria en el entrenamiento.

El modelo esta orientado a tareas de estilometria: deteccion de texto generado por maquina (machine-generated text detection), verificacion de autoria (authorship verification) e inversion de parafrasis. Segun la model card, LUSR obtiene la puntuacion mas alta en el benchmark STEB-Operational y la tercera en STEB-Definitional, un benchmark de embeddings de estilo que abarca 96 conjuntos de datos en 7 idiomas.

Es relevante ahora porque la deteccion de texto generado por IA se ha convertido en un problema critico, y los enfoques de few-shot basados en representaciones de estilo permiten detectar texto de LLM sin entrenar clasificadores especificos. LUSR mejora los resultados de LUAR, CISR y ProtoNet en deteccion few-shot sobre el dataset M4 (AUROC de 96 con k=5 frente a 89 de LUAR Multidomain).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) |
| Parametros totales | 124.645.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (segun el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Modelo base | FacebookAI/roberta-base |
| Pipeline | feature-extraction |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

LUSR se construye sobre `FacebookAI/roberta-base`, un transformer encoder de 12 capas y 768 dimensiones de representacion. El modelo se entrena de forma no supervisada mediante inversion de parafrasis: el objetivo es aprender representaciones de estilo que permitan distinguir el estilo de escritura de un texto sin depender de etiquetas de autoria. La representacion de un texto se obtiene promediando los estados ocultos finales sobre los tokens no de relleno (average pooling con mascara de atencion), tal como muestra el ejemplo de la model card.

El entrenamiento no utiliza etiquetas de autoria, lo que lo diferencia de enfoques supervisados como LUAR, MSR o StyleDistance. La model card indica que se esperan versiones mas performantes de LUSR en el futuro. El paper asociado es "Unsupervised Style Representation Learning for AI-Text Detection via Paraphrase Inversion" (arXiv:2606.10099).

## Capacidades

- Generacion de embeddings de estilo de 768 dimensiones para textos en ingles.
- Deteccion de texto generado por maquina en regimen zero-shot y few-shot.
- Verificacion de autoria (authorship verification) sin entrenamiento con etiquetas de autoria.
- Inversion de parafrasis (paraphrase inversion).
- Comparacion de similitud entre pasajes mediante similitud coseno (medida de similitud, no probabilidad calibrada).
- Aprendizaje few-shot: con k=1 y k=5 ejemplos etiquetados mejora significativamente el rendimiento de deteccion.
- No es un modelo generativo: no produce texto, solo representaciones.
- No dispone de tool calling, agentes ni capacidades multilingues (solo ingles).

## Casos de uso

- Deteccion de texto generado por IA en plataformas de contenido: usar los embeddings de estilo como caracteristicas para un clasificador few-shot (k=1 o k=5) que distinga texto humano de texto de LLM en articulos, resenas o publicaciones, aprovechando el AUROC de 96 con k=5 en M4.
- Verificacion de autoria en entornos academicos o editoriales: comparar la similitud coseno entre embeddings de estilo de dos textos para evaluar si pertenecen al mismo autor, sin necesidad de entrenar con etiquetas de autoria (AUROC 74 en tareas PAN).
- Moderacion de contenido y control de calidad en pipelines de generacion: integrar LUSR como filtro de estilo para detectar si un texto producido por un sistema ha sido parafraseado por un LLM.
- Analisis forense de documentos: agrupar documentos por estilo de escritura para identificar el origen de un texto o detectar manipulaciones.
- Investigacion en estilometria: servir como representacion base para experimentos de clasificacion de estilo, deteccion de plagio o analisis de atribucion.
- Construccion de sistemas de deteccion few-shot en produccion: desplegar LUSR con Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` estan presentes en el Hub) para servir embeddings de estilo con baja latencia.
- Evaluacion comparativa de modelos de generacion: usar la similitud de estilo entre salidas de distintos LLM para analizar su huella estilistica.

## Benchmarks y rendimiento

Deteccion de texto generado por maquina en el dataset M4 (AUROC):

| Enfoque | AUROC |
|---|---|
| Binoculars (zero-shot) | 69 |
| FastDetectGPT (zero-shot) | 65 |
| Revise-Detect (zero-shot) | 60 |
| Longformer (supervisado) | 58 |
| RemoDetect (supervisado) | 64 |
| LUAR CRUD (k=1 / k=5) | 60 / 87 |
| LUAR Multi-LLM (k=1 / k=5) | 61 / 88 |
| LUAR Multidomain (k=1 / k=5) | 60 / 89 |
| CISR (k=1 / k=5) | 58 / 84 |
| ProtoNet (k=1 / k=5) | 61 / 87 |
| SBERT (k=1 / k=5) | 52 / 62 |
| LUSR (k=1 / k=5) | 69 / 96 |

Verificacion de autoria (AUROC medio en PAN13/14/15/20/21):

| Modelo | Tipo | AUROC |
|---|---|---|
| LUAR | supervisado | 78 |
| MSR | supervisado | 73 |
| CISR | supervisado | 70 |
| StyleDistance | supervisado | 73 |
| LUSR | no supervisado | 74 |

Benchmark STEB (segun la model card): LUSR obtiene la puntuacion mas alta en STEB-Operational y la tercera mas alta en STEB-Definitional. STEB cubre 96 conjuntos de datos en 7 idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (124,6 M de parametros), alrededor de 0,25 GB en fp16/bf16. Con overhead de activaciones para batches de 512 tokens, el consumo realista ronda 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para cargas pequenas.
- Cabe en GPU consumer sin problema; incluso en GPUs integradas o CPU con latencia aceptable para batches pequenos.
- Opciones de despliegue: `transformers` (requiere `transformers==4.57.6` segun la model card), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub. No se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion M4 (k=5) | Autoria PAN (AUROC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LUSR | 124,6 M | 512 | 96 | 74 | MIT | Hugging Face |
| LUAR | no disponible | no disponible | 89 (Multidomain) | 78 | no disponible | Hugging Face |
| CISR | no disponible | no disponible | 84 | 70 | no disponible | no disponible |
| ProtoNet | no disponible | no disponible | 87 | no disponible | no disponible | no disponible |
| SBERT | no disponible | no disponible | 62 | no disponible | no disponible | Hugging Face |

LUSR destaca en deteccion few-shot de texto generado por maquina (96 frente a 89 de LUAR) y queda ligeramente por debajo de LUAR en verificacion de autoria (74 frente a 78), a pesar de que LUAR es supervisado y LUSR no utiliza etiquetas de autoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas, aunque STEB evalua 7 idiomas.
- La longitud de contexto esta limitada a 512 tokens en el ejemplo de la model card; textos mas largos se truncan.
- La similitud coseno entre embeddings es una medida de similitud, no una probabilidad calibrada; no debe interpretarse como confianza directa.
- Riesgo de sesgos heredados de `roberta-base` y de los datos de entrenamiento no documentados.
- No es un modelo generativo: no puede usarse para producir texto, solo para extraer representaciones.
- La deteccion de texto generado por IA puede degradarse frente a LLMs no representados en el entrenamiento o frente a ataques adversariales de estilo.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base (`FacebookAI/roberta-base`, MIT).
- La model card advierte de que se esperan versiones mas performantes en el futuro; la version actual puede quedar obsoleta.
- No se documentan datos de entrenamiento, composicion del dataset ni detalles de hiperparametros en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrivera1849/LUSR
- Paper principal (arXiv:2606.10099): https://arxiv.org/abs/2606.10099
- Paper STEB (arXiv:2606.31741): https://arxiv.org/abs/2606.31741
- Paper LUAR / Few-Shot Detection (arXiv:2401.06712): https://arxiv.org/abs/2401.06712
- Pagina de recursos y BibTeX: https://rrivera1849.github.io/research/lusr/
- Leaderboard STEB: https://rrivera1849.github.io/STEB/leaderboard/
- Codigo STEB: https://github.com/rrivera1849/STEB
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
