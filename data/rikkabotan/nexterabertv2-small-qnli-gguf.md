# RikkaBotan/NexteraBERTv2-small-qnli-gguf

## Resumen

NexteraBERTv2-small-qnli-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-small-qnli, un modelo encoder de tipo BERT afinado para clasificacion de secuencias (sequence classification) y publicado por el autor independiente RikkaBotan. El modelo base tiene 62.002.200 parametros y esta orientado a tareas de inferencia de relaciones textuales (el sufijo "qnli" sugiere ajuste fino sobre el conjunto QNLI de GLUE, aunque la model card no lo detalla explicitamente).

Se distribuye en seis archivos GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) que cubren desde F32 sin cuantizar (240 MiB) hasta Q4_K_M (44,2 MiB). La particularidad tecnica es que estos archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que no cargan en `llama-server` ni en `llama-embedding`; requieren el script `nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

Es relevante para desarrolladores que necesitan un clasificador de texto muy ligero (menos de 50 MiB en Q4_K_M) con precision practicamente identica al modelo en fp32 (90,80 frente a 91,20 en F1/accuracy sobre 500 ejemplos de validacion) y con licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 62.002.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml, cuantizacion compatible con llama.cpp pero arquitectura no soportada por llama.cpp) |
| Tamano del repositorio | 0,6 GB |
| Libreria | gguf |
| Pipeline | text-classification |
| Modelo base | RikkaBotan/NexteraBERTv2-small-qnli |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia NexteraBERTv2 con 62 millones de parametros, afinado para clasificacion de secuencias. La model card no proporciona detalles sobre el numero de capas, dimensiones de atencion, numero de tokens de entrenamiento ni composicion del dataset de preentrenamiento o ajuste fino.

La innovacion tecnica relevante de esta publicacion no esta en la arquitectura del modelo sino en el proceso de cuantizacion: los archivos GGUF se generan con la herramienta NexteraBERTv2.cpp y solo cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K (Q6_K, Q5_K_M, Q4_K_M) requieren filas con un numero de pesos multiplo de 256, y las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada archivo es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline `text-classification`).
- Inferencia de relaciones entre pares de frases, ya que el tokenizador admite dos oraciones como entrada ("first sentence", "second sentence").
- Ejecucion como encoder enmascarado (masked positions) segun la metodologia de evaluacion descrita en la model card.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Clasificacion de pares de frases para deteccion de implicacion textual (NLI): el modelo acepta dos oraciones en el tokenizador y devuelve logits de clasificacion, lo que permite construir un clasificador de relacion entre frases con un archivo Q4_K_M de 44,2 MiB.
- Filtrado de duplicados y near-duplicates en pipelines de datos: al ser un encoder de 62M de parametros, puede ejecutarse en CPU sobre lotes grandes para puntuar pares de textos y descartar candidatos redundantes antes de un procesamiento mas costoso.
- Enrutamiento de consultas en sistemas RAG: clasificar si una pregunta y un fragmento recuperado son compatibles antes de pasar el contexto al modelo generador, reduciendo alucinaciones por contexto irrelevante.
- Moderacion y etiquetado de contenido en ingles: la cabeza de clasificacion permite adaptar el modelo a categorias binarias o multiclase con un ajuste fino ligero sobre el checkpoint cuantizado.
- Servicio de inferencia en entornos sin GPU: el archivo Q4_K_M (44,2 MiB) y el Q8_0 (67,1 MiB) caben en memoria RAM minima y pueden desplegarse en contenedores pequenos o dispositivos edge.
- Evaluacion de calidad en pipelines de anotacion: usar la prediccion del modelo como preetiqueta para revisores humanos en tareas de clasificacion de pares de frases, con la ventaja de que la precision del Q4_K_M (90,80) apenas difiere del fp32 (91,20).
- Prototipado rapido de clasificadores: cargar el GGUF con `load_model` de NexteraBERTv2.cpp y ejecutar inferencia en PyTorch sin necesidad de descargar los pesos completos del modelo base.

## Benchmarks y rendimiento

La model card publica una comparativa de precision entre el modelo en fp32 y cada archivo cuantizado, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 91,20 | - | - |
| F32 | 91,20 | 100,00 | 1,0000 |
| F16 | 91,20 | 100,00 | 1,0000 |
| Q8_0 | 91,20 | 100,00 | 1,0000 |
| Q6_K | 91,40 | 99,80 | 0,9998 |
| Q5_K_M | 91,20 | 99,60 | 0,9996 |
| Q4_K_M | 90,80 | 99,20 | 0,9982 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos. El archivo Q4_K_M ocupa 44,2 MiB en disco; F32 ocupa 240,0 MiB. La carga en PyTorch anade el overhead del runtime, pero el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, etc.) e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, porque estas herramientas no reconocen la arquitectura NexteraBERTv2. El unico camino documentado es cargar el GGUF mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-small-qnli-gguf | 62,0 M | No disponible | CC-BY-SA-4.0 | GGUF | Hugging Face |
| NexteraBERTv2-small-qnli (base) | 62,0 M | No disponible | CC-BY-SA-4.0 | PyTorch (safetensors presumible) | Hugging Face |
| BERT-base (referencia de la familia) | 110 M | 512 tokens (tipico) | Apache 2.0 | PyTorch / GGUF via conversiones | Hugging Face |
| DistilBERT-base | 66 M | 512 tokens (tipico) | Apache 2.0 | PyTorch / ONNX | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles; su uso con textos en castellano u otros idiomas producira resultados poco fiables.
- Compatibilidad de despliegue: los archivos GGUF no cargan en llama.cpp, llama-server, llama-embedding, Ollama, vLLM ni TGI. Requieren el script Python de NexteraBERTv2.cpp, lo que limita su integracion en stacks estandar.
- Licencia CC-BY-SA-4.0: permite uso comercial pero impone atribucion y compartir-igual; las obras derivadas deben distribuirse bajo la misma licencia. Conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Riesgo de alucinacion: al ser un encoder de clasificacion, no genera texto, pero sus etiquetas pueden ser incorrectas en dominios fuera de la distribucion de entrenamiento.
- Sesgos: no se documentan analisis de sesgo en la model card; al estar entrenado presumiblemente con datos en ingles, puede heredar sesgos de esos corpus.
- Contexto: la longitud maxima de contexto no esta documentada en la informacion disponible, lo que impide garantizar el comportamiento con secuencias largas.
- Soporte comunitario: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor es un investigador independiente; no hay garantia de mantenimiento ni de soporte.
- Metodologia de evaluacion: las cifras de precision se calculan sobre 500 ejemplos de validacion con posiciones enmascaradas, no sobre un benchmark publico estandar, por lo que no son directamente comparables con resultados de GLUE u otros conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
