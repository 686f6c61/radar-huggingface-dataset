# Phoonnx/vits-sw_cd-lanfrica-medium-espeak

## Resumen

vits-sw_cd-lanfrica-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en swahili (variante de la Republica Democratica del Congo, sw-CD) en audio inteligible, usando fonemas generados por espeak-ng como entrada al sintetizador. Su relevancia radica en que cubre una lengua de bajos recursos con un modelo ligero y desplegable en local, sin dependencia de servicios en la nube.

El repositorio tiene un tamano de 0,1 GB y se distribuye en formato ONNX, lo que permite ejecucion en CPU y en dispositivos de borde. La entrada de texto no es texto plano directo: el front-end convierte el texto a fonemas IPA mediante espeak-ng (o la implementacion espyak) antes de alimentar el modelo. Esto condiciona tanto la integracion como la calidad de la pronunciacion.

Es importante senalar que esta version concreta ha sido reemplazada por el autor: el modelo vits-sw_cd-lanfrica-medium-espeak-v2, reentrenado sobre los modelos base de Piper 1.5, sustituye a este repositorio. Para nuevos despliegues conviene evaluar la version v2, aunque esta ficha documenta la version disponible en el repositorio indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repositorio no detalla variantes cuantizadas) |
| Idiomas soportados | sw-CD (swahili, variante de la Republica Democratica del Congo) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variactonal, un decoder basado en flujos normalizadores y un discriminador adversarial multi-periodo durante el entrenamiento. El modelo genera audio directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia, lo que simplifica el despliegue y reduce la latencia.

Este modelo concreto es un empaquetado del voice sw_CD/lanfrica/medium del proyecto Piper de Rhasspy. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado mas alla del entrenamiento estandar de Piper. El autor indica que la version v2 de esta voz fue reentrenada sobre los modelos base de Piper 1.5, lo que sugiere que esta version se entreno sobre una base anterior. La innovacion practica del empaquetado es la integracion con phoonnx y scriptconv, que gestionan la normalizacion de texto y la fonemizacion via espeak-ng.

## Capacidades

- Sintesis de voz a partir de texto en swahili (sw-CD), con salida en formato WAV.
- Fonemizacion mediante espeak-ng (o espyak como alternativa), con entrada en alfabeto IPA.
- Inferencia en local sobre ONNX, sin dependencia de API externa.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada a la variante sw-CD; no cubre otros idiomas.

## Casos de uso

- Asistentes de voz en swahili para OVOS: el modelo se integra como plugin TTS y permite que un asistente domestico responda en sw-CD con sintesis local, sin enviar texto a servicios externos.
- Lectura de contenido en aplicaciones moviles offline: al ser un modelo ONNX de 0,1 GB, puede empaquetarse en una app para leer noticias o mensajes en swahili sin conexion.
- Accesibilidad para personas con discapacidad visual: conversion de texto a audio en sw-CD para lectores de pantalla en entornos de bajos recursos.
- Sistemas de anuncios publicos o kioscos: generacion de mensajes hablados en swahili para terminales de transporte o puntos de informacion, con inferencia en CPU.
- Prototipado de interfaces conversacionales: al integrarse con phoonnx y scriptconv, permite construir rapidamente demos de TTS en sw-CD para validar experiencias de usuario antes de invertir en modelos mayores.
- Investigacion en lenguas de bajos recursos: sirve como linea base reproducible para comparar tecnicas de sintesis en swahili, dado su licencia MIT y su formato ONNX abierto.
- Generacion de audiolibros o material educativo: sintesis por frases de textos largos en sw-CD, con la salvedad de que la calidad depende de la fonemizacion correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) el modelo es muy ligero y cabe holgadamente en memoria de CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria, aunque el uso previsto es CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-sw_cd-lanfrica-medium-espeak (este) | VITS | sw-CD | fonemas espeak (IPA) | MIT | ONNX | Hugging Face, 93 descargas |
| vits-sw_cd-lanfrica-medium-espeak-v2 | VITS (base Piper 1.5) | sw-CD | fonemas espeak (IPA) | MIT (segun upstream) | ONNX | Hugging Face, reemplaza a este |
| Otras voces Piper para swahili | VITS | sw | fonemas espeak | MIT | ONNX | Coleccion Piper de Rhasspy |

La comparativa se limita a variantes del mismo linaje Piper, ya que no se dispone de datos de benchmarks ni de otros modelos TTS en swahili en la informacion proporcionada. La version v2 es la alternativa directa recomendada por el propio autor.

## Limitaciones y advertencias

- Modelo reemplazado: el autor indica que la version v2 sustituye a este repositorio; usarlo en produccion nueva conlleva riesgo de quedar sin mantenimiento.
- Dependencia de espeak-ng: sin espeak-ng instalado, la fonemizacion puede ser incorrecta; con espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura limitada a sw-CD: no soporta otros idiomas ni variantes del swahili fuera de la indicada.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o con ortografia atipica, al depender de la fonemizacion automatica.
- No se han publicado datos de sesgos, calidad subjetiva (MOS) ni evaluaciones de robustez en la informacion disponible.
- Licencia MIT declarada por el upstream, lo que en principio permite uso comercial, pero conviene verificar la cadena de licencias del proyecto Piper y de los datos de entrenamiento originales.
- Al ser un modelo TTS, no debe evaluarse con criterios de LLM (razonamiento, tool calling, contexto largo); su unico proposito es la sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-sw_cd-lanfrica-medium-espeak
- Version v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-sw_cd-lanfrica-medium-espeak-v2
- Upstream Piper (rhasspy/piper-voices, sw/sw_CD/lanfrica/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/sw/sw_CD/lanfrica/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
