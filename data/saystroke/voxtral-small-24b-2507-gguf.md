# Saystroke/voxtral-small-24b-2507-gguf

## Resumen

Saystroke/voxtral-small-24b-2507-gguf es una redistribución en formato GGUF (cuantización Q8_0) del modelo mistralai/Voxtral-Small-24B-2507, un modelo de reconocimiento automático del habla (ASR) con 24.261.827.088 parámetros (24,3B) y licencia Apache 2.0. El paquete lo publica el usuario Saystroke como parte de su catálogo de modelos de voz para su aplicación de transcripción local, y está pensado para ejecutarse con el runtime transcribe.cpp.

El modelo resuelve la transcripción de audio a texto en ocho idiomas (en, fr, de, es, it, pt, nl, hi) con detección automática de idioma y capacidad de traducción. Su relevancia radica en que ofrece una alternativa de inferencia local para transcripción de alta calidad (1,56% de WER en LibriSpeech test-clean según mediciones upstream) sin depender de APIs en la nube.

El repositorio ocupa 25,8 GB y contiene un único archivo GGUF Q8_0 con SHA-256 verificado. En el momento de la consulta registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de audio de Mistral AI; detalles de arquitectura no especificados en la informacion disponible) |
| Parametros totales | 24.261.827.088 (24,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, hi (8 codigos de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Lo unico documentado es que el modelo deriva de mistralai/Voxtral-Small-24B-2507, un modelo de Mistral AI orientado a reconocimiento de voz, y que esta version concreta es una conversion a GGUF realizada por handy-computer y redistribuida sin cambios por Saystroke.

La unica innovacion tecnica documentada en esta ficha es el formato de empaquetado: cuantizacion Q8_0 para ejecucion con transcribe.cpp, pensada para inferencia local en el equipo del usuario. El modelo soporta deteccion automatica del idioma y traduccion, segun la model card. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 8 idiomas: ingles, frances, aleman, espanol, italiano, portugues, neerlandes e hindi.
- Deteccion automatica del idioma del audio.
- Traduccion (segun la model card; no se detalla el par origen-destino ni el alcance).
- Transcripcion posterior a la grabacion ("transcription after recording"), integrada en el flujo de la aplicacion Saystroke.
- Inferencia totalmente local en el ordenador del usuario.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No se menciona modo de razonamiento (thinking) ni etiquetas think en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte grabaciones de audio en texto en ocho idiomas con deteccion automatica de idioma, lo que permite procesar llamadas multilingues sin configuracion manual por idioma.
- Subtitulado y actas de clases o conferencias: al ejecutarse en local con transcribe.cpp, permite transcribir material sensible (clases, sesiones clinicas, reuniones internas) sin enviar audio a servicios en la nube.
- Flujos de trabajo de periodismo y entrevistas: transcripcion de entrevistas grabadas en espanol, frances, italiano o portugues con una sola instancia del modelo, reduciendo el coste frente a APIs por minuto.
- Atencion al cliente con analitica de llamadas: transcripcion por lotes de grabaciones de soporte para alimentar busquedas y analisis de calidad, aprovechando que el modelo corre en hardware propio.
- Accesibilidad: generacion de transcripciones de audio para personas con discapacidad auditiva en entornos sin conexion o con requisitos de privacidad.
- Traduccion de contenido audiovisual: la capacidad de traduccion declarada permite generar versiones en otro idioma de grabaciones, aunque no se documenta el alcance ni la calidad de esta funcion.
- Archivado y busqueda de notas de voz: conversion de grabaciones personales o corporativas a texto indexable ejecutando el modelo en estacion de trabajo.

## Benchmarks y rendimiento

Unicos datos disponibles (mediciones upstream del cuantizado, no reproducidas independientemente por Saystroke):

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,56% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros conjuntos de evaluacion ASR multilingue. La model card advierte de que las puntuaciones deben compararse sobre el mismo idioma y conjunto de test.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q8_0 pesa 25,81 GB; para cargarlo completo en GPU se necesitan aproximadamente 26-30 GB de VRAM, mas memoria adicional para el motor transcribe.cpp y los buffers de audio (segun advierte la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 (48 GB). En GPUs de 24 GB (RTX 4090, RTX 3090) el modelo Q8_0 no cabe completo y requeriria descarga parcial a RAM o una cuantizacion menor no publicada en este repo.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB o menos en Q8_0; seria viable en CPU con RAM suficiente o en configuraciones con offload.
- Opciones de despliegue: transcribe.cpp (runtime declarado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/voxtral-small-24b-2507-gguf (Q8_0) | 24,3B | no disponible | WER 1,56% en LibriSpeech test-clean (upstream) | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| mistralai/Voxtral-Small-24B-2507 (original) | 24,3B | no disponible | referencia upstream del cuantizado | Apache 2.0 | Pesos originales en Hugging Face |
| handy-computer/Voxtral-Small-24B-2507-gguf | 24,3B | no disponible | mismas mediciones upstream | Apache 2.0 | GGUF en Hugging Face (origen de esta redistribucion) |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de WER proceden de mediciones upstream y no han sido reproducidas de forma independiente por Saystroke.
- Solo se publica la cuantizacion Q8_0; no hay variantes mas ligeras (Q4, Q5) en este repositorio, lo que limita el despliegue en GPUs de consumo.
- El modelo base tiene su propia licencia (Apache 2.0), separada de la licencia MIT de la aplicacion Saystroke; hay que verificar el cumplimiento de ambas al redistribuir.
- La model card no detalla sesgos conocidos, riesgo de alucinacion en transcripcion, ni limitaciones de duracion de audio o de contexto.
- La capacidad de traduccion se menciona pero no se documenta su alcance ni su calidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Al ser una redistribucion sin cambios de otro GGUF, la integridad depende del SHA-256 publicado: `ab0964350131990a364dca53e3cac5f4d9cc176dce2f273066be3ef71e252fb2` para `Voxtral-Small-24B-2507-Q8_0.gguf`.
- El tamaño en disco (25,81 GB) no incluye la memoria adicional del motor y de los buffers de audio, que deben presupuestarse aparte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/voxtral-small-24b-2507-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/voxtral-small-24b-2507-gguf/resolve/main/Voxtral-Small-24B-2507-Q8_0.gguf?download=true
- Licencia en el repo: https://huggingface.co/Saystroke/voxtral-small-24b-2507-gguf/blob/main/LICENSE
- Creditos en el repo: https://huggingface.co/Saystroke/voxtral-small-24b-2507-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/mistralai/Voxtral-Small-24B-2507
- Conversion GGUF de origen (handy-computer): https://huggingface.co/handy-computer/Voxtral-Small-24B-2507-gguf/blob/3b85044238d7d73b0063c54ee6d0754b5f061795/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
