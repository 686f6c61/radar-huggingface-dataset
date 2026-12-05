# Phoonnx/vits-hitz-gl_sabela

## Resumen

vits-hitz-gl_sabela es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el centro HiTZ (Universidad del Pais Vasco) bajo el identificador HiTZ/TTS-gl_sabela y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en gallego (gl-ES) en audio inteligible, tomando como entrada fonemas generados por el fonemizador Cotovia.

El modelo resuelve la necesidad de sintesis de voz en gallego dentro del ecosistema de asistentes de voz open source, especialmente en OVOS (Open Voice OS), donde se integra mediante el plugin ovos-tts-plugin-phoonnx. Su empaquetado en ONNX elimina la dependencia de frameworks de aprendizaje profundo pesados y facilita el despliegue en entornos con recursos limitados.

Con un tamano de repositorio de 0,1 GB, se trata de un modelo compacto orientado a inferencia en CPU o GPU de gama baja. La licencia Apache 2.0 permite uso comercial sin restricciones significativas. Es relevante para desarrolladores que necesitan TTS en gallego sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con VAE + normalizing flows + decoder HiFi-GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, normalizing flows y un decoder generativo basado en HiFi-GAN para producir audio de forma directa desde fonemas. El modelo original fue entrenado por HiTZ Center; la model card no detalla el numero de horas de audio, la composicion del dataset ni si se aplico entrenamiento adversarial o fine-tuning adicional.

El empaquetado de Phoonnx anade una capa de conversion de texto a fonemas mediante scriptconv, concretamente el fonemizador CotoviaPhonemizer del modulo scriptconv_copyleft.phonemizers.gl, que normaliza el texto y lo transforma al alfabeto Cotovia antes de la inferencia. No se dispone de informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la documentacion proporcionada.

## Capacidades

- Sintesis de voz en gallego (gl-ES) a partir de texto escrito.
- Conversion de texto a fonemas mediante el fonemizador Cotovia integrado en scriptconv.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con OVOS como plugin de TTS (ovos-tts-plugin-phoonnx).
- Ejecucion en formato ONNX, lo que permite inferencia sin dependencias de PyTorch en produccion.
- No soporta tool calling, agentes, vision ni audio de entrada.
- No dispone de modo thinking ni capacidades de razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al gallego.

## Casos de uso

- Asistentes de voz en gallego: integracion en OVOS mediante el plugin ovos-tts-plugin-phoonnx para responder a comandos de voz y consultas en gallego con sintesis local sin conexion a internet.
- Lectura de contenido web en gallego: conversion de articulos, noticias o documentacion a audio para aplicaciones de accesibilidad o podcasts automatizados, usando la API de phoonnx para generar ficheros WAV.
- Sistemas de navegacion o avisos por voz: generacion de mensajes hablados en gallego en entornos embebidos gracias al formato ONNX y al reducido tamano del modelo (0,1 GB).
- Audiolibros y contenido educativo: sintesis de textos largos en gallego dividiendo el texto en frases y concatenando los WAV resultantes, con el fonemizador Cotovia asegurando la pronunciacion correcta.
- Prototipado de interfaces conversacionales: uso del modelo como componente TTS en pipelines de investigacion sobre interaccion oral en lenguas minoritarias, con licencia Apache 2.0 que facilita la publicacion de resultados.
- Automatizacion de avisos institucionales: generacion de mensajes de voz en gallego para administraciones publicas o servicios de atencion telefonica, sin coste de API y con despliegue on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) se estima un consumo de memoria muy reducido, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requiere una GPU de datacenter. Funciona en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; integracion en OVOS mediante ovos-tts-plugin-phoonnx. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-hitz-gl_sabela (este) | VITS | Gallego (gl-ES) | 0,1 GB | Apache 2.0 | ONNX |
| HiTZ/TTS-gl_sabela | VITS | Gallego (gl-ES) | no disponible | Apache 2.0 | no disponible |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Multiples | variable | variable | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza gallego; no admite otros idiomas ni cambio de voz o estilo.
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse con benchmarks de lenguaje.
- Posibles sesgos acusticos derivados del corpus de entrenamiento original de HiTZ, no documentados en la model card.
- La calidad de la sintesis depende de la correcta fonemizacion por parte de Cotovia; errores en la normalizacion del texto pueden producir pronunciaciones incorrectas.
- No se documentan limitaciones de longitud de entrada; textos muy largos deben dividirse manualmente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-gl_sabela y de las dependencias (scriptconv, Cotovia) antes de desplegar en produccion.
- El modelo fue creado y actualizado en fechas futuras segun los metadatos (2026), lo que puede indicar inconsistencias en el registro; conviene verificar la version real antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-gl_sabela
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_sabela
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
