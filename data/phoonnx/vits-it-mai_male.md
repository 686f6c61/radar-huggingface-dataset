# Phoonnx/vits-it-mai_male

## Resumen

`Phoonnx/vits-it-mai_male` es un modelo de sintesis de voz (text-to-speech) en italiano basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. El modelo convierte texto en italiano a audio hablado con una voz masculina, y su origen es el checkpoint `tts_models--it--mai_male--vits` publicado en la version 0.6.1 de Coqui TTS. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamano compacto tipico de los modelos VITS orientados a inferencia en tiempo real.

La relevancia de este modelo reside en su empaquetado para ONNX y su integracion con el ecosistema OVOS (Open Voice OS), lo que facilita su despliegue en asistentes de voz y sistemas embebidos sin depender del stack original de PyTorch de Coqui. Al estar bajo licencia Apache 2.0, puede utilizarse en aplicaciones comerciales sin restricciones adicionales, algo poco comun en el ambito TTS.

El modelo esta entrenado sobre el corpus M-AILABS en italiano y emplea una entrada basada en grafemas (caracteres del texto) sin fonemizacion previa, gestionada por la libreria `scriptconv`. Su ambito es monolingue (italiano) y su caso de uso principal es la sintesis de voz de un unico hablante masculino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para `phoonnx`) |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un vocoder HiFi-GAN integrado, entrenado con perdidas adversarias y de reconstruccion. Esto permite generar audio de forma directa desde texto sin un vocoder separado, con latencia baja y calidad de voz natural. El modelo concreto es el checkpoint `mai_male` de Coqui TTS, entrenado sobre el corpus M-AILABS en italiano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de M-AILABS, ni sobre el uso de tecnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovacion destacable en este empaquetado es la conversion a ONNX y la integracion del front-end de texto mediante `scriptconv`, que normaliza el texto y lo convierte en grafemas (`GraphemePhonemizer`) antes de pasarlo al modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en italiano a partir de texto plano.
- Voz masculina unica (single-speaker), identificada como `coqui/it-mai_male-vits`.
- Entrada basada en grafemas: no requiere fonemizacion manual previa; `scriptconv` realiza la normalizacion y conversion.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de `phoonnx`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion sobre runtime ONNX, lo que permite despliegue sin PyTorch.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).
- Capacidad multilingue: no; solo italiano.

## Casos de uso

- Asistentes de voz en italiano: el modelo se integra en OVOS como plugin TTS (`ovos-tts-plugin-phoonnx`), permitiendo respuestas habladas en italiano en asistentes domesticos o dispositivos embebidos con recursos limitados gracias al formato ONNX.
- Lectura de contenido en aplicaciones de accesibilidad: conversion de articulos, noticias o documentos en italiano a audio para lectores de pantalla o aplicaciones de sintesis vocal.
- Generacion de audiolibros o narracion automatizada: sintesis por lotes de textos largos en italiano con una voz masculina consistente, usando la API `synthesize_wav` sobre fragmentos de texto.
- Prototipado de interfaces conversacionales: al ser un modelo ligero (0,1 GB) y ejecutable en ONNX, permite iterar rapidamente en demos de voz en italiano sin infraestructura GPU compleja.
- Sistemas de anuncios o avisos automatizados: generacion dinamica de mensajes hablados en italiano para transporte publico, comercios o domotica, donde la baja latencia de VITS es ventajosa.
- Investigacion en TTS: sirve como baseline reproducible para comparar tecnicas de sintesis en italiano o para estudiar el pipeline grafema-a-audio de VITS empaquetado en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza de VITS, la inferencia cabe holgadamente en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponibles en la informacion; cualquier GPU con soporte ONNX Runtime es suficiente, aunque el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer (e incluso en CPU), dado el reducido tamano del modelo.
- Opciones de despliegue: `phoonnx` (Python y OVOS), ONNX Runtime; no se documentan otras opciones como vLLM, llama.cpp o TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| `Phoonnx/vits-it-mai_male` | VITS (Coqui) | Italiano | ~0,1 GB | Apache 2.0 | ONNX |
| `coqui/tts_models--it--mai_male--vits` (upstream) | VITS (Coqui) | Italiano | no disponible | Apache 2.0 | PyTorch (checkpoint Coqui) |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Varios | variable | Apache 2.0 (segun cada modelo) | ONNX |

La comparativa se limita al upstream de Coqui y a otros modelos de la coleccion VITS de Phoonnx, ya que no se dispone de datos de rendimiento ni de otros modelos TTS italianos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monolingue: solo sintetiza italiano; el texto en otros idiomas producira resultados incorrectos o ininteligibles.
- Voz unica masculina: no permite seleccion de hablante ni cambio de genero o estilo.
- Entrada basada en grafemas: la calidad depende de la normalizacion de `scriptconv`; textos con abreviaturas, numeros o simbolos pueden requerir preprocesado adicional.
- Riesgo de pronunciacion incorrecta en palabras extranas, nombres propios o terminos tecnicos no presentes en el corpus M-AILABS.
- No se dispone de informacion sobre sesgos acusticos o de prosodia del corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del corpus M-AILABS subyacente si se redistribuye el modelo.
- Alucinacion en el sentido de generar audio no solicitado: no aplica de la misma forma que en LLM, pero pueden aparecer artefactos acusticos o silencios anomalos en entradas atipicas.
- Dependencia del ecosistema `phoonnx` y `scriptconv` para el front-end de texto; el uso fuera de ese stack requiere replicar la normalizacion.
- Fecha de creacion del repositorio (2026-11-14) posterior a la fecha actual de referencia de muchos entornos; verificar compatibilidad de versiones de `phoonnx` (`pip install --pre phoonnx`).

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-it-mai_male
- Upstream Coqui TTS (checkpoint original): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_male--vits.zip
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
