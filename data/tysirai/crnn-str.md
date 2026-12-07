# tysirai/CRNN-STR

## Resumen

CRNN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai. Se trata de una red neuronal convolucional recurrente (CRNN, convolutional recurrent neural network) de pequeno tamano, con 8.333.861 parametros, disenada para transcribir texto a partir de imagenes de recortes de palabras. El modelo se distribuye bajo licencia MIT y se ha entrenado sobre el dataset sintetico MJSynth, segun los metadatos de la model card.

El modelo resuelve una tarea acotada y bien definida: dada una imagen de una palabra, producir la cadena de caracteres correspondiente. Es relevante para pipelines de OCR y digitalizacion documental donde se necesita un componente ligero y rapido de reconocimiento de palabras, en lugar de un modelo multimodal de proposito general. Su tamano reducido (poco mas de 8 millones de parametros) lo hace candidato a despliegue en CPU o en GPUs de gama baja.

La arquitectura CRNN combina capas convolucionales para extraer caracteristicas visuales con una capa recurrente para modelar la secuencia de caracteres, y habitualmente se entrena con la funcion de perdida CTC. El autor declara resultados en varios benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y subconjuntos de Union14M-L), aunque dichos resultados no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) para reconocimiento de texto en escena |
| Parametros totales | 8.333.861 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CRNN descrito en el paper arXiv:1507.05717 (Shi, Bai y Yao, 2015): una pila de capas convolucionales que actua como extractor de caracteristicas visuales, seguida de una capa recurrente que modela la secuencia de caracteres y de una capa de salida entrenada con la funcion de perdida CTC (Connectionist Temporal Classification). Este diseno permite reconocer secuencias de longitud variable sin necesidad de segmentar previamente los caracteres, lo que simplifica el pipeline de inferencia.

Segun los metadatos disponibles, el entrenamiento se ha realizado sobre el dataset sintetico MJSynth, que contiene millones de imagenes de palabras generadas por ordenador con variaciones de fuente, color, fondo y transformaciones geometricas. No se dispone de informacion sobre el numero exacto de tokens o muestras utilizadas, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de aumento de datos adicionales, ajuste fino supervisado o entrenamiento con datos reales. Tampoco se documenta el uso de RLHF, DPO ni innovaciones tecnicas especificas mas alla de la propia arquitectura CRNN.

## Capacidades

- Reconocimiento de texto en escena a partir de imagenes de recortes de palabras (image-to-text).
- Transcripcion de cadenas de caracteres alfanumericos en ingles (segun los benchmarks declarados, basados en datasets de texto latino).
- Inferencia ligera: con 8,3 millones de parametros, el modelo es adecuado para entornos con recursos limitados.
- No dispone de soporte de tool calling ni de function calling: es un modelo de vision especializado, no un modelo de lenguaje.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No se documentan capacidades multilingues mas alla del conjunto de caracteres del entrenamiento.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni otras capacidades multimodales.
- La capacidad de deteccion de texto no esta incluida: el modelo asume que la imagen de entrada ya contiene una palabra recortada.

## Casos de uso

- Digitalizacion de documentos escaneados: integrado en un pipeline de OCR tras un detector de texto, el modelo transcribe cada recorte de palabra y permite reconstruir el contenido de facturas, formularios o libros escaneados. Su tamano reducido facilita el procesamiento por lotes en CPU.
- Lectura de matriculas y senalizacion: en sistemas de vision industrial o de trafico, el modelo puede reconocer caracteres en recortes de placas o carteles, siempre que el texto sea predominantemente horizontal y bien delimitado.
- Extraccion de texto en aplicaciones moviles: al ser un modelo de 8,3 millones de parametros en safetensors, puede desplegarse en dispositivos con recursos limitados para tareas de lectura de etiquetas, tickets o documentos capturados con la camara.
- Automatizacion de archivo y clasificacion documental: el texto reconocido en cada recorte alimenta un clasificador posterior que etiqueta documentos por contenido, reduciendo la intervencion manual en gestoria y administracion.
- Preprocesado para sistemas RAG sobre documentos fisicos: la transcripcion de recortes de palabras permite convertir imagenes de documentos en texto indexable, que despues se incorpora a un indice de recuperacion.
- Control de calidad en impresion y etiquetado: el modelo puede verificar que el texto impreso en un envase o etiqueta coincide con el esperado, comparando la transcripcion con la cadena de referencia.
- Investigacion en reconocimiento de texto: sirve como linea base ligera para experimentos academicos que comparan arquitecturas CRNN con modelos basados en transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La metrica "1 - NED" corresponde a uno menos la distancia de edicion normalizada.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 80,20 | 92,46 |
| SVT | 82,07 | 93,51 |
| IC03 | 83,60 | 91,04 |
| IC13 | 81,83 | 90,81 |
| IC15 | 59,85 | 81,84 |
| SVTP | 66,67 | 85,61 |
| CUTE80 | 59,38 | 79,35 |
| SVHN | 30,69 | 31,44 |
| COCO-Text-V2 (valid) | 41,51 | 62,22 |
| TextZoom | 72,16 | 85,18 |
| Union14M-L curve | 3,83 | 33,97 |
| Union14M-L multi-oriented | 0,51 | 6,33 |
| Union14M-L artistic | 19,11 | 63,77 |

Los resultados son solidos en datasets de texto horizontal y relativamente controlado (IC03, SVT, IIIT5K, IC13), pero caen de forma acusada en escenarios dificiles: texto multi-orientado (0,51 % de word accuracy), curvo (3,83 %) y artistico (19,11 %). El rendimiento en SVHN es especialmente bajo (30,69 %), lo que sugiere dificultades con texto numerico en escenas naturales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32), dado el tamano de 8,3 millones de parametros; en la practica puede ejecutarse en CPU sin problema.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden servir.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles o sistemas embebidos.
- Opciones de despliegue: al tratarse de un modelo con libreria propia (`tysirai`) y pesos en safetensors, el despliegue depende del codigo del autor; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje. Es previsible su uso mediante PyTorch directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja por imagen en CPU y practicamente despreciable en GPU.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos CRNN en la informacion proporcionada. Como referencia cualitativa, los modelos de reconocimiento de texto en escena basados en transformers (por ejemplo, TrOCR o PARSeq) suelen tener decenas o cientos de millones de parametros y mejores resultados en benchmarks dificiles, mientras que CRNN-STR apuesta por la ligereza. No se han publicado comparaciones directas verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CRNN-STR (tysirai) | 8,3 M | no aplica | MIT | Hugging Face |
| TrOCR (Microsoft) | no disponible en esta ficha | no aplica | MIT | Hugging Face |
| PARSeq | no disponible en esta ficha | no aplica | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta entrenado unicamente con MJSynth (datos sinteticos); no se documenta ajuste fino con datos reales, lo que puede explicar el bajo rendimiento en escenarios naturales como SVHN o Union14M-L.
- Rendimiento muy limitado en texto multi-orientado, curvo y artistico, segun los propios resultados declarados por el autor.
- No se especifican los idiomas ni el juego de caracteres soportado; los benchmarks sugieren texto latino en ingles.
- Riesgo de alucinacion y de errores de transcripcion en imagenes de baja calidad, con ruido o con fuentes poco comunes.
- Los resultados de benchmarks no estan verificados de forma independiente (`verified: false`); deben tomarse como declaraciones del autor.
- La licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento figura como "unknown" en la model card, lo que conviene revisar antes de un despliegue en produccion.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; su unico uso previsto es el reconocimiento de texto en imagenes.
- El repo tiene un tamano de 0.0 GB y muy pocas descargas (74), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CRNN-STR
- Paper de referencia de la arquitectura CRNN: https://arxiv.org/abs/1507.05717
- Resultados del leaderboard del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset de entrenamiento MJSynth: no disponible como enlace directo en la informacion proporcionada
