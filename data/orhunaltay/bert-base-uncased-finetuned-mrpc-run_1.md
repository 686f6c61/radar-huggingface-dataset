# orhunaltay/bert-base-uncased-finetuned-mrpc-run_1

## Resumen

`orhunaltay/bert-base-uncased-finetuned-mrpc-run_1` es un ajuste fino (fine-tuning) del modelo `google-bert/bert-base-uncased` para clasificacion de pares de frases, concretamente sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. Lo publica el usuario de Hugging Face orhunaltay como artefacto derivado de un entrenamiento con la libreria `Trainer` de Transformers, y su interes es acotado: se trata de una reproduccion experimental de un clasico de la evaluacion de modelos de lenguaje, no de un modelo de proposito general.

El modelo conserva la arquitectura BERT base original (encoder transformer bidireccional de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion) y anade una cabeza de clasificacion binaria sobre el token `[CLS]`. Con 109.483.778 parametros, su funcion es determinar si dos frases son parafrasis semantica o no. Esto lo situa en la categoria de modelos de embeddings y clasificacion de frases, no en la de generacion de texto.

Es relevante ahora unicamente como referencia pedagogica o como linea base en experimentos de clasificacion de pares de frases: el autor declara una precision de 0,7917 y una perdida de validacion de 0,5077 tras dos epocas de entrenamiento. No hay publicacion asociada, ni descripcion de dataset, ni analisis de sesgos, por lo que debe tratarse como un checkpoint de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (BERT base) con cabeza de clasificacion |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; admite cuantizacion a int8/fp16 via herramientas externas) |
| Idiomas soportados | ingles (modelo base uncased); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base: 12 capas de transformer encoder, 768 dimensiones ocultas, 12 cabezas de atencion y 110 millones de parametros, con tokenizacion WordPiece en minusculas (uncased). Sobre la salida del token `[CLS]` se aplica una capa densa con dos clases (parafrasis / no parafrasis). El modelo base fue preentrenado por Google con los objetivos masked language modeling y next sentence prediction sobre BookCorpus y Wikipedia en ingles.

El ajuste fino se realizo con `Trainer` de Transformers durante 2 epocas, con learning rate 2e-5, batch de entrenamiento y evaluacion de 128, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8) y scheduler lineal. El autor no especifica el dataset de entrenamiento (la model card indica "unknown dataset"), aunque por el nombre y la metrica (accuracy sobre MRPC) se deduce que se uso la particion MRPC de GLUE. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional. Las versiones declaradas son Transformers 5.25.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion binaria de pares de frases: determina si dos oraciones son parafrasis semantica.
- Extraccion de embeddings de frase a partir del estado oculto de `[CLS]` o de la media de tokens.
- Clasificacion de texto de una sola secuencia (si se reformatea la entrada como par).
- No soporta generacion de texto, razonamiento multi-paso ni tool calling.
- No soporta function calling ni uso como agente.
- Capacidad multilingue limitada al ingles (modelo uncased entrenado en ingles).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Deteccion de duplicados en bases de conocimiento: comparar pares de titulos o descripciones de articulos para marcar candidatos a fusion, usando la probabilidad de la clase parafrasis como puntuacion.
- Deduplicacion de preguntas frecuentes en un chatbot: emparejar la consulta del usuario con la FAQ canonica y redirigir a la respuesta existente cuando la probabilidad supera un umbral.
- Linea base en experimentos de similitud semantica: servir como referencia de comparacion frente a modelos de embeddings modernos (Sentence-BERT, E5) en tareas de parafrasis.
- Filtrado de pares en pipelines de datos: descartar pares de frases casi identicas antes de alimentar un modelo mayor, reduciendo coste de anotacion.
- Evaluacion de calidad de traducciones o resumenes: comprobar si la salida conserva el significado de la referencia comparando pares de frases.
- Docencia y practicas de fine-tuning: ejemplo reproducible de ajuste de BERT sobre GLUE con hiperparametros documentados.

## Benchmarks y rendimiento

La model card declara resultados de validacion durante el entrenamiento (no resultados de test sobre el split oficial de GLUE):

| Metrica | Epoca 1 (step 29) | Epoca 2 (step 58) |
|---|---|---|
| Validation loss | 0,5213 | 0,5077 |
| Accuracy | 0,7549 | 0,7917 |

El model-index no contiene resultados adicionales (lista vacia). No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 440 MB de VRAM (109 M parametros x 4 bytes), mas overhead de activaciones.
- Inferencia en fp16/bf16: aproximadamente 220 MB de VRAM.
- Inferencia en int8: aproximadamente 110 MB de VRAM.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (el tag `text-embeddings-inference` esta presente), ONNX Runtime, o servidores tipo TGI/vLLM (soporte de clasificacion limitado en vLLM).
- Latencia y throughput: no disponibles en la informacion proporcionada; en una GPU moderna se espera del orden de milisegundos por lote pequeno, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BERT base fine-tuned MRPC) | 109,5 M | 512 | Clasificacion de pares (parafrasis) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-MRPC` | 109,5 M | 512 | Clasificacion de pares (parafrasis) | Apache 2.0 | Hugging Face |
| `google-bert/bert-base-uncased` (base sin ajustar) | 110 M | 512 | MLM / NSP (no clasificacion directa) | Apache 2.0 | Hugging Face |
| `sentence-transformers/paraphrase-MiniLM-L6-v2` | ~22,7 M | 256 | Embeddings de frase / similitud | Apache 2.0 | Hugging Face |

La comparacion de rendimiento con las alternativas no esta disponible en la informacion proporcionada; el autor no publica cifras frente a otros checkpoints MRPC.

## Limitaciones y advertencias

- El autor no documenta el dataset de entrenamiento ("unknown dataset"), lo que impide verificar la procedencia de los datos y el cumplimiento de sus condiciones de uso.
- Precision de validacion de 0,7917, inferior a la de checkpoints MRPC bien establecidos; no es adecuada como solucion de produccion sin una evaluacion adicional.
- Riesgo de sobreajuste al split de validacion: solo 58 pasos de entrenamiento y sin resultados de test independientes.
- Sesgos: hereda los sesgos del corpus de preentrenamiento de BERT (BookCorpus y Wikipedia en ingles), no analizados por el autor.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en la clasificacion de parafrasis.
- Limitacion idiomatica: solo ingles; el tokenizador uncased ignora mayusculas y puede perder informacion en textos con nombres propios.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de BERT base conviene revisar las condiciones del modelo original (tambien Apache 2.0).
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orhunaltay/bert-base-uncased-finetuned-mrpc-run_1
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Paper original de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Benchmark GLUE (Wang et al., 2018): https://arxiv.org/abs/1804.07461
- Documentacion de Transformers: https://huggingface.co/docs/transformers
