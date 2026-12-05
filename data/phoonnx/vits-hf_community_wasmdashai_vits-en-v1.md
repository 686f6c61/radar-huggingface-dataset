# Phoonnx/vits-hf_community_wasmdashai_vits-en-v1

## Resumen

`Phoonnx/vits-hf_community_wasmdashai_vits-en-v1` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por wasmdashai (repositorio upstream `wasmdashai/vits-en-v1`) y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles en audio inteligible y esta pensado para integrarse en asistentes de voz y sistemas de sintesis ligeros.

La relevancia de este artefacto no reside en una innovacion arquitectonica propia, sino en su empaquetado: Phoonnx distribuye el modelo como un binario ONNX listo para ejecutarse en Python y en el ecosistema OVOS (Open Voice OS), lo que simplifica el despliegue en dispositivos con recursos limitados. El repositorio ocupa aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos TTS ligeros aptos para CPU.

Se trata de un modelo unicamente de inferencia (no entrenable desde este repositorio), con licencia MIT, entrada de texto a nivel de caracteres (graphemes) y sin datos publicados sobre tamano de parametros, corpus de entrenamiento ni metricas de calidad. La informacion disponible es, por tanto, escasa y se limita a la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis neuronal end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y de alineamiento monotono. El modelo upstream fue entrenado por wasmdashai; este repositorio solo contiene el artefacto exportado a ONNX para inferencia con phoonnx.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplicable a TTS en el sentido habitual) ni innovaciones tecnicas adicionales. El front-end de texto es a nivel de graphemes: phoonnx delega la normalizacion en la libreria scriptconv, que aplica `GraphemePhonemizer` para convertir el texto en la secuencia de entrada del modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles, con salida en formato WAV.
- Entrada basada en caracteres (graphemes), sin necesidad de un fonemizador fonetico externo.
- Integracion nativa con la libreria phoonnx (Python) y con el plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Ejecucion en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona como voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en ingles en un asistente domestico sin GPU.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en sistemas embebidos o de escritorio, gracias a su tamano reducido (0,1 GB) y ejecucion en CPU.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual, en aplicaciones que ya usan Python.
- Prototipado rapido de interfaces conversacionales: integracion en pipelines de Python con `TTSModelManager` para generar audios de prueba en entornos de desarrollo.
- Generacion de audio para contenidos educativos o documentacion en ingles: sintesis por lotes de frases y parrafos con salida WAV.
- Automatizacion de pruebas de sistemas de voz: uso del modelo como generador de audio de referencia en tests de reconocimiento de voz o de pipelines de dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es plausible su ejecucion en CPU sin GPU, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible; no se requiere GPU para el flujo documentado (phoonnx + ONNX Runtime).
- Compatibilidad con GPU de consumo: no confirmada; el diseno apunta a inferencia en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto/entrada |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_wasmdashai_vits-en-v1 | VITS | en | MIT | ONNX | graphemes |
| wasmdashai/vits-en-v1 (upstream) | VITS | en | MIT (segun upstream) | no disponible | graphemes |
| Otros modelos VITS de la coleccion Phoonnx | VITS | variable | variable | ONNX | variable |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- No hay datos publicados sobre sesgos, calidad de sintesis ni robustez ante texto fuera de dominio.
- Riesgo de pronunciacion incorrecta en palabras poco frecuentes, nombres propios o siglas, al usar un front-end basado en graphemes.
- No se documenta el proceso de entrenamiento ni el dataset, por lo que no es posible evaluar sesgos de habla o de genero.
- Licencia MIT: permite uso comercial, pero se recomienda verificar los terminos del repositorio upstream (`wasmdashai/vits-en-v1`), ya que la model card indica que "el release upstream establece sus terminos".
- Modelo de solo inferencia: no se puede reentrenar ni afinar desde este repositorio.
- Al ser un artefacto reempaquetado, la calidad final depende del modelo original de wasmdashai, del que no se ofrecen metricas.
- No apto para tareas de comprension de lenguaje, razonamiento o generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_wasmdashai_vits-en-v1
- Modelo upstream: https://huggingface.co/wasmdashai/vits-en-v1
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
