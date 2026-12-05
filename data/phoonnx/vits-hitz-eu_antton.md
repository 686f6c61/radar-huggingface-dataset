# Phoonnx/vits-hitz-eu_antton

## Resumen

vits-hitz-eu_antton es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el centro HiTZ y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en euskera (variante eu-ES) en audio, partiendo de una representacion fonemica en alfabeto IPA generada por el fonemizador AhoTTS.

El modelo resuelve la necesidad de sintesis de voz de calidad para el euskera, un idioma con pocos recursos en el ambito TTS. Su empaquetado ONNX y su integracion con phoonnx y OVOS facilitan el despliegue en asistentes de voz y aplicaciones de lectura en euskera sin requerir el stack original de entrenamiento.

Se trata de un modelo compacto (repositorio de 0,1 GB) orientado a inferencia eficiente, con licencia Apache 2.0 y publicado bajo el pipeline de text-to-speech. Su relevancia actual radica en la escasez de voces TTS abiertas para lenguas minoritarias y en su integracion lista para produccion en el ecosistema OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas ahotts en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma end-to-end a partir de fonemas, sin necesidad de un vocoder separado en inferencia.

El modelo original fue entrenado por HiTZ Center (upstream HiTZ/TTS-eu_antton). No se dispone en la informacion proporcionada de detalles sobre el numero de horas de audio, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. El empaquetado realizado por Phoonnx convierte los pesos a ONNX para su ejecucion con la libreria phoonnx. La entrada de texto se procesa mediante el fonemizador AhoTTS (scriptconv_copyleft.phonemizers.eu), que normaliza el texto y lo convierte a fonemas IPA.

## Capacidades

- Sintesis de voz a partir de texto en euskera (eu-ES).
- Conversion texto-a-fonema mediante el fonemizador AhoTTS integrado en scriptconv.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion como plugin de TTS en OVOS (ovos-tts-plugin-phoonnx).
- Ejecucion en Python mediante la clase TTSModelManager y el objeto voice.
- No soporta tool calling, agentes, vision, audio de entrada ni modos de razonamiento (es un modelo TTS puro).
- Capacidad multilingue limitada al euskera.

## Casos de uso

- Asistentes de voz en euskera: el modelo se integra en OVOS como plugin TTS, permitiendo respuestas habladas en euskera en asistentes domesticos y aplicaciones de voz.
- Lectura de textos y articulos: conversion de contenido escrito en euskera a audio para aplicaciones de accesibilidad o consumo de contenido.
- Sistemas de navegacion y avisos: generacion de locuciones dinamicas en euskera para aplicaciones de transporte o industria.
- Audiolibros y contenido educativo: sintesis de material didactico o literario en euskera para plataformas de aprendizaje.
- Integracion en pipelines de Python: uso de la API de phoonnx para generar WAV en servicios backend de sintesis de voz.
- Prototipado de interfaces conversacionales: su tamano reducido (0,1 GB) y formato ONNX permiten desplegarlo en entornos con recursos limitados.
- Investigacion en TTS para lenguas minoritarias: base para experimentos de adaptacion o evaluacion de sintesis en euskera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) es probable que quepa en GPU de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecucion en CPU y en GPU compatibles con ONNX Runtime.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-hitz-eu_antton | VITS | eu-ES | ONNX | Apache 2.0 | Hugging Face (Phoonnx) |
| HiTZ/TTS-eu_antton (upstream) | VITS | eu-ES | no disponible | Apache 2.0 | Hugging Face (HiTZ) |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | ONNX | variable | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo limitado al euskera (eu-ES); no soporta otros idiomas.
- La entrada debe pasar por el fonemizador AhoTTS; un texto mal normalizado puede degradar la calidad del audio.
- No se dispone de informacion sobre sesgos de voz (genero, edad, acento) ni sobre la diversidad de hablantes del dataset de entrenamiento.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del vocabulario o nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-eu_antton.
- No se han publicado metricas objetivas (MOS, WER) en la informacion disponible, por lo que la calidad percibida no esta cuantificada.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requiere manejar directamente el grafo ONNX y el front-end de fonemas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-eu_antton
- Modelo upstream: https://huggingface.co/HiTZ/TTS-eu_antton
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
