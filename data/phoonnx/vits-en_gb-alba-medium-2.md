# Phoonnx/vits-en_gb-alba-medium

## Resumen

vits-en_gb-alba-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y reempaquetado por Phoonnx para su libreria de inferencia ONNX. Concretamente, se trata de la voz en ingles britanico (en-GB) denominada "alba" en su variante de calidad media, exportada al formato ONNX para su ejecucion ligera en Python y en el ecosistema OVOS.

El modelo resuelve la conversion de texto a audio en ingles britanico con una huella de almacenamiento muy reducida (el repositorio completo ocupa aproximadamente 0,1 GB), lo que lo hace adecuado para despliegues en dispositivos con recursos limitados, asistentes de voz embebidos y aplicaciones de sintesis en tiempo real. No es un modelo de lenguaje generativo ni un sistema multimodal: su unica funcion es la sintesis de voz a partir de fonemas.

Es relevante en el contexto de las herramientas de voz open source porque forma parte de la coleccion de voces VITS empaquetadas para phoonnx, una libreria que unifica la carga y ejecucion de estas voces. Cabe senalar que el autor indica que esta version ha sido reemplazada por una version retreinada sobre los modelos base de Piper 1.5 (vits-en_gb-alba-medium-espeak-v2), por lo que este repositorio debe considerarse legacy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | ingles britanico (en-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional condicionado por alineamiento monotono y un decodificador generativo basado en redes adversarias generativas (GAN), con un discriminador multiperiodo para el entrenamiento. Esta arquitectura permite generar audio de forma directa a partir de fonemas sin necesidad de un modelo acustico y un vocoder separados.

La entrada del modelo son fonemas en alfabeto IPA generados mediante espeak-ng, no texto crudo. El modelo original fue entrenado por Rhasspy como parte de las voces Piper y posteriormente exportado a ONNX por Phoonnx. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional en la informacion proporcionada. El autor menciona que la version sucesora fue retreinada sobre los modelos base de Piper 1.5, lo que sugiere que esta version se entreno sobre una base anterior.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles britanico a partir de texto de entrada.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Fonemizacion de entrada mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo de sintesis.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi, sistemas empotrados) gracias a su tamano reducido en ONNX y su licencia MIT, generando respuestas habladas en ingles britanico.
- Lectura de notificaciones y alertas: en aplicaciones de monitorizacion o domotica, el modelo sintetiza mensajes cortos en tiempo real sin requerir infraestructura GPU.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual, con una voz natural en en-GB.
- Integracion en OVOS/Mycroft: seleccionando la voz `piper/en_GB-alba-medium` en `mycroft.conf`, el modelo actua como motor TTS del asistente.
- Generacion de audio para prototipos y demos: util para crear narraciones o avisos en aplicaciones web mediante phoonnx.js en el navegador.
- Sistemas de respuesta interactiva de voz (IVR): sintesis de prompts y menus telefonicos en ingles britanico con baja latencia y sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de aproximadamente 0,1 GB, es probable que quepa en CPU sin GPU dedicada, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. Requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-en_gb-alba-medium (este) | VITS | en-GB | MIT | ONNX | Version legacy, reemplazada por v2 |
| vits-en_gb-alba-medium-espeak-v2 | VITS | en-GB | MIT | ONNX | Retrenada sobre Piper 1.5, sucesora directa |
| Otras voces Piper en-GB (p. ej. variantes de rhasspy/piper-voices) | VITS | en-GB | MIT | ONNX | Misma familia, distinta voz o calidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo legacy: el autor indica explicitamente que esta version ha sido reemplazada por `Phoonnx/vits-en_gb-alba-medium-espeak-v2`, por lo que se recomienda usar la sucesora en nuevos desarrollos.
- Solo soporta ingles britanico; no es multilingue.
- La entrada debe ser texto en en-GB; la calidad depende de la fonemizacion con espeak-ng. El uso del port espyak puede producir pronunciaciones incorrectas en algunas palabras, segun advierte el autor.
- Riesgo de alucinacion en el sentido de pronunciacion erronea o prosodia inadecuada en textos fuera de dominio, aunque no se documenta cuantitativamente.
- No se dispone de informacion sobre sesgos de voz (genero, acento, edad) ni sobre la composicion del dataset de entrenamiento.
- Licencia MIT permite uso comercial, pero se recomienda verificar la licencia upstream de rhasspy/piper-voices, que el autor declara como MIT.
- Requiere espeak-ng instalado en el sistema para la fonemizacion, lo que anade una dependencia externa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-alba-medium
- Version sucesora: https://huggingface.co/Phoonnx/vits-en_gb-alba-medium-espeak-v2
- Upstream (Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/alba/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
