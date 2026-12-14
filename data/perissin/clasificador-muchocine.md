# perissin/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido por ajuste fino (fine-tuning) del modelo base mrm8488/electricidad-base-discriminator, un ELECTRA de tipo base entrenado en espanol. Lo desarrolla el usuario perissin y esta publicado en Hugging Face bajo la libreria transformers. El modelo resuelve una tarea de clasificacion de textos, presumiblemente relacionados con critica o informacion cinematografica dado el nombre "muchocine", aunque la model card no especifica las etiquetas ni el dataset de entrenamiento.

Se trata de un modelo pequeno (109.854.725 parametros, aproximadamente 0,4 GB en el repositorio) que puede ejecutarse en hardware modesto. Su relevancia es limitada: cuenta con cero descargas y cero likes, la model card es en gran medida autogenerada y no documenta el dataset, las etiquetas ni los usos previstos. El autor declara una precision del 99,43 % sobre el conjunto de evaluacion, aunque sin contexto sobre la composicion de dicho conjunto.

La arquitectura subyacente es ELECTRA, un transformer encoder con discriminacion de tokens sustituidos en lugar de enmascaramiento clasico. El contexto maximo no esta documentado en la informacion disponible, aunque el modelo base ELECTRA suele operar con 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, base discriminator) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mrm8488/electricidad-base-discriminator, un ELECTRA base en espanol. ELECTRA emplea un esquema de preentrenamiento con un generador que sustituye tokens y un discriminador que debe detectar cuales han sido reemplazados, lo que resulta mas eficiente en computo que el enmascaramiento clasico. Sobre esta base se aplico un ajuste fino supervisado para clasificacion de texto.

Los hiperparametros documentados son: learning rate 5e-05, batch de entrenamiento y evaluacion de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 epocas. El entrenamiento consta de 1308 pasos. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, las etiquetas de clasificacion ni si hubo RLHF o DPO (no aplicable en una tarea de clasificacion supervisada). Las versiones de framework declaradas son Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto: el pipeline declarado es text-classification, con salida de etiquetas y puntuaciones de probabilidad.
- Especializacion tematica: por el nombre, orientado a textos de tematica cinematografica (criticas o resenas), aunque las etiquetas concretas no estan documentadas.
- Generacion de texto: no soportada; es un encoder discriminativo, no un modelo causal.
- Razonamiento, codigo y matematicas: no soportados como capacidades generativas.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no documentadas; el modelo base esta entrenado en espanol.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Clasificacion de criticas cinematograficas: el modelo puede asignar una etiqueta (por ejemplo, sentimiento positivo o negativo) a resenas de peliculas, adecuado por su ajuste fino sobre textos de ese dominio segun el nombre del modelo.
- Moderacion o filtrado de resenas: util para clasificar comentarios de usuarios en plataformas de cine y descartar o priorizar contenidos segun la etiqueta predicha.
- Etiquetado automatico de corpus: permite anotar grandes volumenes de textos con un coste de inferencia bajo gracias a sus 110 millones de parametros.
- Enrutamiento de consultas en atencion al cliente: clasificar mensajes entrantes en categorias tematicas antes de derivarlos a un agente o a otro sistema.
- Analisis de opinion a escala: procesar lotes de resenas para agregar estadisticas de sentimiento por pelicula o plataforma.
- Componente en pipelines de NLP: usar el modelo como etapa de clasificacion dentro de un pipeline mayor (por ejemplo, extraccion de entidades seguida de clasificacion de la resena).

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion, sin especificar su composicion ni las metricas por clase:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0292 |
| Accuracy | 0,9943 |

Evolucion durante el entrenamiento:

| Training loss | Epoca | Paso | Validation loss | Accuracy |
|---|---|---|---|---|
| 0,7002 | 1,0 | 654 | 0,1284 | 0,9678 |
| 0,0963 | 2,0 | 1308 | 0,0292 | 0,9943 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision completa (fp32) para 110 millones de parametros; menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers con pipeline de text-classification, endpoints compatibles (tag endpoints_compatible), ONNX Runtime y cuantizacion estandar de PyTorch. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de milisegundos por muestra en GPU y throughput alto en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perissin/clasificador-muchocine | 109,8 M | no disponible | Clasificacion de texto (cine) | no disponible | Hugging Face, 0 descargas |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA en espanol | no disponible | Hugging Face (modelo base) |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT en espanol | no disponible en esta ficha | Hugging Face, ampliamente usado |

La comparativa con alternativas especificas de clasificacion de resenas cinematograficas en espanol no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: no documenta dataset, etiquetas, usos previstos ni limitaciones, lo que impide evaluar su validez fuera del conjunto de evaluacion del autor.
- Precision del 99,43 % sin contexto: no se conoce el tamano ni la composicion del conjunto de evaluacion, por lo que la cifra puede no ser representativa.
- Riesgo de sobreajuste: con solo 2 epocas y un dataset no documentado, el rendimiento en dominios distintos al de entrenamiento es incierto.
- Sesgos: no documentados; al derivar de un modelo base en espanol, puede heredar sesgos del corpus de preentrenamiento.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea con entradas fuera de distribucion.
- Limitaciones de contexto e idioma: no documentadas; el modelo base esta orientado al espanol.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base antes de un despliegue en produccion.
- Sin adopcion: cero descargas y cero likes, sin evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perissin/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
