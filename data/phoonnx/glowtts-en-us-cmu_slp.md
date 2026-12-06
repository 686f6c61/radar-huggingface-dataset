# Phoonnx/glowtts-en-us-cmu_slp

## Resumen

GlowTTS en-US CMU SLP es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo original procede del proyecto Rhasspy Larynx (version 1.0) y sintetiza voz en ingles estadounidense a partir de fonemas gruut en alfabeto IPA. No es un modelo de lenguaje generativo: es un sistema acustico que produce espectrogramas a partir de fonemas, que posteriormente son convertidos a audio por un vocoder HiFi-GAN.

El modelo resuelve el problema de la sintesis de voz local y ligera: con un repositorio de apenas 0,1 GB, permite generar audio en ingles sin depender de servicios en la nube. Su relevancia actual radica en su integracion con el ecosistema OVOS (Open Voice OS) y con la libreria phoonnx, que facilita el despliegue en asistentes de voz y aplicaciones de domotica. La licencia no esta registrada de forma explicita en la model card, por lo que se recomienda consultar la release original de Rhasspy antes de cualquier uso comercial.

Se trata de un modelo de sintesis acustica relativamente antiguo (Glow-TTS se publico en 2020) pero funcional, pensado para inferencia en CPU mediante ONNX Runtime. Su calidad de voz es la de los modelos Larynx de la epoca, adecuada para asistentes de voz pero lejos de los sistemas neuronales mas recientes. El modelo no incluye capacidades de generacion de texto, razonamiento ni vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, text-to-spectrogram) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small (HiFi-GAN) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que transforma directamente secuencias de fonemas en espectrogramas mel, sin necesidad de un modelo de alineamiento externo. Utiliza un mecanismo de alineamiento monotono (MAS, Monotonic Alignment Search) para aprender la correspondencia entre fonemas y frames de audio de forma no supervisada durante el entrenamiento. La arquitectura combina un encoder de texto con un decoder de flows invertibles, lo que permite una sintesis rapida y determinista en comparacion con modelos autorregresivos como Tacotron 2.

Este modelo concreto es la version `en-us_cmu_slp` del proyecto Rhasspy Larynx v1.0, entrenada sobre el corpus CMU Arctic (voz SLP, probablemente la voz "slp" del conjunto CMU ARCTIC). No se dispone de informacion sobre el numero exacto de tokens, horas de audio de entrenamiento ni la composicion del dataset mas alla de la referencia al corpus CMU. El modelo no ha pasado por fases de RLHF ni DPO, ya que no es un modelo de lenguaje. La innovacion principal de Glow-TTS frente a sus predecesores es la eliminacion del atencion autorregresiva, lo que reduce la latencia y evita fallos de alineamiento en secuencias largas.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) a partir de texto.
- Conversion de texto a fonemas mediante el fonemizador gruut (alfabeto IPA).
- Generacion de espectrogramas mel que posteriormente son convertidos a audio por el vocoder HiFi-GAN.
- Inferencia local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling ni agentes.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de modo thinking ni capacidades multimodales.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo a un asistente de voz domestico sintetizar respuestas en ingles sin conexion a internet. Es adecuado por su bajo consumo de recursos y su formato ONNX optimizado para CPU.
- Domotica y dispositivos embebidos: con un repositorio de 0,1 GB y pesos ONNX, el modelo puede ejecutarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC) para anuncios de voz en sistemas de hogar inteligente.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en ingles para sistemas de monitorizacion, alertas de servidor o notificaciones de escritorio, donde la latencia baja de Glow-TTS es ventajosa.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles que requieran un motor TTS local y ligero en ingles.
- Pruebas y desarrollo de pipelines TTS: el modelo sirve como referencia para comparar y validar pipelines de sintesis con vocoder HiFi-GAN en entornos de investigacion, gracias a su empaquetado estandarizado en phoonnx.
- Generacion de audio para prototipos y demos: creacion de locuciones en ingles para videos, tutoriales o interfaces de voz en fases de prototipado, donde no se requiere calidad de estudio pero si una solucion gratuita y local.
- Integracion en aplicaciones Python: mediante la API de `TTSModelManager` de phoonnx, el modelo se puede invocar desde scripts Python para generar archivos WAV de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, se espera que quepa en memoria RAM convencional (menos de 1 GB), aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican; el modelo esta disenado para inferencia en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna, aunque no es necesario el uso de GPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS en-US CMU SLP (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| Piper (Rhasspy) | VITS | Multiples | ONNX | MIT (mayoria de voces) | Hugging Face, GitHub |
| Coqui TTS (VITS) | VITS | Multiples | PyTorch, ONNX | MPL 2.0 / otras | GitHub, Hugging Face |
| Larynx (original) | Glow-TTS / VITS | Multiples | TensorFlow, ONNX | MIT / otras | GitHub (rhasspy/larynx) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y recomienda consultar la release original de Rhasspy antes de usar el modelo. El uso comercial no esta garantizado.
- Idioma unico: solo soporta ingles estadounidense (en-US); no es util para otros idiomas.
- Calidad de voz limitada: al ser un modelo Glow-TTS de 2020, la naturalidad y prosodia estan por debajo de los sistemas TTS neuronales actuales (VITS, diffusion-based TTS).
- Dependencia de fonemas: requiere el fonemizador gruut y entrada en alfabeto IPA; errores en la fonemizacion degradan la calidad del audio.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir artefactos, ruidos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento o en texto no normalizado.
- Sesgos: no se documentan sesgos especificos, pero al estar entrenado sobre una unica voz del corpus CMU Arctic, la diversidad de voces es nula.
- Sin soporte de text-to-speech en otros formatos: no hay versiones GGUF ni cuantizaciones alternativas documentadas.
- Modelo antiguo: el proyecto Rhasspy Larynx ha sido sustituido en gran medida por Piper; el soporte y mantenimiento pueden ser limitados.
- Fecha de creacion en Hugging Face: 2026-11-14 (segun metadatos), lo que sugiere un empaquetado reciente de un modelo antiguo, no un entrenamiento nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_slp
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_slp-glow_tts.tar.gz
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- phoonnx (GitHub): https://github.com/TigreGotico/phoonnx
- scriptconv (GitHub): https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
