# tadiecool29/MTL-FullF-TuneUnNorm-afriteva_v2_base-joint

## Resumen

MTL-FullF-TuneUnNorm-afriteva_v2_base-joint es un modelo de lenguaje encoder-decoder de tipo T5, afinado a partir de castorini/afriteva_v2_base, un modelo multilingue orientado a lenguas africanas. Lo ha publicado el usuario tadiecool29 en Hugging Face bajo licencia Apache 2.0. El modelo resuelve una tarea concreta: clasificacion y generacion de etiquetas para dos tareas de procesamiento de lenguaje natural en amharico, deteccion de postura (stance detection) y analisis de sentimiento (sentiment analysis), mediante un entrenamiento multi-tarea (MTL).

La relevancia del modelo es acotada pero clara: ofrece un punto de partida afinado y evaluado para tareas de analisis de opinion en amharico, un idioma con escasa cobertura en modelos genericos. Con 428.850.432 parametros, se trata de un modelo de tamano medio que puede ejecutarse en hardware modesto y que hereda la tokenizacion y el vocabulario multilingue del modelo base.

Conviene subrayar que el autor no documenta el dataset de entrenamiento, los idiomas exactos soportados ni los casos de uso previstos; la model card es en gran parte autogenerada por el Trainer de Transformers. Por tanto, la ficha se apoya en los hiperparametros y las metricas de evaluacion declaradas por el autor, y marca como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) |
| Parametros totales | 428.850.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF no publicada) |
| Idiomas soportados | no disponible (el tag de la model card indica amharico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | castorini/afriteva_v2_base |
| Tarea | text2text-generation (clasificacion multietiqueta y generacion) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un T5 completo (no MoE) de 428.850.432 parametros, derivado de castorini/afriteva_v2_base mediante fine-tuning completo (full fine-tuning) y entrenamiento multi-tarea conjunto (el sufijo "joint" sugiere que ambas tareas se entrenan de forma simultanea en un solo objetivo). El nombre "UnNorm" no se explica en la model card; no hay informacion disponible sobre si se refiere a la ausencia de normalizacion en las etiquetas o a alguna variante del preprocesado.

El procedimiento de entrenamiento consta de 10 epocas con batch total de 32 (batch 8 x 4 pasos de acumulacion), learning rate 0,0003, scheduler coseno con 300 pasos de warmup, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-08), semilla 42 y label smoothing de 0,1. Se ejecutaron 1.890 pasos de entrenamiento. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO (no aplicable en un modelo de este tipo). Las versiones de framework declaradas son Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Generacion de texto condicionada a tarea (text2text) para producir etiquetas de sentimiento y postura en amharico.
- Deteccion de postura (stance detection): clasificacion de la posicion del autor respecto a un tema o afirmacion.
- Analisis de sentimiento: clasificacion de polaridad con metricas macro F1 declaradas.
- Entrenamiento multi-tarea: un unico modelo cubre ambas tareas de forma conjunta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el unico idioma etiquetado es el amharico.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Moderacion de comentarios en amharico: el modelo puede clasificar la postura y el sentimiento de comentarios de usuarios en plataformas sociales, aprovechando las metricas de stance (accuracy 0,7132) y sentiment (accuracy 0,7045) declaradas.
- Analisis de opinion en redes sociales: procesamiento por lotes de publicaciones en amharico para extraer polaridad y posicion respecto a temas de actualidad.
- Monitorizacion de reputacion de marca: clasificacion automatica de menciones en amharico para detectar sentimiento negativo y escalar casos criticos.
- Investigacion en PLN de lenguas africanas: el modelo sirve como linea base afinada y reproducible (semilla 42, hiperparametros documentados) para experimentos de stance detection y sentiment analysis en amharico.
- Etiquetado asistido de datos: generacion de etiquetas preliminares sobre corpus no anotados para acelerar la anotacion humana, con revision posterior dado el nivel de exact match (0,5561).
- Analisis de encuestas y feedback: clasificacion de respuestas abiertas en amharico para agregar sentimiento y postura en informes de satisfaccion.
- Filtrado previo en pipelines de contenido: uso como clasificador ligero (menos de 500 M de parametros) antes de modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

El autor declara resultados en el conjunto de evaluacion (no se especifica su composicion). No hay resultados en el model-index (lista vacia), por lo que se reproducen unicamente las metricas de la model card.

| Metrica | Valor (epoca 10) | Mejor valor observado |
|---|---|---|
| Loss (evaluacion) | 1,6766 | 1,6766 (epoca 9-10) |
| Exact match | 0,5561 | 0,5623 (epoca 6) |
| Sentiment accuracy | 0,7045 | 0,7095 (epoca 4) |
| Sentiment macro F1 | 0,6968 | 0,7002 (epoca 4) |
| Stance accuracy | 0,7132 | 0,7170 (epoca 8) |
| Stance macro F1 | 0,7166 | 0,7209 (epoca 8) |
| Avg macro F1 | 0,7067 | 0,7092 (epoca 8) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB de pesos (428,85 M de parametros x 4 bytes), mas overhead de activaciones y tokenizador; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: en torno a 0,9 GB de pesos, mas overhead; cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB de VRAM o mas; tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline text2text-generation), Text Generation Inference (el tag text-generation-inference y endpoints_compatible estan presentes), y exportacion a ONNX o llama.cpp no documentada.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 428 M de parametros, la inferencia es rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para realizar una comparativa cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma familia o categoria.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MTL-FullF-TuneUnNorm-afriteva_v2_base-joint | 428,85 M | no disponible | apache-2.0 | Afinado multi-tarea para amharico (stance y sentiment) |
| castorini/afriteva_v2_base (modelo base) | no disponible | no disponible | no disponible | Modelo multilingue africano sin afinar para estas tareas |
| mT5-base | ~580 M | 512 tokens (tipico) | apache-2.0 | Modelo multilingue generico; requiere afinado para amharico |
| AfriBERTa / AfroXLMR | variable | 512 tokens (tipico) | variable | Modelos encoder-only para lenguas africanas; no generativos |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: no se conoce su composicion, tamano ni procedencia, lo que impide evaluar sesgos y cobertura.
- Riesgo de alucinacion y de etiquetas incorrectas: el exact match es 0,5561, por lo que aproximadamente el 44 % de las salidas no coincide exactamente con la referencia; no debe usarse sin revision en decisiones criticas.
- Rendimiento moderado: las metricas macro F1 rondan 0,70, insuficiente para aplicaciones de alta precision sin validacion adicional.
- Cobertura linguistica limitada: solo se etiqueta el amharico; no hay evidencia de funcionamiento en otras lenguas, incluido el castellano.
- Longitud de contexto no especificada: se desconoce el maximo de tokens de entrada; el modelo base T5 suele limitarse a 512 tokens, pero no se confirma.
- Sesgos conocidos: no documentados por el autor; la ausencia de informacion sobre el corpus impide descartar sesgos de dominio o de anotacion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base castorini/afriteva_v2_base.
- Model card incompleta: secciones de descripcion, usos previstos y datos de entrenamiento marcadas como "More information needed"; el modelo no debe tratarse como listo para produccion sin evaluacion propia.
- Fecha de creacion futura (2026-12-04) en los metadatos: inconsistencia que sugiere metadatos no revisados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/MTL-FullF-TuneUnNorm-afriteva_v2_base-joint
- Modelo base: https://huggingface.co/castorini/afriteva_v2_base
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentacion de T5 en Transformers: https://huggingface.co/docs/transformers/model_doc/t5
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
