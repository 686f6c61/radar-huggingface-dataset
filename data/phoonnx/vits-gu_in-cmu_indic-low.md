# Phoonnx/vits-gu_in-cmu_indic-low

## Resumen

vits-gu_in-cmu_indic-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic3 y empaquetado por Phoonnx en formato ONNX para su libreria de TTS homonima. El modelo convierte texto en gujarati (codigo de idioma `gu`, variante `gu-IN`) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA.

Se trata de una voz de baja calidad ("low") dentro del catalogo de Mycroft, pensada para priorizar velocidad y ligereza frente a naturalidad. El repositorio ocupa apenas 0,1 GB, lo que lo hace adecuado para entornos con recursos limitados, como asistentes de voz embebidos, dispositivos de gama baja o sistemas OVOS (Open Voice OS).

Su relevancia actual es acotada: no es un modelo de proposito general ni compite con los grandes sistemas TTS neuronales, sino que cubre un nicho concreto, la sintesis en gujarati dentro del ecosistema de codigo abierto OVOS/Mycroft, con una licencia CC-BY-SA-4.0 que permite uso comercial con atribucion y compartir-al-igual. La informacion disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gujarati (`gu`, `gu-IN`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con aprendizaje adversarial, junto con un modulo de alineamiento monotono para aprender la correspondencia entre fonemas y frames de audio. Permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado.

No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino. El modelo procede del repositorio MycroftAI/mimic3-voices, en la ruta `voices/gu_IN/cmu-indic_low`, y Phoonnx lo ha reempaquetado en ONNX para su ejecucion con la libreria phoonnx. La etiqueta "low" sugiere una variante de baja calidad o menor tamano dentro del catalogo, pero no se detalla en la informacion disponible en que consiste esa reduccion.

## Capacidades

- Sintesis de voz a partir de texto en gujarati, con salida en formato WAV.
- Conversion de texto a fonemas mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Integracion con la libreria phoonnx en Python mediante `TTSModelManager`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js (que soporta voces VITS con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al gujarati.

## Casos de uso

- Asistentes de voz en gujarati sobre OVOS: el modelo se selecciona como voz del plugin `ovos-tts-plugin-phoonnx` en `mycroft.conf` para que el asistente responda oralmente en gujarati en dispositivos de bajos recursos.
- Lectura de notificaciones y avisos en aplicaciones moviles o de escritorio: al ocupar 0,1 GB y ejecutarse en ONNX, puede empaquetarse en apps que necesiten leer texto en gujarati sin depender de la nube.
- Accesibilidad para personas con discapacidad visual: conversion de contenido textual en gujarati a audio para lectores de pantalla o sistemas de asistencia.
- Sistemas de informacion publica en kioscos o paneles: anuncios automatizados en gujarati en estaciones, aeropuertos o edificios publicos con hardware modesto.
- Prototipado rapido de interfaces de voz en gujarati: permite validar flujos conversacionales con una voz funcional antes de invertir en un modelo TTS de mayor calidad.
- Generacion de audiolibros o contenido educativo en gujarati para distribucion offline, donde el tamano reducido y la licencia CC-BY-SA-4.0 facilitan la redistribucion.
- Pruebas automatizadas de pipelines de voz: sirve como voz de referencia ligera en tests de integracion de sistemas TTS sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) es previsible que quepa en CPU y en GPUs de gama baja, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible. Al ser un modelo ONNX pequeno, es probable que funcione en CPU sin GPU dedicada, aunque no se especifica.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, pero no se confirma.
- Opciones de despliegue: libreria phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), phoonnx.js en navegador, y runtime ONNX subyacente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-gu_in-cmu_indic-low | VITS (ONNX) | gujarati | 0,1 GB | CC-BY-SA-4.0 | Hugging Face, phoonnx |
| Otras voces VITS de Mycroft (mimic3-voices) | VITS | multiples | variable | CC-BY-SA-4.0 (segun upstream) | GitHub MycroftAI/mimic3-voices |
| Modelos TTS neuronales de gran escala (p. ej. familias comerciales) | variable | multiples | varios GB | propietaria o restrictiva | APIs comerciales |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Calidad de voz baja por diseno (etiqueta "low"): no apta para produccion que requiera naturalidad alta.
- Dependencia de espeak-ng: si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura limitada al gujarati; no es multilingue.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o con grafias poco comunes, al depender de la fonemizacion de espeak.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y que las obras derivadas se compartan bajo la misma licencia.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.
- No es un modelo de lenguaje: no genera texto, razona ni soporta tool calling; cualquier uso fuera de TTS es inadecuado.
- El repositorio tiene muy pocas descargas (100) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-gu_in-cmu_indic-low
- Repositorio upstream (MycroftAI/mimic3-voices, voz gu_IN/cmu-indic_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/gu_IN/cmu-indic_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion de voces VITS para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
