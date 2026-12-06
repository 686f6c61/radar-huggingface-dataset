# Phoonnx/matcha-gl_es-icia_extended_phonemes

## Resumen

`matcha-gl_es-icia_extended_phonemes` es un modelo de sintesis de voz (text-to-speech) para gallego (gl-ES) basado en la arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nos y empaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. El modelo resuelve la generacion de audio hablado en gallego a partir de texto, incluyendo normalizacion y fonemizacion mediante el fonemizador Cotovia.

El modelo es un empaquetado del upstream `proxectonos/Nos_TTS-icia-extended-matcha-phonemes`, lo que significa que el entrenamiento y los pesos originales provienen de Proxecto Nos, mientras que Phoonnx se encarga de la conversion a ONNX y de la integracion con su ecosistema (Python y OVOS). Es relevante para desarrolladores que necesitan TTS en gallego con licencia Apache 2.0 y despliegue ligero en CPU o GPU mediante ONNX Runtime.

El repositorio es pequeno (0,1 GB), lo que sugiere un modelo compacto adecuado para inferencia en entornos con recursos limitados. La entrada de texto no es texto plano directo: el modelo espera fonemas en alfabeto Cotovia, por lo que requiere un front-end de conversion (scriptconv) antes de la sintesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow-matching, no disponible el detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz basada en flow-matching condicional, que genera mel-espectrogramas a partir de fonemas y posteriormente los convierte en audio mediante un vocoder (tipicamente HiFi-GAN, aunque no se detalla en la informacion disponible). El modelo upstream fue entrenado por Proxecto Nos; no se dispone de informacion sobre el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning especificas.

La innovacion principal de este empaquetado es la conversion a ONNX para inferencia portable y la integracion con `phoonnx` y `scriptconv`, que gestionan la normalizacion de texto y la fonemizacion con Cotovia. No se dispone de detalles sobre decodificacion especulativa ni optimizaciones de atencion en la informacion proporcionada.

## Capacidades

- Sintesis de voz en gallego (gl-ES) a partir de fonemas en alfabeto Cotovia.
- Generacion de audio WAV mediante la API de `phoonnx` (`synthesize_wav`).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Front-end de texto con normalizacion y fonemizacion Cotovia (`scriptconv[gl]`).
- No se documentan capacidades de clonacion de voz, control de emocion ni multiples hablantes.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a TTS).
- Capacidad multilingue limitada exclusivamente al gallego.

## Casos de uso

- Asistentes de voz en gallego: integracion en OVOS para respuestas habladas en gallego con el plugin `ovos-tts-plugin-phoonnx`, seleccionando la voz en `mycroft.conf`.
- Lectura de contenido web o documentos: sintesis de articulos, noticias o textos administrativos en gallego para accesibilidad.
- Sistemas de navegacion o anuncios publicos: generacion de avisos hablados en gallego en entornos con recursos limitados gracias al formato ONNX.
- Pruebas de accesibilidad: conversion de texto a voz para usuarios con discapacidad visual en aplicaciones gallegas.
- Prototipado de aplicaciones TTS: uso de la API Python de `phoonnx` para generar audio de forma rapida en pipelines de desarrollo.
- Educacion y aprendizaje de idiomas: sintesis de frases en gallego para materiales didacticos o ejercicios de pronunciacion.
- Integracion en dispositivos embebidos: el tamano reducido del repositorio (0,1 GB) y el formato ONNX permiten despliegue en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es compacto (0,1 GB) y probablemente funcione en CPU.
- GPU recomendadas: no disponible; al ser ONNX, puede ejecutarse en CPU o GPU con ONNX Runtime.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion.
- Opciones de despliegue: `phoonnx` (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de TTS en gallego ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo solo soporta gallego (gl-ES); no es multilingue.
- Requiere un front-end de fonemizacion Cotovia (`scriptconv[gl]`); no acepta texto plano directamente sin ese paso.
- No se dispone de informacion sobre sesgos, calidad de voz, hablantes ni dominio de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de texto, pero puede haber errores de pronunciacion en palabras fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del upstream y del vocoder asociado.
- No se documentan limitaciones de contexto ni de longitud de texto; se desconoce el maximo de caracteres por sintesis.
- El modelo es un empaquetado de terceros; la responsabilidad del entrenamiento original recae en Proxecto Nos.

## Enlaces

- [Hugging Face: Phoonnx/matcha-gl_es-icia_extended_phonemes](https://huggingface.co/Phoonnx/matcha-gl_es-icia_extended_phonemes)
- [Upstream: proxectonos/Nos_TTS-icia-extended-matcha-phonemes](https://huggingface.co/proxectonos/Nos_TTS-icia-extended-matcha-phonemes)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion Matcha-TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad)
