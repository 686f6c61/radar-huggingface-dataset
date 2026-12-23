# subtitleking/eek-whisper-turbo-ro-en-onnx

## Resumen

eek-whisper-turbo-ro-en-onnx es una conversion a ONNX del modelo de reconocimiento automatico del habla (ASR) eek/whisper-turbo-ro-en, un Whisper large-v3-turbo ajustado por Radu-Sebastian Amarie (eek) para rumano e ingles. El repositorio lo publica el usuario subtitleking y su proposito es habilitar inferencia en el navegador mediante Transformers.js y WebGPU, sin enviar el audio a ningun servidor.

El modelo resuelve la transcripcion de voz en rumano (y parcialmente en ingles) en entornos cliente, lo que resulta relevante para aplicaciones de subtitulado donde la privacidad del contenido audiovisual es critica. La conversion emplea un encoder en fp16 y un decoder fusionado cuantizado a 4 bits con past key values, reduciendo el tamano del repositorio a 1,6 GB para que sea viable en el navegador.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos de Hugging Face. No se dispone de datos de entrenamiento, benchmarks ni detalles del ajuste fino original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), derivado de large-v3-turbo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s estandar de Whisper) |
| Tipos de cuantizacion | Encoder fp16; decoder fusionado 4-bit (MatMul block 32, simetrico) |
| Idiomas soportados | Rumano (ro); el modelo base fue ajustado en rumano e ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_model_fp16.onnx, decoder_model_merged_q4.onnx) |

## Arquitectura y entrenamiento

Se trata de una adaptacion de Whisper large-v3-turbo, arquitectura encoder-decoder transformer disenada para ASR. El checkpoint original eek/whisper-turbo-ro-en fue ajustado por Radu-Sebastian Amarie sobre voz en rumano e ingles. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este repositorio es exclusivamente de formato: exportacion con Optimum ONNX (automatic-speech-recognition-with-past), encoder en fp16 con I/O en fp32 y decoder fusionado cuantizado a 4 bits con past key values. Se modifico generation_config.json para restaurar los suppress_tokens estandar de Whisper, ya que el checkpoint fuente des-suprime los corchetes para etiquetas de hablante ([S1]) que el subtitulado no utiliza.

## Capacidades

- Reconocimiento automatico del habla en rumano, con soporte parcial de ingles segun el ajuste del modelo base.
- Transcripcion de audio con inferencia en el navegador via Transformers.js y WebGPU.
- Ejecucion completamente local en cliente: el audio no se envia a servidores externos.
- Generacion de subtitulos a partir de audio/video (caso de uso principal en Wolfcaps).
- Compatibilidad con el pipeline automatic-speech-recognition de Transformers.js.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni tool calling.

## Casos de uso

- Subtitulado de video en el navegador: integracion directa en aplicaciones web donde el video se procesa localmente con WebGPU, preservando la privacidad del contenido, tal como hace Wolfcaps.
- Herramientas de accesibilidad para contenido en rumano: transcripcion de reuniones, clases o grabaciones para generar subtitulos sin infraestructura de servidor.
- Edicion de video en cliente: generacion de pistas de subtitulos dentro de editores web sin subir material sensible a la nube.
- Prototipado rapido de aplicaciones ASR: al ser un paquete ONNX con Transformers.js, permite desplegar demos sin backend ni GPU dedicada.
- Transcripcion de contenido educativo en rumano: conversion de lecciones grabadas a texto consultable en aplicaciones web.
- Aplicaciones de periodismo o investigacion con material sensible: transcripcion local de entrevistas en rumano evitando la exposicion de fuentes.
- Integracion en extensiones de navegador: transcripcion de audio de pestanas o grabaciones sin salida de datos del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,6 GB en disco (encoder fp16 + decoder 4-bit), por lo que la memoria en GPU dependera del runtime y del backend WebGPU.
- GPU recomendadas: no especificadas por el autor; el modelo esta pensado para ejecutarse en navegador con WebGPU, lo que incluye GPUs integradas y dedicadas compatibles con dicha API.
- Compatibilidad con GPU de consumo: si, el diseno (encoder fp16 y decoder 4-bit) apunta a ejecucion en cliente; no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js (WebGPU) en navegador; al ser ONNX, podria ejecutarse con runtimes ONNX en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| eek-whisper-turbo-ro-en-onnx | no disponible (derivado de large-v3-turbo) | 30 s (estandar Whisper) | ro (base ajustado ro/en) | MIT | ONNX (fp16 + 4-bit) |
| eek/whisper-turbo-ro-en | no disponible | 30 s | ro/en | MIT | safetensors (checkpoint fuente) |
| Whisper large-v3-turbo (OpenAI) | ~809 M (referencia publica) | 30 s | multilingue | MIT | safetensors / ONNX |

Los datos de parametros de los modelos derivados no aparecen en la informacion proporcionada. La ventaja diferencial de esta variante es el empaquetado ONNX cuantizado para navegador, no el rendimiento del modelo en si.

## Limitaciones y advertencias

- El modelo esta orientado principalmente al rumano; el soporte de ingles depende del ajuste del checkpoint fuente y no se detalla su calidad.
- No hay benchmarks publicados que permitan estimar la precision (WER) ni compararla con Whisper original.
- La cuantizacion 4-bit del decoder puede introducir degradacion respecto al checkpoint fp32/fp16 original; no se cuantifica dicha perdida.
- La ejecucion en navegador con WebGPU depende del soporte del navegador y del dispositivo del usuario; no hay datos de latencia.
- Se eliminaron las etiquetas de hablante ([S1]) del checkpoint fuente al restaurar los suppress_tokens estandar, por lo que no se deben esperar marcas de diarizacion.
- Licencia MIT: permite uso comercial, pero el autor pide citar el trabajo de Radu-Sebastian Amarie (eek).
- No se documentan sesgos especificos ni riesgos de alucinacion mas alla de los conocidos en Whisper.

## Enlaces

- Hugging Face: https://huggingface.co/subtitleking/eek-whisper-turbo-ro-en-onnx
- Checkpoint fuente: https://huggingface.co/eek/whisper-turbo-ro-en
- Perfil del autor del modelo base: https://huggingface.co/eek
- Transformers.js: https://github.com/huggingface/transformers.js
- Aplicacion Wolfcaps: https://wolfcaps.com
- Demo de transcripcion en rumano: https://wolfcaps.com/romanian-speech-to-text
