# rvaswani/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan

## Resumen

El modelo `rvaswani/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan` es un clasificador de audio basado en la arquitectura Audio Spectrogram Transformer (AST), obtenido mediante ajuste fino del checkpoint `MIT/ast-finetuned-audioset-10-10-0.4593` sobre el conjunto de datos GTZAN, un corpus de referencia para clasificación de generos musicales compuesto por 1000 fragmentos de audio de 30 segundos distribuidos en 10 clases. Lo publica el usuario rvaswani en Hugging Face con licencia BSD-3-Clause.

El modelo resuelve una tarea concreta: asignar una etiqueta de genero musical a un clip de audio. Con 86.196.490 parametros totales (aproximadamente 86,2 millones) y un repositorio de 3,8 GB en formato safetensors, es un modelo ligero dentro del ecosistema de transformers, pensado para inferencia en pipeline de `audio-classification`. Su relevancia practica radica en que parte de un backbone preentrenado en AudioSet (527 clases de eventos sonoros), lo que le aporta representaciones acusticas generales que luego se especializan en los 10 generos de GTZAN.

La model card es escasa: el autor no documenta la descripcion del modelo, los usos previstos ni la composicion del conjunto de evaluacion, y la model card indica explicitamente "More information needed" en varias secciones. Los unicos datos verificables son la metrica declarada (accuracy de 0,85 en GTZAN, marcada como no verificada) y los hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST) |
| Parametros totales | 86.196.490 (~86,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio tipo espectrograma; el modelo base AST usa ventanas de ~10 s con 128 mel bins) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Dataset de ajuste | marsyas/gtzan |
| Modelo base | MIT/ast-finetuned-audioset-10-10-0.4593 |
| Tamano del repositorio | 3,8 GB |
| Libreria | transformers |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un Audio Spectrogram Transformer: un transformer tipo ViT que opera directamente sobre parches de un espectrograma mel en lugar de sobre pixeles de imagen. El checkpoint base `MIT/ast-finetuned-audioset-10-10-0.4593` fue preentrenado en AudioSet con 527 clases de eventos acusticos, y este modelo lo ajusta finamente sobre GTZAN para la tarea de clasificacion de generos musicales. El numero de parametros (86,2 M) es coherente con la variante estandar de AST.

El ajuste fino se realizo con los siguientes hiperparametros declarados en la model card: learning rate de 5e-05, batch de entrenamiento de 8 con acumulacion de gradientes de 2 (batch efectivo de 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 100 pasos de warmup, 10 epocas, semilla 42 y entrenamiento con AMP nativo. Se registran 57 pasos por epoca (570 pasos totales). No se documenta el numero de tokens de audio, la composicion exacta del dataset ni si hubo tecnicas de aumento de datos o regularizacion adicionales. El framework declarado es Transformers 5.25.0, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de audio en 10 clases de genero musical (las clases de GTZAN: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock).
- Extraccion de representaciones acusticas a partir de espectrogramas mel, heredadas del preentrenamiento en AudioSet.
- Inferencia via pipeline `audio-classification` de transformers, con salida de etiquetas y puntuaciones de probabilidad.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- No dispone de capacidades multilingues ni de vision, audio generativo o modo de razonamiento extendido.

## Casos de uso

- Etiquetado automatico de bibliotecas musicales: dado un catalogo de pistas, el modelo asigna un genero a cada clip, lo que permite organizar y filtrar colecciones sin intervencion manual. Es adecuado por su tamano reducido y su entrenamiento especifico en GTZAN.
- Clasificacion de genero en plataformas de streaming: integrado como etapa de preprocesado en un pipeline de recomendacion, aporta una etiqueta de genero por fragmento de audio que alimenta sistemas de filtrado colaborativo.
- Analisis de contenido en radio y podcasts musicales: permite segmentar emisiones por genero para generar estadisticas de programacion o detectar cambios de bloque musical.
- Investigacion en music information retrieval (MIR): sirve como baseline reproducible para experimentos de clasificacion de genero, con hiperparametros documentados y una metrica de referencia de 0,85 de accuracy.
- Moderacion y curaduria de contenido: en plataformas de subida de audio, puede usarse para etiquetar automaticamente el genero de las pistas y aplicar reglas de catalogo o de derechos.
- Educacion y demostraciones: por su tamano contenido y su integracion directa en transformers, es util para talleres y prototipos de clasificacion de audio en CPU o GPU de gama baja.
- Preetiquetado para anotacion humana: genera etiquetas iniciales sobre grandes volumenes de audio que luego revisa un anotador, reduciendo el coste del etiquetado manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metrica no verificada):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Audio Classification | GTZAN (marsyas/gtzan) | Accuracy | 0,85 |
| Audio Classification | GTZAN (marsyas/gtzan) | Loss (evaluacion) | 0,3920 |

Evolucion del entrenamiento declarada (seleccion de epocas):

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1 | 57 | 0,7279 | 0,6027 | 0,83 |
| 4 | 228 | 0,1101 | 0,5379 | 0,85 |
| 7 | 399 | 0,0576 | 0,3717 | 0,89 |
| 10 | 570 | 0,0003 | 0,3920 | 0,85 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de audio distintos de GTZAN.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 350 MB para los pesos (86,2 M de parametros), mas el espacio de activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 175 MB para los pesos, mas activaciones.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para throughput alto: A100, H100 o L4 para procesar grandes volumenes de audio en paralelo; para uso individual, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: pipeline de transformers, Hugging Face Inference Endpoints, TorchServe o un servidor FastAPI propio. No se documentan variantes GGUF para llama.cpp ni soporte en Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rvaswani/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan | 86,2 M | espectrograma mel (AST) | 0,85 (declarada) | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 (modelo base) | ~86 M | espectrograma mel (AST) | no disponible (preentrenado en AudioSet, no en GTZAN) | BSD-3-Clause | Hugging Face |
| Otros ajustes de AST sobre GTZAN | ~86 M | espectrograma mel (AST) | no disponible | variable | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de alternativas comparables sobre GTZAN, por lo que la comparativa de rendimiento se limita al modelo base.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no documenta usos previstos, limitaciones, composicion del dataset ni sesgos, lo que dificulta evaluar su idoneidad en produccion.
- La metrica de accuracy (0,85) esta marcada como no verificada en el model-index; conviene reproducirla antes de confiar en ella.
- GTZAN es un dataset pequeno (1000 clips, 10 clases) y con problemas conocidos de duplicados y etiquetas ruidosas en la literatura de MIR; el rendimiento real en audio fuera de distribucion puede degradarse.
- El modelo solo distingue 10 generos musicales; no clasifica eventos sonoros generales ni generos fuera de esa lista.
- Riesgo de sobreajuste: la training loss cae a 0,0003 en la epoca 10 mientras la validation loss repunta desde 0,3717 (epoca 7) hasta 0,3920, lo que sugiere que el checkpoint final no es el mejor punto de validacion.
- No se documentan sesgos culturales o de representacion del dataset; al ser GTZAN un corpus de musica occidental, la clasificacion de generos no occidentales sera probablemente deficiente.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso, pero conviene revisar las condiciones del modelo base y del dataset GTZAN, que pueden tener sus propias restricciones.
- No hay soporte documentado para cuantizacion, exportacion a ONNX o despliegue en runtimes ligeros, lo que limita su uso en entornos embebidos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rvaswani/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
