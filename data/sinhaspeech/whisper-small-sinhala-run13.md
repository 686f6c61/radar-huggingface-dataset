# SinhaSpeech/whisper-small-sinhala-run13

## Resumen

whisper-small-sinhala-run13 es un ajuste fino completo del modelo openai/whisper-small para reconocimiento automatico del habla (ASR) en sinhala (සිංහල), desarrollado por el proyecto SinhaSpeech. El objetivo es cubrir una de las lenguas con menos recursos en el ecosistema ASR: el sinhala, hablado por unos 17 millones de personas en Sri Lanka, apenas representado en los corpus multilingues de Whisper. El modelo parte de la arquitectura encoder-decoder transformer de Whisper con 241,7 millones de parametros y una ventana de audio de 30 segundos por segmento.

La relevancia de esta publicacion es doble. Por un lado, ofrece un WER del 17,08 % y un CER del 4,55 % sobre un conjunto de test de 15.860 muestras, cifras que lo sitúan como un punto de partida utilizable para transcripcion en sinhala. Por otro, forma parte de una serie de experimentos documentados publicamente (run11, run12, run13) que permiten trazar la evolucion de las decisiones de entrenamiento, algo poco habitual en ajustes finos de lenguas de bajos recursos.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para tareas de transcripcion de audio a texto en sinhala dentro de pipelines de ASR. No incorpora capacidades multimodales ni de razonamiento mas alla de la transcripcion; es un modelo especializado y de tamano contenido, desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a int8/fp16 mediante herramientas externas) |
| Idiomas soportados | sinhala (si) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de openai/whisper-small, un transformer encoder-decoder con atencion estandar y una ventana de entrada de 30 segundos de audio convertido a espectrograma mel. No se introducen cambios arquitectonicos: se reutiliza la arquitectura original y se reentrena el conjunto de pesos en bf16 sobre datos en sinhala.

El entrenamiento se realizo sobre el split stratified_v6 del dataset SinhaSpeech/sinhala-asr-data-v6, con aproximadamente 117.000 muestras de entrenamiento y divisiones disjuntas por hablante para evitar filtraciones. Se uso un learning rate de 3e-5 con decaimiento lineal, batch size de 64 y 7 epocas, con el mejor checkpoint en la epoca 5 (WER de validacion del 20,24 %). El hardware empleado fue una AMD Instinct MI300X con ROCm 6.2. Como aumentacion de datos se aplicaron SpecAugment y perturbaciones de ruido, estiramiento temporal y tono, cada una con probabilidad 0,2. La model card indica que la epoca adicional respecto a run11 no aporto mejoras, ya que el mejor checkpoint se alcanzo antes de la ultima epoca; el mejor resultado del proyecto corresponde a run12 (WER 15,52 % con lr=8,56e-5 y scheduler coseno).

## Capacidades

- Transcripcion de audio a texto en sinhala, con salida de texto plano.
- Reconocimiento de habla continua en segmentos de hasta 30 segundos.
- Manejo de audio con ruido moderado y variaciones de velocidad y tono gracias a la aumentacion durante el entrenamiento.
- Segmentacion implicita por marcas de tiempo de Whisper (capacidad heredada del modelo base, no verificada especificamente en este ajuste).
- No soporta tool calling ni function calling.
- No incorpora modo de razonamiento extendido ni etiquetas think.
- No soporta vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al sinhala; el resto de idiomas del modelo base no se ha preservado de forma garantizada tras el ajuste fino.

## Casos de uso

- Transcripcion de reuniones y entrevistas en sinhala: el modelo convierte grabaciones de hasta 30 segundos por segmento en texto, adecuado para actas y resumenes posteriores con contexto de habla continua.
- Subtitulado automatico de contenido audiovisual en sinhala: integrado en un pipeline que segmenta el audio y pasa cada fragmento al modelo, permite generar subtitulos con un CER del 4,55 %, util para plataformas de video locales.
- Atencion al cliente en centros de llamadas: transcripcion de conversaciones telefonicas en sinhala para analisis de calidad y busqueda de texto en grabaciones, con la ventaja de un modelo de 241 millones de parametros desplegable en infraestructura modesta.
- Documentacion clinica y administrativa dictada: conversion de notas de voz en sinhala a texto para su posterior revision humana, aprovechando el bajo CER en texto sinhala.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones para anotacion y entrenamiento de modelos posteriores, dado que el proyecto publica sus splits y resultados de forma abierta.
- Accesibilidad: transcripcion en tiempo casi real de discursos y clases en sinhala para personas con discapacidad auditiva, desplegable en servidores con GPU de consumo.
- Archivado y busqueda de audio: indexacion de archivos de audio historicos en sinhala mediante transcripcion por lotes, con la licencia Apache 2.0 como ventaja para uso institucional.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de SinhaSpeech/sinhala-asr-data-v6 (15.860 muestras). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| WER (test) | 17,08 % |
| CER (test) | 4,55 % |
| WER (validacion, mejor checkpoint, epoca 5) | 20,24 % |

Comparativa interna de la serie de experimentos del proyecto (datos de la model card):

| Run | Configuracion | WER test |
|---|---|---|
| run11 | 6 epocas, misma configuracion | 16,38 % |
| run12 | lr=8,56e-5, scheduler coseno | 15,52 % |
| run13 | 7 epocas, lr=3e-5 lineal | 17,08 % |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (241,7 millones de parametros) mas el overhead de activaciones y del procesador de audio; en la practica, entre 2 y 4 GB segun el framework y el tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y AMD Instinct MI300X (empleada en el entrenamiento).
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores, asi como en GPUs integradas con suficiente memoria compartida para lotes pequenos.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition, faster-whisper (conversion a CTranslate2), whisper.cpp (requiere conversion a GGML), vLLM con soporte de audio segun version, y servidores tipo TGI si admiten el pipeline ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 241 millones de parametros, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER sinhala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SinhaSpeech/whisper-small-sinhala-run13 | 241,7 M | 30 s | 17,08 % (test propio) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s | no disponible para sinhala | Apache 2.0 | Hugging Face |
| SinhaSpeech/whisper-small-sinhala-run12 | 241,7 M | 30 s | 15,52 % (test propio) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR especificos para sinhala en la informacion proporcionada, por lo que la comparativa se limita a la familia Whisper y a los runs del mismo proyecto.

## Limitaciones y advertencias

- El WER del 17,08 % implica que aproximadamente una de cada seis palabras se transcribe de forma incorrecta; no es adecuado para produccion sin revision humana en contextos de alta precision (legal, medico).
- Los resultados no estan verificados de forma independiente (campo verified: false en el model-index) y proceden de un unico conjunto de test del propio proyecto.
- El modelo solo cubre sinhala; no se garantiza el rendimiento en otros idiomas del Whisper original tras el ajuste fino.
- Riesgo de alucinacion en segmentos de audio con silencio, ruido extremo o habla no sinhala, comportamiento heredado de Whisper.
- La ventana de 30 segundos obliga a segmentar audios largos, lo que puede introducir errores en los cortes.
- Sesgos no documentados: no se han publicado analisis de sesgo por genero, dialecto o region; el dataset puede no representar toda la variacion dialectal del sinhala.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de desplegarlo.
- El modelo es un experimento de una serie (run13) y el propio autor indica que run12 obtiene mejor WER; para produccion conviene evaluar run12 antes que run13.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SinhaSpeech/whisper-small-sinhala-run13
- Modelo base: https://huggingface.co/openai/whisper-small
- Proyecto SinhaSpeech: https://huggingface.co/SinhaSpeech
- Historial de experimentos: https://huggingface.co/SinhaSpeech/whisper-small-sinhala-experiments
- Run12 (mejor WER del proyecto): https://huggingface.co/SinhaSpeech/whisper-small-sinhala-run12
- Dataset de entrenamiento: https://huggingface.co/datasets/SinhaSpeech/sinhala-asr-data-v6
