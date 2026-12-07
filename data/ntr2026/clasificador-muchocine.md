# ntr2026/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido por fine-tuning del modelo base mrm8488/electricidad-base-discriminator, un transformer de tipo Electra preentrenado en espanol. Lo desarrolla el usuario ntr2026 y se publica en Hugging Face con la libreria transformers. El problema que aborda es la clasificacion automatica de textos, presumiblemente resenas o contenidos relacionados con la web Muchocine, aunque la model card no detalla la taxonomia de clases ni la naturaleza exacta del dataset de entrenamiento.

El modelo cuenta con 109.854.725 parametros totales y un tamano de repositorio de 0,4 GB, lo que lo situa en la gama base de Electra (aproximadamente 110 millones de parametros). Al ser un modelo discriminador, no esta disenado para generacion de texto libre sino para tareas de clasificacion supervisada. La model card reporta una precision del 99,80 % en el conjunto de evaluacion, aunque sin especificar la composicion de dicho conjunto.

Su relevancia es limitada y muy especifica: se trata de un artefacto de fine-tuning con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas explicitados. Resulta util unicamente como referencia para quien necesite un clasificador de dominio concreto entrenado sobre Electra en espanol, y no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (transformer discriminador, base) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base preentrenado en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre mrm8488/electricidad-base-discriminator, un Electra base entrenado en espanol. Electra emplea un esquema de preentrenamiento discriminativo: un generador produce tokens sustituidos y un discriminador aprende a detectar cuales son originales y cuales reemplazados, lo que permite entrenar con senal densa en todas las posiciones en lugar de solo en las enmascaradas. El resultado es un encoder eficiente para tareas de comprension y clasificacion.

El fine-tuning se realizo con el Trainer de transformers durante 3 epocas, con learning rate 5e-05, batch de entrenamiento y evaluacion de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. El step final de entrenamiento fue 1962 (654 pasos por epoca). La perdida de validacion descendio de 0,0411 en la epoca 1 a 0,0151 en la epoca 2 y 0,0120 en la epoca 3, con precision estabilizada en 0,9980 desde la segunda epoca. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, algo esperable en un clasificador supervisado. Las versiones de framework declaradas son Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto supervisada: asigna una etiqueta a una secuencia de entrada; la taxonomia concreta de clases no esta documentada.
- Comprension lectora a nivel de encoder: adecuado para tareas de sentence classification, sentimiento o categorizacion de documentos.
- Procesamiento de espanol: hereda el preentrenamiento en castellano del modelo base Electricidad.
- No soporta generacion de texto: es un discriminador, no un modelo causal.
- No dispone de tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- Capacidades multilingues: no documentadas; el modelo base es monolingue en espanol.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de resenas de cine: el modelo puede etiquetar resenas de la web Muchocine segun la taxonomia con la que fue entrenado, aprovechando su fine-tuning especifico de dominio y su precision reportada del 99,80 % en evaluacion.
- Moderacion de comentarios: integrado en un pipeline de transformers, puede filtrar o categorizar comentarios de usuarios en plataformas de contenido audiovisual en espanol.
- Enrutamiento de tickets de soporte: como clasificador ligero de 110 millones de parametros, puede asignar categorias a mensajes entrantes con baja latencia en CPU o GPU de gama baja.
- Analisis de sentimiento en castellano: reutilizable como base para sentiment analysis si la taxonomia de clases del modelo coincide con polaridad positiva, negativa o neutra.
- Etiquetado de catalogos editoriales: clasificacion de sinopsis y fichas de peliculas por genero o tematica en bases de datos de contenido.
- Filtrado previo en pipelines RAG: uso como clasificador de relevancia o dominio para descartar documentos antes de pasarlos a un modelo generativo de mayor coste.
- Experimentacion academica: punto de partida para comparar estrategias de fine-tuning sobre Electra en espanol con un checkpoint reproducible (semilla 42, hiperparametros documentados).

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados. Los unicos datos disponibles son los de validacion durante el entrenamiento, declarados por el autor:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Perdida de entrenamiento | 0,5896 | 0,0494 | 0,0124 |
| Perdida de validacion | 0,0411 | 0,0151 | 0,0120 |
| Precision (accuracy) | 0,9919 | 0,9980 | 0,9980 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,85 M de parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica, menos de 2 GB.
- En fp16: alrededor de 0,22 GB para pesos; en int8, unos 0,11 GB.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060 6 GB, RTX 3060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU de datacenter (A100, H100) innecesarias para este tamano; solo tendrian sentido para throughput masivo por lotes.
- Opciones de despliegue: transformers con pipeline de text-classification, TorchServe, ONNX Runtime, o exportacion a GGUF para llama.cpp si se convierte el encoder. vLLM y TGI estan orientados a modelos generativos y no son la via natural para un discriminador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, es esperable un throughput alto en CPU y muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,85 M | no disponible | Clasificacion de texto (es) | no disponible | Hugging Face, 0 descargas |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Encoder base espanol | no disponible en esta ficha | Hugging Face, modelo base |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Encoder base espanol | no disponible en esta ficha | Hugging Face, ampliamente usado |
| RoBERTa-base BNE (Plan TL) | ~125 M | 512 tokens | Encoder base espanol | no disponible en esta ficha | Hugging Face |

La comparacion se limita al modelo base y a encoders espanoles de tamano equivalente; no hay datos de rendimiento del clasificador frente a alternativas porque el autor no publica evaluacion comparativa.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones vacias ("More information needed"): no se documenta el dataset, la taxonomia de clases ni el uso previsto.
- La precision del 99,80 % corresponde a un conjunto de evaluacion no descrito; no es extrapolable a datos reales sin validacion propia.
- Riesgo alto de sobreajuste al dominio Muchocine: el rendimiento fuera de ese dominio puede degradarse de forma significativa.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- No se declaran idiomas soportados; el modelo base es de espanol, por lo que el uso en otras lenguas no esta garantizado.
- Sesgos conocidos: no documentados; al heredar el preentrenamiento de Electricidad, puede arrastrar sesgos del corpus espanol de origen (procedencia, genero, registro).
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Artefacto con cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- Las versiones de framework declaradas (Transformers 5.24.0, PyTorch 2.14.1) son considerablemente mas recientes que las habituales; conviene verificar compatibilidad al cargar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntr2026/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
