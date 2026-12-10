# sil-ai/wav2vec2-bloom-speech-bam

## Resumen

wav2vec2-bloom-speech-bam es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) dentro del proyecto Bloom Speech, una iniciativa orientada a crear sistemas de voz para lenguas de bajos recursos. El modelo esta especializado en la lengua bambara (codigo ISO 639-3: bam), hablada principalmente en Mali, y se distribuye con acceso restringido en Hugging Face.

Tecnicamente se trata de un ajuste fino (fine-tuning) de la arquitectura wav2vec2 sobre el conjunto de datos bloom_speech, un corpus multilingue de habla disenado especificamente para idiomas con pocos datos disponibles. El modelo se publico originalmente en junio de 2022 y se ha actualizado hasta diciembre de 2026, lo que indica cierto mantenimiento del artefacto.

Su relevancia radica en que cubre una lengua africana con escasisimos recursos ASR comerciales, y lo hace con un WER declarado del 35,9 % y un CER del 10,93 % en el conjunto de test. No es un modelo de proposito general: es una herramienta vertical para transcripcion de audio en bambara, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de audio de entrada; wav2vec2 procesa ventanas de audio, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bam (bambara), bm |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors / pytorch (repositorio de 17,7 GB, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un encoder transformer que opera sobre caracteristicas acusticas extraidas por una pila de capas convolucionales a partir de la forma de onda de audio en bruto. Se ha obtenido mediante fine-tuning supervisado sobre el corpus bloom_speech, un dataset multilingue de voz orientado a lenguas de bajos recursos, en la particion correspondiente al bambara (bam).

La model card no detalla el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documenta el uso de RLHF ni de decodificacion especulativa, algo por otra parte esperable en un modelo ASR de esta generacion. El entrenamiento se realizo con la libreria transformers y se registra como generated_from_trainer, lo que sugiere un flujo estandar de Hugging Face Trainer con seguimiento via tensorboard.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) en lengua bambara.
- Salida de transcripcion a nivel de caracter y de palabra, segun la configuracion de decodificacion.
- Procesamiento de audio en bruto muestreado (tipicamente a 16 kHz), sin necesidad de pipeline de caracteristicas externo.
- Compatibilidad con la API de transformers (pipeline automatic-speech-recognition) y con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acustico.
- No tiene capacidades multilingues mas alla del bambara; no traduce ni genera texto libre.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de entrevistas y encuestas de campo en Mali: el modelo convierte grabaciones de audio en texto bambara, lo que permite digitalizar y analizar respuestas de estudios sociologicos o de salud publica sin depender de transcriptores humanos.
- Subtitulado y documentacion de material audiovisual en bambara: util para radios comunitarias, ONG y archivos linguisticos que necesitan indexar o buscar contenido hablado.
- Preservacion linguistica: generacion de corpus escritos a partir de grabaciones orales para alimentar diccionarios, gramaticas y materiales educativos en bambara.
- Asistentes de voz de bajo coste para servicios publicos: integrado en un pipeline ASR + reglas o LLM, puede servir para consultas telefonicas automatizadas en zonas con baja alfabetizacion en frances.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible (WER 35,9 %) para comparar nuevas tecnicas de adaptacion a lenguas africanas.
- Accesibilidad: transcripcion automatica de audios para personas con discapacidad auditiva en comunidades bambarahablantes.
- Analisis de contenido en redes sociales y medios: conversion de audio a texto para monitorizacion de discursos o estudios de opinion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Speech Recognition | Bloom Speech bam | Test WER | 35,9 |
| Speech Recognition | Bloom Speech bam | Test CER | 10,93 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 17,7 GB, lo que sugiere pesos en fp32. Una cuantizacion a fp16 reduciria el requisito aproximadamente a la mitad, pero no se documenta.
- GPU recomendadas: no disponible. Por el tamano del repositorio, se requiere al menos una GPU con 16-24 GB para cargar los pesos en fp32; una RTX 3090 o RTX 4090 podria ser suficiente en fp16.
- Cabe en GPU consumer: probablemente si en modelos con 24 GB o mas, aunque no esta confirmado por el autor.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp ni Ollama (no aplicables a wav2vec2 en la practica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Parametros | Contexto | WER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wav2vec2-bloom-speech-bam | bambara | no disponible | no aplica | 35,9 | other (gated) | Hugging Face, acceso restringido |
| Alternativas ASR multilingues (p. ej. Whisper) | multilingue | no disponible en la informacion | no aplica | no disponible | no disponible | no disponible |
| Otros modelos Bloom Speech | varias lenguas de bajos recursos | no disponible | no aplica | no disponible | other | Hugging Face |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso libre inmediato.
- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; es imprescindible revisar el acuerdo antes de integrarlo en produccion.
- WER del 35,9 %: un tercio de las palabras pueden salir mal transcritas; no es adecuado para transcripcion literal sin revision humana.
- Especifico de una sola lengua: no funciona en castellano ni en otras lenguas; usarlo fuera del bambara producira salidas sin sentido.
- Posibles sesgos derivados del corpus bloom_speech: dominios, acentos y registros limitados; el rendimiento puede degradarse con audio ruidoso, dialectos o habla espontanea no representada.
- Riesgo de alucinacion en el sentido ASR: el modelo puede generar texto plausible pero incorrecto en segmentos de silencio o ruido.
- Sin documentacion sobre cuantizacion ni sobre latencia, lo que complica la planificacion de despliegues en produccion.
- Fecha de creacion en 2022: puede estar por detras de modelos ASR mas recientes en calidad, aunque la actualizacion del repositorio en 2026 sugiere mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-bam
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI: https://huggingface.co/sil-ai
- Documentacion de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Proyecto Bloom Speech (referencia del autor): no disponible en la informacion proporcionada.
