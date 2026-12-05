# Phoonnx/vits-es_es-alejandro

## Resumen

vits-es_es-alejandro es un modelo de sintesis de voz (text-to-speech) en espanol de Espana, desarrollado originalmente por el HiTZ Center de la Universidad del Pais Vasco con el nombre HiTZ/TTS-es_alejandro y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema neuronal end-to-end que transforma texto en forma de onda de audio sin necesidad de un vocoder externo.

El modelo esta orientado a la sintesis de voz en castellano (es-ES) a partir de fonemas en alfabeto IPA generados por el fonemizador AhoTTS, integrado en la libreria scriptconv. Su empaquetado como ONNX lo hace especialmente adecuado para despliegue en entornos de produccion ligeros, incluidos asistentes de voz como OVOS/Mycroft, donde se integra mediante el plugin ovos-tts-plugin-phoonnx.

Con un tamano de repositorio de aproximadamente 0,1 GB, se trata de un modelo compacto pensado para inferencia en CPU o GPU de gama baja, con licencia Apache 2.0 que permite uso comercial. Su relevancia actual radica en la escasez de modelos TTS en castellano con licencia permisiva y formato ONNX listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | es-ES (espanol de Espana) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas ahotts en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional condicionado por alineamiento monotono, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo. El entrenamiento se realiza con aprendizaje adversarial junto con una perdida de reconstruccion espectral, lo que permite generar formas de onda de audio directamente desde la secuencia de fonemas sin vocoder separado. Esta arquitectura produce voces naturales con prosodia razonable y es notablemente eficiente en inferencia.

El modelo original fue entrenado por el HiTZ Center sobre un corpus de voz en castellano correspondiente al hablante "alejandro". No se dispone en la informacion proporcionada del numero de horas de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de fine-tuning adicionales. El empaquetado de Phoonnx exporta los pesos a ONNX y define el front-end de texto mediante el fonemizador AhoTTSPhonemizer de scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz en espanol de Espana a partir de texto plano.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Conversion texto a fonemas IPA mediante el fonemizador AhoTTS integrado en scriptconv.
- Integracion con asistentes de voz OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en formato ONNX, apta para CPU y GPU sin dependencias de frameworks pesados.
- Voz unica de hablante (no es un modelo multi-hablante ni clonable).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz domesticos: integracion directa en OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx para dotar de voz en castellano a asistentes locales, con inferencia ONNX ligera que puede ejecutarse en dispositivos de bajos recursos.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en aplicaciones de monitorizacion o domotica, donde el modelo compacto permite generar audio en tiempo real sin latencia perceptible.
- Accesibilidad: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en castellano, aprovechando la licencia Apache 2.0 para distribucion comercial.
- Generacion de audiolibros o podcasts automatizados: sintesis por lotes de parrafos largos divididos en frases, con la ventaja de un modelo de 0,1 GB que permite procesar grandes volumenes en CPU.
- Prototipado de interfaces conversacionales: entornos de desarrollo que necesitan una voz en espanol rapidamente desplegable sin depender de APIs en la nube, gracias al formato ONNX y a la instalacion via pip.
- Sistemas embebidos y edge computing: despliegue en dispositivos con recursos limitados (Raspberry Pi, mini-PC) donde un modelo VITS ONNX de bajo peso es viable frente a alternativas basadas en transformers de mayor tamano.
- Pruebas automatizadas de pipelines de audio: generacion de audio sintetico en castellano para tests de integracion de sistemas de reconocimiento de voz o de calidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB), la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 3060, RTX 4090, A100, H100); el modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; integracion en OVOS/Mycroft con `ovos-tts-plugin-phoonnx`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-es_es-alejandro (Phoonnx) | VITS | es-ES | Apache 2.0 | ONNX | Hugging Face |
| HiTZ/TTS-es_alejandro | VITS | es-ES | Apache 2.0 | no disponible | Hugging Face (upstream) |
| Otros modelos VITS empaquetados por Phoonnx | VITS | varios | segun modelo | ONNX | coleccion VITS de Phoonnx |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos concretos con especificaciones verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Voz unica: el modelo sintetiza exclusivamente la voz del hablante "alejandro"; no permite seleccion de hablante ni clonacion.
- Idioma restringido a es-ES: no se garantiza calidad en otras variantes del espanol ni en otros idiomas.
- Dependencia del front-end: la calidad de sintesis depende del fonemizador AhoTTS de scriptconv; errores de normalizacion o fonemizacion afectan directamente al audio.
- Riesgo de alucinacion acustica: como todo modelo TTS generativo, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en palabras ambiguas, siglas o nombres propios.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre una unica voz, el modelo hereda las caracteristicas del hablante (acento, timbre, velocidad).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-es_alejandro y de las dependencias (scriptconv, phoonnx) antes de distribuir en produccion.
- Sin benchmarks publicados: no hay metricas objetivas (MOS, WER) disponibles para evaluar la calidad de sintesis.
- Madurez: el modelo tiene pocas descargas (129) y ningun "like", por lo que su validacion en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_es-alejandro
- Modelo upstream: https://huggingface.co/HiTZ/TTS-es_alejandro
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS: no disponible en la informacion proporcionada
