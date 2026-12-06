# Phoonnx/vits-ro_ro-mihai-medium-espeak

## Resumen

vits-ro_ro-mihai-medium-espeak es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la voz `ro_RO/mihai/medium` del repositorio Piper Voices, y ha sido reconvertido al formato y a las convenciones de entrada de Phoonnx. Su funcion es convertir texto en rumano (ro-RO) en audio inteligible, tomando como entrada fonemas espeak en alfabeto IPA.

El modelo es relevante para desarrolladores que necesitan TTS ligero y ejecutable en local para rumano, integrable en asistentes de voz (OVOS), aplicaciones de accesibilidad o pipelines de sintesis por lotes. Al estar empaquetado en ONNX y ocupar apenas 0,1 GB, es adecuado para despliegues en CPU y entornos con recursos limitados. No es un modelo de lenguaje generativo: no razona, no genera codigo ni mantiene conversaciones; su unico cometido es la sintesis de voz.

Es importante senalar que el propio autor indica que este repositorio ha sido reemplazado por una version retrainada sobre los modelos base de Piper 1.5, publicada como `Phoonnx/vits-ro_ro-mihai-medium-espeak-v2`. Para nuevos proyectos conviene evaluar esa version sucesora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | rumano (ro-RO) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial en entrenamiento. Produce audio de forma directa a partir de fonemas, sin etapas separadas de mel-espectrograma y vocoder, lo que reduce la latencia y simplifica el despliegue. El modelo original fue entrenado por Rhasspy para la voz rumana `mihai` en calidad `medium` dentro del ecosistema Piper.

Phoonnx no ha reentrenado el modelo: lo ha empaquetado para su libreria, fijando la interfaz de entrada en fonemas espeak (IPA) y proporcionando integracion con `scriptconv` para la normalizacion de texto y la fonemizacion. La model card indica que el autor upstream reentreno esta voz sobre los modelos base de Piper 1.5 y que esa nueva version (`-v2`) reemplaza a este repositorio. No se dispone de datos sobre numero de tokens, composicion del dataset, horas de audio ni uso de RLHF/DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Sintesis de voz a partir de texto en rumano (ro-RO) con salida WAV.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciacion si se generan los fonemas manualmente.
- Integracion con `scriptconv` para normalizacion de texto y fonemizacion automatica.
- Ejecucion en CPU mediante ONNX, sin necesidad de GPU.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Disponibilidad en navegador mediante `phoonnx.js` con entrada espeak o unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en rumano con OVOS: el modelo se selecciona como voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en un asistente domestico local sin dependencia de la nube.
- Accesibilidad y lectura de pantalla: conversion de texto a audio para aplicaciones que leen contenido en rumano, aprovechando el bajo consumo de recursos y la ejecucion en CPU.
- Generacion de audiolibros o narraciones por lotes: sintesis de grandes volumenes de texto a WAV en servidores sin GPU, dado el reducido tamano del modelo (0,1 GB).
- Avisos y notificaciones habladas en sistemas embebidos: integracion en dispositivos con recursos limitados que necesitan anuncios de voz en rumano.
- Prototipado de interfaces conversacionales: uso en entornos de desarrollo para validar flujos de voz antes de invertir en voces de mayor calidad o en servicios comerciales.
- Pruebas de pronunciacion y fonetica: al aceptar fonemas IPA directamente, sirve para experimentar con transcripciones foneticas y evaluar la salida del sintetizador.
- Demos web de TTS: despliegue en el navegador con `phoonnx.js` para demostraciones interactivas de sintesis en rumano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU con ONNX. El repositorio ocupa 0,1 GB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no necesarias. Cualquier GPU moderna (RTX 4090, A100, H100) podria ejecutarlo, pero no aporta ventaja significativa frente a CPU para este tamano.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), `phoonnx.js` en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-ro_ro-mihai-medium-espeak (este) | VITS | rumano | 0,1 GB | MIT | Hugging Face, via phoonnx |
| vits-ro_ro-mihai-medium-espeak-v2 | VITS | rumano | no disponible | MIT (upstream) | Hugging Face, via phoonnx |
| Voz original rhasspy/piper-voices ro_RO/mihai/medium | VITS (Piper) | rumano | no disponible | MIT | Hugging Face, ecosistema Piper |

La comparativa se limita a variantes de la misma voz, ya que no se dispone de datos de otros modelos TTS rumanos en la informacion proporcionada. La version `-v2` es la sucesora recomendada por el autor.

## Limitaciones y advertencias

- Modelo obsoleto respecto a su sucesor: la model card indica que `Phoonnx/vits-ro_ro-mihai-medium-espeak-v2` reemplaza a este repositorio.
- Solo soporta rumano (ro-RO); no es multilingue.
- La calidad de sintesis depende de la fonemizacion: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere espeak-ng instalado (o el extra `phoonnx[espeak]`) para la fonemizacion correcta.
- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni ejecuta herramientas.
- Riesgo de prosodia limitada y artefactos propios de voces de calidad `medium` en Piper.
- La licencia MIT se hereda del upstream; conviene verificar los terminos del repositorio original de Rhasspy antes de un uso comercial a gran escala.
- No se han publicado metricas objetivas de calidad (MOS, WER) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ro_ro-mihai-medium-espeak
- Version sucesora: https://huggingface.co/Phoonnx/vits-ro_ro-mihai-medium-espeak-v2
- Upstream Piper Voices (voz mihai medium): https://huggingface.co/rhasspy/piper-voices/tree/main/ro/ro_RO/mihai/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
