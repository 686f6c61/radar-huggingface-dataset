# Phoonnx/vits-en_us-vasco

## Resumen

vits-en_us-vasco es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de poisson-fish, dentro del ecosistema Piper, y se distribuye en formato ONNX listo para inferencia. Su funcion es convertir texto en ingles estadounidense en audio inteligible, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto crudo.

El modelo es relevante por su caracter ligero y su integracion con el ecosistema OVOS (Open Voice OS) y con la libreria phoonnx, que permite ejecutarlo tanto en Python como en el navegador mediante phoonnx.js. Con un repositorio de solo 0,1 GB, es adecuado para despliegues en entornos con recursos limitados, asistentes de voz locales y aplicaciones de sintesis embebida.

No se dispone de informacion sobre el numero de parametros ni sobre la longitud de contexto, ya que se trata de un modelo de sintesis de voz y no de un modelo de lenguaje. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Autor original | poisson-fish |
| Empaquetado por | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento, lo que permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado. El modelo fue entrenado originalmente por poisson-fish dentro del proyecto Piper y posteriormente empaquetado por Phoonnx para su uso con la libreria ONNX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. El modelo toma como entrada fonemas generados por espeak-ng en alfabeto IPA, lo que requiere que el sistema anfitrion tenga instalado espeak-ng o el port espyak incluido en el extra `phoonnx[espeak]`.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Entrada basada en fonemas espeak en alfabeto IPA, no en texto crudo.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- Normalizacion y conversion de texto a fonemas mediante scriptconv.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision ni audio de entrada.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra mediante el plugin `ovos-tts-plugin-phoonnx` y se selecciona en `mycroft.conf`, permitiendo sintesis de voz offline en dispositivos con recursos limitados.
- Sintesis embebida en aplicaciones Python: mediante `TTSModelManager` y `voice.synthesize_wav`, se puede generar audio WAV a partir de frases en ingles dentro de un pipeline de aplicaciones de escritorio o servidor.
- Lectura de contenido en navegador: phoonnx.js permite ejecutar el modelo en el navegador con entrada espeak o unicode, habilitando funcionalidades de lectura en voz alta sin backend.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad en ingles, aprovechando el tamano reducido del modelo (0,1 GB).
- Prototipado rapido de TTS: al estar empaquetado en ONNX y disponible via pip, permite integrar sintesis de voz en prototipos sin depender de servicios en la nube.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones en ingles estadounidense a partir de fonemas IPA para herramientas de practica de pronunciacion.
- Automatizacion de anuncios o notificaciones: generacion de avisos hablados en ingles en sistemas de monitorizacion o domotica con OVOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo ONNX ligero, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del repositorio, aunque no se dispone de datos oficiales.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-en_us-vasco (Phoonnx) | VITS | en-US | MIT | ONNX | 0,1 GB |
| poisson-fish/piper-vasco (upstream) | VITS (Piper) | en-US | no disponible | ONNX | no disponible |
| Otros modelos de la coleccion VITS de Phoonnx | VITS | variable | variable | ONNX | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles estadounidense (en-US); no es multilingue.
- Requiere espeak-ng instalado en el sistema o el port espyak incluido en `phoonnx[espeak]`; con espyak algunos fonemas difieren de espeak-ng y el modelo puede pronunciar mal ciertas palabras.
- La entrada debe ser fonemas espeak en alfabeto IPA, no texto crudo; el texto se normaliza y convierte mediante scriptconv.
- No es un modelo de lenguaje: no soporta razonamiento, tool calling ni agentes.
- No se dispone de informacion sobre sesgos en los datos de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido habitual, pero puede producir pronunciaciones incorrectas ante fonemas no vistos.
- La licencia es MIT, lo que permite uso comercial, aunque el autor indica que la release upstream establece sus propios terminos.
- No se dispone de informacion sobre latencia ni throughput en produccion.

## Enlaces

- [Hugging Face: Phoonnx/vits-en_us-vasco](https://huggingface.co/Phoonnx/vits-en_us-vasco)
- [Upstream: poisson-fish/piper-vasco/onnx](https://huggingface.co/poisson-fish/piper-vasco/tree/main/onnx)
- [phoonnx (GitHub)](https://github.com/TigreGotico/phoonnx)
- [scriptconv (GitHub)](https://github.com/TigreGotico/scriptconv)
- [phoonnx.js (GitHub)](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo](https://tigregotico.pt/demo)
- [Coleccion VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
