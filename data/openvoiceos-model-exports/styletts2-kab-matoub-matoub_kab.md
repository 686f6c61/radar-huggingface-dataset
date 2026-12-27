# OpenVoiceOS-Model-Exports/styletts2-kab-matoub-matoub_kab

## Resumen

`styletts2-kab-matoub-matoub_kab` es una voz de sintesis de voz (text-to-speech) en cabilla (kabyle, codigo `kab`) publicada por OpenVoiceOS-Model-Exports. Consiste en la conversion a ONNX del modelo agbalu/Matoub-82M de AƔBALU, un fine-tune de Kokoro-82M con arquitectura StyleTTS2, preparada para la libreria phoonnx (TigreGotico). El modelo genera una unica voz masculina (identificador `kab_male`) a partir de fonemas IPA en el alfabeto `matoub_kab`, con salida a 24 kHz.

El problema que resuelve es la disponibilidad de TTS neuronal de calidad para una lengua minoritaria como el cabilla, en un formato ONNX autocontenido de aproximadamente 0.3 GB de repositorio que se puede cargar desde Python con `phoonnx` sin depender del stack completo de PyTorch. Es relevante ahora porque las voces abiertas y ligeras para lenguas de bajos recursos son escasas, y este pipeline permite integrarlas en asistentes de voz (ecosistema OpenVoiceOS) y aplicaciones offline en dispositivos con recursos limitados.

No se ha reentrenado ni modificado los pesos: el modelo exporta los pesos originales como un unico grafo ONNX (`model.onnx`) y mantiene el vector de estilo en `style.bin`, que el grafo recibe como entrada. La arquitectura, los parametros (82M, ~82 millones) y la licencia Apache-2.0 se heredan del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (fine-tune de Kokoro-82M) |
| Parametros totales | 82 millones (82M, segun tamano nominal del base Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, sin ventana de contexto de texto autorregresiva) |
| Tipos de cuantizacion | ONNX sin cuantizar (weights en un unico grafo; no se indica cuantizacion del export) |
| Idiomas soportados | cabilla (`kab`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) + vector de estilo `style.bin` + `config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2 (MIT, Copyright 2023 Aaron Yinghao Li), aplicada como fine-tune sobre Kokoro-82M de hexgrad (Apache-2.0). StyleTTS2 combina un codificador de fonemas con difusion de estilo para TTS, y en esta version concreta el vector de estilo se mantiene fijo y se pasa como entrada al grafo ONNX, lo que produce una voz determinista por defecto.

Los datos de entrenamiento no se detallan en la informacion disponible; la model card cita grabaciones de Common Voice en cabilla como origen de las grabaciones, y senala que son grabaciones telefonicas con poco contenido por encima de aproximadamente 7.9 kHz. No se indica numero de tokens, composicion del dataset ni si hubo RLHF/DPO. La exportacion no reentrena pesos: `model.onnx` contiene los pesos PyTorch originales y el script de exportacion es `export_matoub.py` en el repositorio phoonnx.

## Capacidades

- Sintesis de voz (text-to-speech) en cabilla a partir de texto escrito, con fonemizacion interna al alfabeto `matoub_kab` (IPA).
- Generacion de una unica voz masculina (`kab_male`), con estilo fijo del modelo base.
- Salida de audio WAV a 24 kHz mediante `TTSVoice.synthesize_wav` de phoonnx.
- Inferencia en ONNX puro, apta para CPU y dispositivos con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de voz, no un LLM.
- No soporta vision ni audio de entrada; la unica entrada es texto.
- Capacidad multilingue: limitada al cabilla (`kab`).

## Casos de uso

- Asistentes de voz offline en OpenVoiceOS: el modelo se carga con phoonnx y sirve respuestas habladas en cabilla sin conexion, aprovechando que el grafo ONNX de ~0.3 GB cabe en dispositivos modestos.
- Aplicaciones de lectura de texto en cabilla: conversion de noticias, articulos o mensajes a audio para hablantes de la lengua, con salida a 24 kHz.
- Sistemas de accesibilidad: lectura en voz alta de contenido en cabilla para personas con discapacidad visual o dificultades lectoras en entornos sin GPU.
- Integracion en asistentes kiosco o domotica: respuestas habladas en cabilla en dispositivos Raspberry Pi o mini-PCs por la naturaleza ONNX del export.
- Doblaje y locucion de bajo coste para contenido educativo en cabilla, generando audio locutado de forma reproducible con la voz `kab_male`.
- Evaluacion y desarrollo de pipelines ASR/TTS para lenguas de bajos recursos: el propio exportador proporciona un benchmark con `nvidia-kab-conformer-transducer-large-onnx` sobre TutlaytAI/kabyle_asr que sirve como punto de partida para ciclos de evaluacion.
- Prototipado rapido de productos de voz en cabilla sin infraestructura GPU, gracias al formato ONNX y la instalacion `pip install --pre phoonnx`.

## Benchmarks y rendimiento

La model card publica una evaluacion de inteligibilidad usando `nvidia-kab-conformer-transducer-large-onnx` (int8) sobre seis frases (26 palabras) del split de test de TutlaytAI/kabyle_asr, ignorando mayusculas y puntuacion:

| Audio | WER | CER |
|---|---|---|
| Esta voz | 0.231 | 0.052 |
| Grabaciones humanas de las mismas frases | 0.154 | 0.044 |

La muestra es pequena, por lo que los numeros indican que el habla es inteligible y no deben interpretarse como ranking frente a otras voces. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 82M de parametros en ONNX sin cuantizar, el modelo ocupa del orden de 0.3 GB en disco y su inferencia en CPU es viable.
- GPU recomendadas: no hay recomendaciones oficiales; cualquier GPU con soporte ONNX (por ejemplo RTX 3060/4060 o superiores) es mas que suficiente para un modelo de 82M.
- Cabe en GPU consumer: si, incluida cualquier GPU integrada o discreta con soporte ONNX; tambien corre en CPU.
- Opciones de despliegue: phoonnx (libreria oficial del export), ONNX Runtime; no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponibles. No se publican mediciones de RTF ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| styletts2-kab-matoub-matoub_kab (este) | 82M | no aplica | WER 0.231 / CER 0.052 en 6 frases | Apache-2.0 | Hugging Face (ONNX, phoonnx) |
| agbalu/Matoub-82M (upstream) | 82M | no aplica | no disponible | Apache-2.0 | Hugging Face (PyTorch) |
| Kokoro-82M (base) | 82M | no aplica | no disponible para cabilla | Apache-2.0 | Hugging Face (PyTorch) |
| Otras voces Kokoro/StyleTTS2 para lenguas de bajos recursos | ~82M | no aplica | no disponible | Apache-2.0 (Kokoro) | Hugging Face, variadas |

No se conocen en la informacion disponible otras voces TTS en cabilla comparables; la comparativa principal se limita al modelo upstream y al base Kokoro-82M, ambos del mismo tamano y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; la voz deriva de grabaciones de Common Voice en cabilla, por lo que hereda los sesgos de hablantes presentes en ese corpus.
- Riesgo de alucinacion: propio de TTS, puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento; la fonemizacion depende del alfabeto `matoub_kab`.
- Limitacion de frecuencia: las grabaciones de entrenamiento son telefonicas con poco contenido por encima de ~7.9 kHz, por lo que la voz tiene esa misma limitacion espectral pese a la salida a 24 kHz.
- Idioma: solo cabilla; no hay soporte multilingue ni cambio de idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor del modelo original indica que no debe usarse para clonar la voz de una persona sin su consentimiento.
- Caveat para produccion: la evaluacion de calidad se basa en seis frases (26 palabras), muestra demasiado pequena para garantizar rendimiento estable; conviene validar con un corpus propio antes de desplegar.
- La libreria phoonnx se instala con `--pre` (pre-release), lo que implica riesgo de cambios de API.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/styletts2-kab-matoub-matoub_kab
- Modelo base upsteam: https://huggingface.co/agbalu/Matoub-82M (revision `3d00056f3663d4d1d364e9b12c21230685a0ba9a`)
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- phoonnx: https://github.com/TigreGotico/phoonnx
- Script de exportacion: https://github.com/TigreGotico/phoonnx/blob/dev/scripts/conversion/styletts2/export_matoub.py
- StyleTTS2: https://github.com/yl4579/StyleTTS2
- Dataset de ASR cabilla: https://huggingface.co/datasets/TutlaytAI/kabyle_asr
- ASR de evaluacion: https://huggingface.co/OpenVoiceOS-Model-Exports/nvidia-kab-conformer-transducer-large-onnx
- Common Voice cabilla: https://commonvoice.mozilla.org/kab
