# rkd0702/indic-climate-stance-muril

## Resumen

El modelo `rkd0702/indic-climate-stance-muril` es un clasificador de texto en tres clases (Favour, Against, None) para deteccion de postura respecto a la afirmacion "el cambio climatico y el calentamiento global son una preocupacion seria". Lo desarrolla el grupo J03 de la asignatura CSET 346 (Natural Language Processing) de Bennett University, y esta disenado especificamente para comentarios de redes sociales en hindi, bengali, hinglish, banglish e ingles.

Tecnicamente es un fine-tuning del encoder `google/muril-base-cased` (familia BERT), con 237.558.531 parametros almacenados en safetensors. MuRIL es un modelo multilingue de Google preentrenado especificamente con corpus de lenguas indic, lo que justifica su eleccion para esta tarea frente a mBERT o XLM-R. El resultado reportado por el autor es un Macro-F1 de 0.6657 y una exactitud del 68,29 % sobre el conjunto de evaluacion.

Su relevancia es acotada pero concreta: cubre un nicho poco atendido (analisis de discurso climatico en lenguas indic) con licencia MIT, lo que permite uso comercial sin restricciones. No es un modelo generativo ni de razonamiento: es un clasificador de secuencia de tres etiquetas, pensado para integrarse en pipelines de moderacion, monitorizacion de redes o estudios de opinion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), base `google/muril-base-cased` |
| Parametros totales | 237.558.531 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de MuRIL base, 512 tokens como maximo estandar de BERT, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; admite cuantizacion dinamica via PyTorch y conversion a ONNX/GGUF no documentada) |
| Idiomas soportados | hi (hindi), bn (bengali), en (ingles); el autor menciona ademas hinglish y banglish |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion sobre el encoder MuRIL base, que emplea una arquitectura transformer tipo BERT con atencion bidireccional y un cabezal lineal de tres salidas sobre el token `[CLS]`. MuRIL se preentreno con tecnicas de enmascaramiento y traduccion transliterada para lenguas indic, lo que le da robustez ante texto romanizado (hinglish, banglish) que otros modelos multilingues manejan peor.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos o balanceo de clases. Tampoco se documenta si hubo ajuste de hiperparametros mas alla del fine-tuning estandar, ni se especifica el split train/validation/test. El unico dato cuantitativo de evaluacion publicado es el Macro-F1 (0.6657) y la exactitud (68,29 %), lo que sugiere un conjunto de evaluacion con desbalanceo de clases moderado (el Macro-F1 penaliza mas las clases minoritarias que la exactitud).

## Capacidades

- Clasificacion de texto en tres clases: `Favour`, `Against` y `None`.
- Deteccion de postura respecto a una afirmacion fija sobre cambio climatico (no es configurable sin reentrenamiento).
- Manejo de texto en hindi (devanagari), bengali (bengali script), ingles, y presumiblemente texto romanizado (hinglish, banglish) segun la model card.
- Procesamiento de comentarios cortos de redes sociales, incluidos emojis (la model card incluye ejemplos con emojis).
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Moderacion de comentarios climaticos en plataformas de noticias o redes sociales en hindi y bengali: el modelo etiqueta cada comentario como favorable, negacionista o neutro, permitiendo priorizar la revision humana de contenido negacionista o desinformador.
- Monitorizacion de discurso publico para ONG y organismos climaticos: agregacion de la distribucion de posturas por region o por periodo temporal a partir de comentarios recogidos de redes sociales.
- Investigacion academica en ciencias sociales y comunicacion: clasificacion a escala de corpus de comentarios en lenguas indic para estudiar la evolucion del escepticismo climatico.
- Enrutamiento en sistemas de atencion ciudadana: clasificar mensajes entrantes sobre medio ambiente y derivar los que expresan escepticismo a un equipo especializado en comunicacion cientifica.
- Filtrado previo en pipelines de analisis de sentimiento mas amplios: usar la etiqueta `None` para descartar comentarios fuera de tema (por ejemplo, partes meteorologicos) antes de aplicar modelos mas costosos.
- Analisis de campanas de concienciacion: medir el cambio en la proporcion de comentarios `Favour` antes y despues de una campana, con la salvedad de que el modelo solo detecta postura respecto a una afirmacion fija.
- Investigacion sobre desinformacion climatica en comunidades diasporicas: el soporte de hinglish y banglish permite procesar texto romanizado frecuente en Twitter/X e Instagram.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0.6657 | no especificado en la model card |
| Exactitud (accuracy) | 68,29 % | no especificado en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con lineas base como mBERT o XLM-R fine-tuneados sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,95 GB solo para pesos, mas activaciones y overhead de runtime; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en FP16: aproximadamente 0,5 GB de pesos; inferencia viable en GPUs integradas y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequenos. Para throughput alto, una T4, L4 o RTX 3060 en adelante es mas que suficiente.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 2060, RTX 4090) y en Apple Silicon via MPS.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (el repo esta marcado como `endpoints_compatible` y `text-embeddings-inference`), ONNX Runtime, o exportacion a GGUF para llama.cpp (no documentada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput de cientos a miles de peticiones por segundo en GPU moderna con batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Uso |
|---|---|---|---|---|---|
| rkd0702/indic-climate-stance-muril | 237,6 M | no disponible | hi, bn, en | MIT | Clasificacion de postura climatica |
| google/muril-base-cased | 237,6 M | 512 tokens (estandar BERT) | 17 lenguas indic + en | Apache 2.0 | Encoder base, sin fine-tuning para esta tarea |
| bert-base-multilingual-cased (mBERT) | 178 M | 512 tokens | 104 idiomas | Apache 2.0 | Encoder base; requiere fine-tuning para postura |
| xlm-roberta-base | 278 M | 512 tokens | 100 idiomas | MIT | Encoder base; requiere fine-tuning para postura |

La comparacion directa de rendimiento con alternativas fine-tuneadas para la misma tarea no esta disponible, ya que el autor no publica lineas base. La ventaja principal frente a los encoders genericos es que ya viene ajustado para la tarea y para el dominio indic, con licencia MIT.

## Limitaciones y advertencias

- El Macro-F1 de 0.6657 y la exactitud de 68,29 % indican un rendimiento moderado; no es adecuado para decisiones automatizadas sin revision humana.
- La tarea esta fijada a una unica afirmacion ("el cambio climatico y el calentamiento global son una preocupacion seria"); cambiar la afirmacion requiere reentrenamiento.
- No se documenta el dataset de entrenamiento, su procedencia, tamano ni el metodo de anotacion, lo que impide evaluar sesgos de etiquetado.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si hay riesgo de falsos positivos y negativos, especialmente en comentarios ironicos, mixtos o que expresan posturas ambiguas.
- Cobertura limitada a hindi, bengali, ingles y variantes romanizadas; otros idiomas indic (tamil, telugu, marathi, etc.) no estan soportados.
- El modelo se publico en el contexto de una asignatura universitaria (CSET 346), sin proceso de revision por pares ni validacion externa documentada.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- El limite de contexto no esta confirmado en la model card; se asume el estandar de 512 tokens de BERT, insuficiente para documentos largos.
- No se ha validado el rendimiento en dominios distintos de redes sociales (prensa, literatura cientifica, transcripciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkd0702/indic-climate-stance-muril
- Modelo base MuRIL: https://huggingface.co/google/muril-base-cased
- Paper de MuRIL (Khanuja et al., 2021): https://arxiv.org/abs/2103.10730
- Repositorio de MuRIL en GitHub: https://github.com/google-research/multilingual-t5 (referencia de la familia; el repositorio especifico de MuRIL no esta enlazado en la model card)
- Bennett University: https://www.bennett.edu.in/
