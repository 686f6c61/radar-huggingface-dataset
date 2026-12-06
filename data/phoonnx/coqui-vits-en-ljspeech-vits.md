# Phoonnx/coqui-vits-en-ljspeech-vits

## Resumen

coqui-vits-en-ljspeech-vits es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Coqui a partir de su toolkit TTS (version 0.6.1) y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense (en-US) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. El repositorio pesa aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en CPU.

El modelo resuelve el problema de la sintesis de voz offline y embebible: al estar exportado a ONNX, puede ejecutarse sin depender de frameworks de deep learning pesados, integrarse en asistentes de voz como OVOS y desplegarse tanto en servidor como en navegador (via phoonnx.js). Esta pensado para desarrolladores que necesitan un TTS determinista, de baja latencia y con licencia permisiva dentro de un pipeline de voz.

La relevancia actual del modelo radica en su empaquetado: Coqui ceso operaciones y sus modelos originales quedaron en formato PyTorch, por lo que las conversiones a ONNX mantenidas por terceros como Phoonnx facilitan la continuidad de proyectos que dependian de la pila de Coqui. No obstante, se trata de un modelo heredado (LJSpeech, un corpus de un unico hablante), no de un sistema TTS neuronal de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | BSD-3-Clause (segun el repositorio); la model card cita Apache-2.0 para el modelo upstream en la lista de Coqui TTS |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un generador HiFi-GAN, entrenados de forma adversarial junto con una funcion de perdida de reconstruccion espectral. El modelo original de Coqui se entreno sobre el corpus LJSpeech, un conjunto de aproximadamente 24 horas de audio de una unica hablante femenina en ingles estadounidense, con transcripciones alineadas.

El modelo empaquetado por Phoonnx no ha sido reentrenado: es una exportacion del checkpoint de Coqui TTS v0.6.1 (`tts_models--en--ljspeech--vits`) a ONNX para su ejecucion con la libreria phoonnx. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion del dataset mas alla de LJSpeech, ni el uso de RLHF o DPO (tecnicas no aplicables a un modelo TTS de esta generacion). La innovacion tecnica del empaquetado es la conversion a ONNX y la integracion con el front-end de texto de scriptconv, que normaliza el texto y lo convierte en fonemas espeak.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US), con salida en fichero WAV.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control fino de la pronunciacion si se generan fonemas manualmente.
- Ejecucion en ONNX, sin dependencia de PyTorch en tiempo de inferencia.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades propias de modelos de lenguaje.
- No soporta vision ni audio de entrada; es exclusivamente texto a voz.
- No es multilingue: unicamente en-US.

## Casos de uso

- Asistentes de voz offline: el modelo puede sintetizar respuestas en un asistente tipo OVOS sin conexion a internet, gracias a su ejecucion ONNX y su tamano reducido (0,1 GB).
- Lectura de notificaciones y alertas: integrado en sistemas de monitorizacion para convertir mensajes de texto en audio en tiempo real, con baja latencia y sin GPU.
- Accesibilidad: conversion de articulos o documentos en ingles a audio para lectores de pantalla y aplicaciones de accesibilidad, usando la voz unica de LJSpeech.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan un TTS funcional en pocas lineas de Python (`TTSModelManager` + `synthesize_wav`) para validar un producto antes de invertir en un TTS comercial.
- Demos web en navegador: mediante phoonnx.js, el modelo puede ejecutarse en el cliente para generar audio sin enviar texto a un servidor, util en aplicaciones de privacidad.
- Generacion de audiolibros o contenido narrado de un solo hablante: para material en ingles donde una voz femenina unica sea aceptable.
- Pruebas de pipelines TTS en CI/CD: al ser un modelo ligero y determinista, sirve para test de regresion de audio en entornos de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, RTF) ni comparaciones cuantitativas con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX sobre CPU, no requiere GPU.
- GPU recomendadas: no aplica; el modelo esta disenado para inferencia en CPU. Cualquier GPU moderna puede acelerar la ejecucion via ONNX Runtime, pero no se documentan requisitos.
- Cabe en GPU consumer: si, aunque no es necesario; el repositorio de 0,1 GB cabe en cualquier equipo.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js para navegador. Requiere espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]` con el port espyak).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| coqui-vits-en-ljspeech-vits | VITS | en-US | BSD-3-Clause / Apache-2.0 (upstream) | ONNX | Voz unica LJSpeech, empaquetado para phoonnx |
| Coqui TTS VITS original (v0.6.1) | VITS | en-US | Apache-2.0 | PyTorch | Requiere el toolkit Coqui TTS |
| Piper (voces en_US) | VITS | multi-idioma | MIT | ONNX | Ecosistema activo, multiples voces, optimizado para Raspberry Pi |
| Kokoro TTS | StyleTTS2 / arquitectura propia | multi-idioma | Apache-2.0 | ONNX / PyTorch | Modelo mas reciente, mayor calidad percibida |

La comparacion con Piper y Kokoro es orientativa: no se dispone de datos de benchmarks en la informacion proporcionada para cuantificar diferencias de calidad o latencia.

## Limitaciones y advertencias

- Voz unica: al entrenarse sobre LJSpeech, solo genera una voz femenina; no permite seleccion de hablante ni clonacion.
- Solo ingles estadounidense: no soporta otros idiomas ni acentos.
- Modelo heredado: Coqui ceso operaciones; el modelo no recibe mejoras y su calidad queda por debajo de sistemas TTS neuronales recientes.
- Dependencia de espeak-ng: la calidad de pronunciacion depende del fonemizador; con el port espyak algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Riesgo de alucinacion acustica: como todo TTS, puede generar artefactos o pronunciaciones incorrectas en texto no visto, siglas o nombres propios.
- Ambiguedad de licencia: el repositorio declara BSD-3-Clause, pero la model card cita Apache-2.0 para el modelo upstream; conviene verificar antes de uso comercial.
- Sin benchmarks publicados: no hay metricas objetivas de calidad que permitan evaluar su idoneidad en produccion.
- Sin soporte de SSML avanzado documentado: el control de prosodia es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-en-ljspeech-vits
- Modelo upstream (Coqui TTS v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--vits.zip
- phoonnx (libreria de inferencia): https://github.com/TigreGotico/phoonnx
- scriptconv (front-end de texto): https://github.com/TigreGotico/scriptconv
- phoonnx.js (ejecucion en navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
