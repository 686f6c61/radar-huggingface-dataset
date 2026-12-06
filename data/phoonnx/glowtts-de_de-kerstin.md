# Phoonnx/glowtts-de_de-kerstin

## Resumen

Glow-TTS de_de kerstin es un modelo de sintesis de voz (text-to-speech) en aleman estandar (de-DE) empaquetado en formato ONNX por Phoonnx a partir del modelo original publicado por Rhasspy dentro del proyecto Larynx v1.0. No es un modelo de lenguaje: es un sistema TTS de dos etapas que convierte texto en un espectrograma mel y lo transforma en audio mediante un vocoder HiFi-GAN, en concreto la variante hifigan-multi-vctk-small.

El modelo emplea la arquitectura Glow-TTS, un modelo generativo basado en flujos normalizadores (normalizing flows) con alineamiento monotono aprendido, que sintetiza espectrogramas sin necesidad de atencion autorregresiva ni de un alineador externo. La entrada de texto no es texto plano: requiere fonemas en alfabeto IPA generados por el fonemizador gruut, que Phoonnx integra a traves de la libreria scriptconv.

Su relevancia practica reside en que ofrece una voz alemana femenina ligera (repositorio de 0,1 GB) ejecutable en CPU mediante ONNX Runtime, lo que lo hace adecuado para asistentes de voz locales, sistemas embebidos y despliegues sin GPU. Esta pensado para integrarse en el ecosistema OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx. La licencia no esta registrada en la model card, lo que constituye un riesgo relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Frecuencia de muestreo | no disponible |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis basado en flujos normalizadores invertibles que modela directamente la distribucion del espectrograma mel condicionada al texto. A diferencia de los sistemas seq2seq con atencion, incorpora un mecanismo de alineamiento monotono (MAS, monotonic alignment search) que aprende la correspondencia entre fonemas y frames de audio de forma no supervisada durante el entrenamiento, lo que elimina la necesidad de un modelo de atencion separado y reduce los fallos de alineamiento en frases largas.

El modelo original fue entrenado por Rhasspy para el proyecto Larynx v1.0, orientado a voces de alta calidad ejecutables en local. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial, por lo que estos datos deben considerarse no disponibles. La innovacion practica del empaquetado de Phoonnx es la conversion a ONNX y la integracion del front-end de texto (normalizacion y fonemizacion con gruut) junto con la descarga automatica del vocoder HiFi-GAN asociado.

## Capacidades

- Sintesis de voz a partir de texto en aleman estandar (de-DE), con salida en fichero WAV.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio con el vocoder HiFi-GAN.
- Fonemizacion de entrada mediante gruut (alfabeto IPA), con normalizacion de texto previa a cargo de scriptconv.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Integracion con OVOS/Mycroft a traves del plugin ovos-tts-plugin-phoonnx.
- Voz unica disponible: larynx/de-de-kerstin-glow_tts (voz femenina alemana).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No dispone de modo thinking ni de capacidades multimodales.

## Casos de uso

- Asistentes de voz locales en aleman: el modelo sintetiza respuestas de un asistente OVOS/Mycroft en local, sin enviar texto a servicios en la nube, gracias a su ejecucion en CPU con ONNX Runtime.
- Lectura de notificaciones y alertas en domotica: integrado en un sistema de hogar conectado, convierte mensajes de estado en audio aleman para altavoces locales con latencia baja y sin dependencia de red.
- Accesibilidad para personas con discapacidad visual: lectura de documentos, correos o interfaces en aleman mediante un pipeline que normaliza el texto con scriptconv y lo sintetiza con la voz Kerstin.
- Generacion de audiolibros y contenido narrado: sintesis por lotes de textos largos divididos en frases, con el vocoder HiFi-GAN generando audio de forma determinista y reproducible.
- Sistemas embebidos y dispositivos de bajo consumo: el repositorio de 0,1 GB y la ejecucion en CPU permiten desplegar la voz en Raspberry Pi u otros dispositivos sin GPU.
- Prototipado de interfaces conversacionales en aleman: uso como voz de referencia en pruebas de UX de voz antes de invertir en voces comerciales o en modelos TTS de mayor tamano.
- Pruebas de regresion de pipelines TTS: al ser un modelo ONNX estable y ligero, sirve como referencia fija para validar cambios en el front-end de texto o en el vocoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo es muy ligero (repositorio de 0,1 GB), aunque no se dispone de cifras exactas de memoria.
- GPU recomendadas: no es necesario GPU; cualquier GPU moderna puede ejecutarlo mediante ONNX Runtime con el proveedor CUDA, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo con soporte ONNX Runtime, aunque el modelo esta disenado para CPU.
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Glow-TTS de_de kerstin (este modelo) | Glow-TTS + HiFi-GAN | de-DE | 0,1 GB | other (sin registrar) | ONNX |
| Piper (voces alemanas) | VITS | de-DE | variable, tipicamente < 100 MB | MIT (segun proyecto) | ONNX |
| Coqui TTS (voces alemanas) | VITS / Tacotron2 | de-DE | variable | MPL 2.0 / otras | PyTorch, ONNX |
| Larynx (otras voces) | Glow-TTS / VITS | varios | variable | otras licencias | ONNX |

La comparativa se limita a modelos de la misma categoria (TTS ligero ejecutable en local); no se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y recomienda consultar la release upstream antes de usarlo. No se debe asumir uso comercial permitido.
- Una sola voz y un solo idioma: solo sintetiza aleman de Alemania con la voz Kerstin; no hay soporte multilingue ni cambio de hablante.
- Dependencia del front-end: la calidad depende de la fonemizacion con gruut; texto mal normalizado o con caracteres especiales puede producir pronunciaciones incorrectas.
- Riesgo de artefactos en frases largas o con puntuacion atipica, habitual en modelos Glow-TTS con alineamiento monotono.
- Sin datos publicados de calidad (MOS) ni de benchmarks: no es posible evaluar objetivamente su fidelidad frente a alternativas.
- No apto para tareas de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Fecha de creacion del repositorio en 2026 y actualizacion posterior: verificar la vigencia del empaquetado y del vocoder asociado antes de desplegar en produccion.
- El vocoder se descarga por separado desde el repositorio hifigan-multi-vctk-small; conviene fijar versiones para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-de_de-kerstin
- Modelo original upstream (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_kerstin-glow_tts.tar.gz
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
