# Phoonnx/vits-en_gb-aru-medium-espeak

## Resumen

vits-en_gb-aru-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo toma fonemas en alfabeto IPA generados por espeak-ng como entrada y produce audio en ingles britanico (en-GB). Su relevancia radica en que es un modelo ligero, de licencia MIT y formato ONNX, pensado para inferencia local eficiente en entornos como asistentes de voz OVOS/Mycroft.

El repositorio ocupa aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos de voz compactos aptos para dispositivos con recursos limitados. La voz concreta corresponde al hablante "aru" en calidad media del arbol de voces de Piper para en_GB. Es importante senalar que este repositorio ha sido sustituido por una version reentrenada sobre los modelos base de Piper 1.5 (vits-en_gb-aru-medium-espeak-v2), por lo que se considera una version heredada.

El modelo no procesa texto directamente: requiere un front-end de normalizacion y fonemizacion (scriptconv con espeak) que convierte el texto de entrada en la secuencia de fonemas IPA que consume la red. Esta separacion entre front-end y acustica es caracteristica del ecosistema Piper y condiciona tanto el despliegue como la calidad de pronunciacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor original | Rhasspy (Piper) |
| Empaquetado | Phoonnx |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un modelo generativo condicional de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial en entrenamiento. VITS produce audio de forma no autoregresiva en una sola pasada, lo que permite latencias bajas y sintesis rapida en CPU. La entrada no es texto en crudo sino fonemas IPA producidos por espeak-ng, de modo que el modelo aprende la correspondencia entre secuencia fonetica y forma de onda.

Segun la model card, la voz fue reentrenada por el upstream sobre los modelos base de Piper 1.5, y esa version reentrenada se publica como repositorio separado (vits-en_gb-aru-medium-espeak-v2), que reemplaza a este. No se detallan en la informacion disponible el numero de tokens de audio, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial, ya que no son procedimientos habituales en modelos TTS de este tipo. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico, previa conversion a fonemas IPA mediante espeak-ng.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Entrada fonetica controlable: al trabajar sobre fonemas, permite cierto control sobre la pronunciacion si se manipula la secuencia IPA.
- Integracion con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al ingles britanico.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se integra como modulo TTS mediante el plugin oficial y permite respuestas habladas en ingles britanico sin depender de servicios en la nube, gracias a su formato ONNX y su tamano reducido.
- Lectura de notificaciones y alertas en dispositivos embebidos: su huella de ~0,1 GB y la inferencia no autoregresiva de VITS lo hacen adecuado para Raspberry Pi y hardware de recursos limitados que necesitan sintesis en tiempo casi real.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de escritorio o web, con la ventaja de que phoonnx.js permite ejecutar la sintesis directamente en el navegador.
- Pruebas y desarrollo de pipelines de voz: util como voz de referencia para validar integraciones de TTS, comparar calidades entre voces Piper o medir latencias en distintas plataformas antes de migrar a la version v2.
- Generacion de audiolibros o contenido narrado de forma por lotes: la API de sintesis a WAV permite procesar textos largos dividiendolos en frases y concatenando la salida.
- Prototipado de interfaces conversacionales: sirve para construir demos de asistentes por voz en ingles britanico con coste cero de licencia (MIT) y sin llamadas a APIs externas.
- Investigacion en fonetica y TTS: al aceptar fonemas IPA como entrada, permite experimentar con transcripciones controladas y estudiar el comportamiento del modelo ante variaciones foneticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) se trata de un modelo muy ligero que cabe holgadamente en memoria de CPU.
- GPU recomendadas: no se especifican; al ser un modelo VITS ONNX de calidad media, la inferencia en CPU es viable y no requiere GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna, aunque no es necesario su uso.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y phoonnx.js en el navegador. Requiere espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]` con el port espyak).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-en_gb-aru-medium-espeak (este) | VITS | en-GB | MIT | ONNX | Version heredada, sustituida por v2 |
| vits-en_gb-aru-medium-espeak-v2 | VITS | en-GB | MIT | ONNX | Reentrenada sobre Piper 1.5; reemplaza a este repositorio |
| Otras voces Piper en_GB (p. ej. alba, northern_english_male) | VITS | en-GB | MIT | ONNX | Mismo ecosistema y front-end espeak; calidad y hablante distintos |

No se dispone de datos de rendimiento comparativo entre estas voces en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio obsoleto: la model card indica que la version reentrenada (vits-en_gb-aru-medium-espeak-v2) reemplaza a este modelo; se recomienda usar la v2 para nuevos despliegues.
- Dependencia de espeak-ng: sin espeak-ng instalado, el uso del port espyak puede producir pronunciaciones incorrectas en algunas palabras, ya que sus fonemas difieren de los de espeak-ng.
- Solo ingles britanico: no soporta otros idiomas ni variantes regionales del ingles.
- Riesgo de errores de pronunciacion en palabras poco frecuentes, nombres propios, siglas o texto no normalizado correctamente por el front-end.
- Calidad "medium": la voz es de calidad media dentro de Piper, inferior a voces de mayor tamano o a sistemas neuronales comerciales.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta herramientas; cualquier expectativa en ese sentido queda fuera de su alcance.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del upstream (rhasspy/piper-voices) y de espeak-ng en el despliegue final.
- No se detallan sesgos especificos del hablante ni del dataset de entrenamiento en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-aru-medium-espeak
- Version reentrenada que lo reemplaza: https://huggingface.co/Phoonnx/vits-en_gb-aru-medium-espeak-v2
- Upstream en Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/aru/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion de modelos VITS empaquetados: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
