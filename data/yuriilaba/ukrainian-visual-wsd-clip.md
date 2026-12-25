# yuriilaba/ukrainian-visual-wsd-clip

## Resumen

`ukrainian-visual-wsd-clip` es un modelo CLIP ajustado (fine-tuned) para desambiguación visual de sentidos de palabras (visual word sense disambiguation, Visual-WSD) en ucraniano. Lo publica Yurii Laba (usuario `yuriilaba`) y parte del backbone `laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k`, una combinación de vision encoder ViT-B/32 y text encoder XLM-R base. Su tarea concreta es ordenar (ranking) imágenes candidatas para una palabra ucraniana acompañada de una frase de contexto breve: el modelo asigna una puntuación de similitud texto-imagen a cada candidata y devuelve las imágenes más coherentes con el sentido contextual de la palabra.

Es relevante como reproducción pública y reproducible (semilla 42, época 5) del experimento de fine-tune descrito en un artículo de CoNLL 2026 sobre entrenamiento con datos de Wikipedia para Visual-WSD en ucraniano. El modelo se ha entrenado con pares de los datasets propios `yuriilaba/sensewiki-ua` (definiciones de diccionario) y `yuriilaba/ra-wiki-ua` (imágenes de Wikipedia con subtítulos generados), y se evalúa sobre un benchmark ucraniano de 381 consultas. No es un modelo generativo ni un LLM: es un modelo de embedding dual texto-imagen de tamaño moderado orientado a recuperación y ordenación.

El repositorio ocupa 1,5 GB, se distribuye en formato safetensors y se carga con la librería `open_clip` (probado con `open_clip_torch==3.2.0` y `transformers==4.51.3`). La licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder: vision encoder ViT-B/32 + text encoder XLM-R base, con cabezas de proyección |
| Parametros totales | no disponible (el fine-tune afecta al 23,56% de los parámetros: 12 bloques de transformer de texto y cabezas de proyección) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el text encoder XLM-R base; la model card usa frases de contexto breves) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 1,5 GB, cargable con open_clip) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP de dos torres: un vision encoder ViT-B/32 procesa las imágenes candidatas y un text encoder XLM-R base procesa la palabra y la frase de contexto. Ambos se proyectan a un espacio conjunto y, tras normalizar los vectores, se calcula el producto escalar texto-imagen para ordenar las imágenes candidatas.

El fine-tune parte del backbone preentrenado `laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k` y utiliza 26 165 pares de entrenamiento de SenseWiki-UA (con definiciones de diccionario) y 38 161 pares originales de RA-Wiki-UA (imágenes de Wikipedia con subtítulos generados). Durante el ajuste fueron entrenables los 12 bloques del transformer de texto y las cabezas de proyección, lo que supone el 23,56% de los parámetros totales. El entrenamiento se realizó durante cinco épocas, con batch size 512, optimizador AdamW y learning rate `1e-5`. El checkpoint publicado corresponde a la semilla 42 en la época 5. El código de entrenamiento está en `https://github.com/YuriiLaba/ukrainian-visual-wsd`.

## Capacidades

- Ranking de imágenes candidatas dado un texto en ucraniano (palabra + frase de contexto breve).
- Recuperación texto-imagen (image-text retrieval) en el espacio conjunto de embeddings.
- Desambiguación visual de sentidos de palabras (Visual-WSD) en ucraniano.
- Cálculo de embeddings normalizados de imagen y de texto, reutilizables para búsqueda por similitud.
- Uso multilingüe limitado por herencia del XLM-R base, aunque el modelo se ha ajustado y evaluado solo en ucraniano.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Desambiguación visual en sistemas de diccionario o enciclopedia: dada una palabra polisémica ucraniana y una frase de contexto, ordenar un conjunto de imágenes candidatas y quedarse con la más coherente con el sentido. Es el caso de uso principal y está validado por el benchmark Visual-WSD.
- Mejora de anotaciones en proyectos Wikimedia: filtrar o priorizar imágenes de artículos de Wikipedia ucraniana para ilustrar un sentido concreto de un término, usando el ranking del modelo como señal de relevancia.
- Búsqueda semántica multimodal en colecciones pequeñas: indexar embeddings de imágenes y consultar con texto en ucraniano para recuperar las más afines; funciona como un retriever ligero sin necesidad de un modelo generativo.
- Sistemas de ayuda a la traducción o redacción: al traducir o redactar en ucraniano, seleccionar automáticamente la ilustración más adecuada para un término ambiguo a partir de la frase en la que aparece.
- Evaluación de datasets de Vision-Language en ucraniano: servir como baseline reproducible (semilla y época documentadas) para medir avances en Visual-WSD y recuperación texto-imagen.
- Prototipado de motores de recomendación visual: puntuar imágenes frente a descripciones breves en ucraniano para ordenar catálogos en bases de datos de recursos educativos o culturales.
- Verificación de calidad de pares imagen-subtítulo: detectar pares mal alineados comparando el embedding del subtítulo con el de la imagen frente a alternativas del mismo lote.

## Benchmarks y rendimiento

Resultados sobre el benchmark ucraniano Visual-WSD de 381 consultas (cinco reruns, todos puntuados en la época 5; SD es la desviación estándar muestral entre semillas):

| Modelo o ejecución | HIT@1 | MRR |
|---|---:|---:|
| Backbone preentrenado | 37,01% (141/381) | 54,29% |
| Checkpoint publicado (semilla 42) | 42,78% (163/381) | 58,26% |
| Semilla 43 | 43,04% (164/381) | 58,40% |
| Semilla 44 | 42,52% (162/381) | 58,22% |
| Semilla 45 | 42,78% (163/381) | 58,42% |
| Semilla 46 | 42,78% (163/381) | 58,28% |
| Media de cinco semillas ± SD | 42,78% ± 0,19 pp | 58,32% ± 0,09 pp |
| Referencia CoNLL 2026 (época 3 seleccionada) | 43,05% (164/381) | 58,26% |

El fine-tune mejora al backbone preentrenado en 5,77 puntos porcentuales de HIT@1 y 3,97 puntos de MRR. La varianza entre semillas es baja (SD de 0,19 pp en HIT@1 y 0,09 pp en MRR). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales: el modelo es de embeddings especializados y la model card solo reporta la evaluación Visual-WSD.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Un CLIP ViT-B/32 + XLM-R base con pesos en fp32 ocupa aproximadamente 1,5 GB, por lo que la inferencia cabe con holgura en GPUs consumer de 4-8 GB de VRAM si se procesan lotes pequeños; el ejemplo de la model card encodea las imágenes candidatas en un único tensor por lote.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor indica que se ejecuta en CPU si no hay CUDA disponible. Para lotes grandes de candidatas conviene una GPU con al menos 8 GB (RTX 3060/4060 o superior).
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 4 GB o más de VRAM en fp32 con lotes moderados; no hay datos publicados de requisitos mínimos exactos.
- Opciones de despliegue: librería `open_clip` (carga vía `create_model_from_pretrained` con `hf-hub:yuriilaba/ukrainian-visual-wsd-clip`), `transformers` (dependencia declarada, versión probada 4.51.3). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo no son aplicables de forma estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Visual-WSD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yuriilaba/ukrainian-visual-wsd-clip` | no disponible (fine-tune del 23,56% del backbone) | no disponible | HIT@1 42,78%, MRR 58,26% | no disponible | Hugging Face, open_clip |
| `laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k` (backbone) | no disponible | no disponible | HIT@1 37,01%, MRR 54,29% | no disponible | Hugging Face |
| Otros modelos de Visual-WSD ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de terceros sobre el mismo benchmark en la información proporcionada; la única comparación documentada es frente al backbone preentrenado y frente a la referencia del artículo (43,05% HIT@1).

## Limitaciones y advertencias

- Es un modelo especializado en ranking imagen-texto en ucraniano; no genera texto ni responde preguntas.
- Los resultados describen adaptación orientada al benchmark: la construcción de RA-Wiki-UA usó las imágenes doradas del benchmark Visual-WSD como anclas para recuperar imágenes relacionadas de Wikipedia, por lo que la generalización fuera del benchmark puede ser menor.
- El ajuste solo entrena el 23,56% de los parámetros (12 bloques del transformer de texto y cabezas de proyección), lo que limita la capacidad de reajuste del vision encoder.
- La licencia no está declarada; su uso comercial no puede asumirse sin consultar con el autor.
- La evaluación se limita a 381 consultas en un único idioma (ucraniano); no hay evidencia de rendimiento fuera de ese dominio.
- Sesgos conocidos, riesgo de alucinación y comportamiento en dominios ajenos a Wikipedia: no disponibles en la información proporcionada; un modelo de embeddings no «alucina» texto, pero puede ordenar mal imágenes candidatas.
- El pipeline no está declarado en el Hub y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene verificar la reproducibilidad de los pesos antes de integrarlo en producción.
- No se proporcionan requisitos de cuantización ni herramientas de despliegue alternativas (GGUF, ONNX, TensorRT); la única vía documentada es `open_clip`.

## Enlaces

- Hugging Face: https://huggingface.co/yuriilaba/ukrainian-visual-wsd-clip
- Código de entrenamiento: https://github.com/YuriiLaba/ukrainian-visual-wsd
- Artículo (CoNLL 2026): https://aclanthology.org/2026.conll-main.29.pdf
- DOI del artículo: 10.18653/v1/2026.conll-main.29
- Datasets: `yuriilaba/sensewiki-ua` y `yuriilaba/ra-wiki-ua` (Hugging Face)
- Backbone: https://huggingface.co/laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k
