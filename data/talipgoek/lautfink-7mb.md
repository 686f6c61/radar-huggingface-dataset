# talipgoek/lautfink-7mb

## Resumen

Lautfink es un modelo de reconocimiento automatico del habla (ASR) en aleman desarrollado por el usuario de Hugging Face talipgoek, disenado para funcionar integramente en local y sin conexion sobre CPU. Su propuesta principal es el tamano: el conjunto de pesos ocupa 7,20 MB, lo que permite ejecutar transcripcion de voz en dispositivos con recursos muy limitados mediante un runner escrito en Rust, sin dependencias de Python ni acceso a red en tiempo de ejecucion.

El modelo deriva de freyavoice/miskal-en mediante ajuste fino y evalua su rendimiento sobre el conjunto de test oficial de Multilingual LibriSpeech en aleman, donde declara un 13,94 % de WER y un 5,75 % de CER. La arquitectura combina un encoder con pesos compartidos entre dos pasadas, una cabeza CTC de seis bloques y un modelo de lenguaje aleman de 4 bits que guia la busqueda por haz.

Su relevancia actual reside en la combinacion de licencia permisiva Apache 2.0, huella de memoria minima (27,92 MB de pico fisico segun el autor) y velocidad de 35,2 veces tiempo real en CPU, lo que lo situa como candidato para transcripcion embebida en aplicaciones de escritorio, sistemas empotrados o entornos con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder con pesos compartidos entre dos pasadas (looped encoder de Freya Miskal) + cabeza CTC de seis bloques con caracteristicas de antes y despues de ambas pasadas; decodificacion guiada por LM aleman de 4 bits |
| Parametros totales | No disponible (el autor solo publica el tamano de los pesos: 7,20 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de entrada entre 32 ms y 40 s por clip en modo archivo) |
| Tipos de cuantizacion | Pesos cuantizados; LM de decodificacion en 4 bits; variante adicional de 6,52 MB de archivos instalados |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio se ensambla con `assemble.sh`; el runner consume un directorio `model`) |

## Arquitectura y entrenamiento

Lautfink reutiliza el looped encoder de Freya Miskal (freyavoice/miskal-en): la misma pila de capas se ejecuta dos veces compartiendo pesos entre pasadas. Para la variante alemana, una cabeza CTC de seis bloques combina las caracteristicas extraidas antes y despues de las dos pasadas del encoder, y un modelo de lenguaje aleman cuantizado a 4 bits guia la busqueda por haz durante la decodificacion. El modelo base declarado por el autor es freyavoice/miskal-en, sobre el que se aplica ajuste fino.

Los datos de evaluacion proceden de Multilingual LibriSpeech en aleman, un corpus de audiolibros. No se especifica en la model card el numero de tokens de audio, la composicion exacta del conjunto de entrenamiento, ni si hubo tecnicas de optimizacion como RLHF o DPO (no aplicables habitualmente a ASR). La innovacion tecnica destacada es la combinacion de peso reducido extremo (7,2 MB), cuantizacion a 4 bits del LM de decodificacion y un runtime nativo en Rust que opera sobre WAV de 16 kHz mono y PCM en streaming.

## Capacidades

- Transcripcion de voz en aleman a texto en minusculas y sin puntuacion.
- Entrada de audio por archivo WAV (16 kHz mono, entre 32 ms y 40 s por clip).
- Transcripcion en directo o streaming mediante `--live`, con modo `--realtime` de reproduccion de audio de archivo y modo `--live -` para PCM de 16 bits con signo y orden de bytes little-endian.
- Salida incremental en JSON por lineas durante la transcripcion en directo, actualizando el campo `segment` hasta que `final` es verdadero.
- Ejecucion offline y on-device en CPU, sin Python ni acceso a red en tiempo de ejecucion.
- No dispone de soporte de tool calling, agentes, vision, audio bidireccional ni modos de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Transcripcion embebida en aplicaciones de escritorio: el modelo ocupa 7,20 MB y puede integrarse con el runner Rust en binarios nativos para dictado local de notas de voz en aleman sin depender de servicios externos.
- Sistemas empotrados y dispositivos IoT con arquitectura ARM o x86 de bajos recursos: el pico de memoria fisica declarado es de 27,92 MB y la inferencia funciona en CPU con dos hilos, lo que permite desplegarlo en hardware sin GPU.
- Procesamiento por lotes de audiolibros o grabaciones largas: a 35,2 veces tiempo real en un Apple M6 Mac mini con dos hilos (24,3 minutos transcritos en 41,3 segundos), resulta adecuado para transcribir archivos de audio completos sin servidores dedicados.
- Subtitulado y transcripcion de reuniones en directo con requisitos de privacidad: el modo streaming `--live` con salida JSON incremental (mediana de tiempo hasta el primer texto de 1,28 s y de 261 ms de retraso tras finalizar el audio) sirve para mostrar texto sobre la marcha sin enviar datos a la nube.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo real para usuarios con dificultades auditivas, ejecutada localmente en equipos de sobremesa o mini-PC, evitando latencias de red y problemas de privacidad.
- Pipelines de investigacion y evaluacion de ASR de bajo coste: el modelo puede usarse como linea base ligera en experimentos con MLS aleman, con scripts reproducibles de ensamblado y evaluacion incluidos en el repositorio.
- Transcipcion de notas de voz en aplicaciones moviles o de escritorio con restricciones normativas de proteccion de datos (RGPD), al no requerir transmision de audio a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Conjunto de evaluacion | Clips | WER | CER |
|---|---:|---:|---:|
| German MLS, test oficial | 3.394 | 13,94 % | 5,75 % |
| German MLS, development completo | 3.469 | 12,14 % | 4,79 % |

Comparativa declarada por el autor sobre las mismas 3.469 grabaciones de desarrollo de German MLS (30 hablantes):

| Modelo | Archivos de modelo instalados | WER |
|---|---:|---:|
| Lautfink | 6,52 MB | 12,78 % |
| Lautfink 7MB | 7,20 MB | 12,14 % |
| Telegram TinyASR | 39,22 MB | 7,11 % |
| Whisper Tiny | 78,20 MB | 25,86 % |

Rendimiento en CPU declarado: 35,2 veces tiempo real en un Apple M6 Mac mini con dos hilos, 24,3 minutos de audio (100 clips) transcritos en 41,3 segundos, pico de memoria fisica de 27,92 MB. En reproduccion en directo sobre 100 clips de desarrollo de German MLS, WER del 13,41 %, mediana de 1,28 s hasta el primer texto y 261 ms de retraso mediano tras el fin del audio.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; con 7,20 MB de pesos y un pico de memoria fisica declarado de 27,92 MB, no requiere GPU.
- GPU recomendadas: no se especifica ninguna; el autor valida el despliegue en CPU con dos hilos.
- Cabe en cualquier equipo consumer: si, incluso en mini-PC o sistemas empotrados con decenas de MB de RAM disponibles.
- Opciones de despliegue: runner propio en Rust (`lautfink --model model speech.wav` o `--model model --live`), compilado con Cargo, tras ejecutar `assemble.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35,2 veces tiempo real en Apple M6 Mac mini con dos hilos; mediana de tiempo hasta el primer texto de 1,28 s en modo streaming.

## Comparativa con modelos similares

| Modelo | Archivos de modelo | WER (German MLS dev) | Tipo de despliegue | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Lautfink 7MB | 7,20 MB | 12,14 % | CPU, runner Rust offline | Apache 2.0 | Hugging Face (talipgoek/lautfink-7mb) |
| Lautfink | 6,52 MB | 12,78 % | CPU, runner Rust offline | Apache 2.0 | Hugging Face (variante del mismo autor) |
| Telegram TinyASR | 39,22 MB | 7,11 % | No disponible | No disponible | No disponible en la informacion |
| Whisper Tiny | 78,20 MB | 25,86 % | CPU/GPU segun implementacion | MIT (segun informacion publica de OpenAI) | OpenAI / Hugging Face |

Nota: el tamano de TinyASR incluye el modelo frances-aleman y su detector de voz, segun la model card.

## Limitaciones y advertencias

- Solo soporta aleman; no hay multilingue.
- La salida es en minusculas, sin puntuacion, y une compuestos con guion; no apta para tareas que requieran formato editorial.
- Los clips de entrada por archivo deben tener entre 32 ms y 40 s; las grabaciones mas largas requieren segmentacion previa o modo en directo.
- Requiere audio de 16 kHz mono; entradas con otro muestreo o mas de un canal necesitan conversion previa.
- WER significativamente peor que Telegram TinyASR (12,14 % frente a 7,11 %) con un peso mucho menor, por lo que hay un compromiso claro entre tamano y precision.
- Los benchmarks no estan verificados (`verified: false`) y las comparativas son autoinformadas por el autor.
- Riesgo de alucinacion en audio con ruido, acentos no vistos o dominios distintos al de audiolibros (corpus MLS), dado que el modelo es extremadamente pequeno.
- El repositorio indica `inference: false`: no es ejecutable directamente via la Inference API de Hugging Face y requiere el runner Rust.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo deriva de freyavoice/miskal-en y debe conservarse la atribucion indicada en NOTICE.md; no se dispone de mas restricciones en la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/talipgoek/lautfink-7mb
- Modelo base: https://huggingface.co/freyavoice/miskal-en
- Dataset de evaluacion: https://huggingface.co/datasets/facebook/multilingual_librispeech
