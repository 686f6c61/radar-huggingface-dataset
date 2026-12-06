# Phoonnx/vits-sw-lanfrica-low-gruut

## Resumen

vits-sw-lanfrica-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su sistema de voces Mimic 3 y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en suajili (sw) a audio inteligible, tomando como entrada fonemas generados por el fonemizador gruut en alfabeto IPA. Su publicacion responde a la necesidad de voces TTS ligeras y desplegables en entornos con recursos limitados, como asistentes de voz embebidos y sistemas OVOS.

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un diseno generativo condicional que combina un encoder de texto, un prior normalizing flow y un decoder basado en HiFi-GAN para producir waveforms directamente desde fonemas, sin necesidad de un vocoder externo. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto orientado a inferencia en CPU o GPU de gama baja. La etiqueta "low" en el nombre hace referencia a la variante de calidad reducida del catalogo de Mycroft, pensada para latencia baja y huella de memoria pequena.

Es relevante ahora porque cubre un idioma con escasa representacion en el ecosistema TTS open source (el suajili) y porque su empaquetado en ONNX y su integracion con phoonnx y OVOS lo hacen directamente utilizable en asistentes de voz de codigo abierto. La licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS generativo con normalizing flows y decoder HiFi-GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo declara 0,1 GB) |
| Idiomas soportados | suajili (sw) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que integra en un unico modelo un encoder de texto condicionado por alineamiento monotono, un prior normalizing flow, un decoder generativo basado en HiFi-GAN y un discriminador adversarial multi-periodo entrenado conjuntamente. Este diseno elimina la necesidad de un vocoder separado y permite generar waveforms directamente desde la secuencia de fonemas, con calidad natural y prosodia aprendida. La variante "low" del catalogo de Mycroft corresponde a una configuracion reducida en capacidad y tamano, orientada a despliegue ligero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. El modelo procede del repositorio MycroftAI/mimic3-voices, que agrupa voces entrenadas para el sistema Mimic 3; el front-end de texto se delega a scriptconv con el fonemizador gruut, que normaliza el texto y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Sintesis de voz a partir de texto en suajili (sw), con salida en formato WAV.
- Generacion de audio end-to-end sin vocoder externo, gracias al decoder HiFi-GAN integrado en VITS.
- Procesamiento de texto mediante fonemizacion gruut en alfabeto IPA, con normalizacion previa por scriptconv.
- Inferencia en ONNX, lo que permite ejecucion en CPU y en entornos sin GPU.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al suajili.

## Casos de uso

- Asistentes de voz embebidos en suajili: el modelo puede integrarse en OVOS o en cualquier aplicacion que use phoonnx para leer respuestas del asistente en voz alta, con una huella de 0,1 GB adecuada para dispositivos de recursos limitados.
- Lectura de notificaciones y alertas en sistemas IoT: al ser un modelo ONNX ligero, puede desplegarse en Raspberry Pi o dispositivos similares para sintetizar mensajes cortos en suajili sin conexion a la nube.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de lectura de pantalla para usuarios suajili, con latencia baja gracias a la variante "low".
- Locucion automatizada de contenido educativo: generacion de audios para cursos o materiales formativos en suajili, donde la calidad "low" es suficiente y el coste computacional es minimo.
- Prototipado de interfaces conversacionales: desarrollo rapido de demos de voz en suajili sin necesidad de entrenar un modelo propio, usando el pipeline de phoonnx y scriptconv.
- Generacion de avisos de servicio publico: sintesis de mensajes de informacion ciudadana en suajili para su difusion en radios comunitarias o altavoces, con licencia CC-BY-SA-4.0 que permite uso institucional.
- Investigacion en TTS de bajos recursos: el modelo sirve como linea base para experimentos de sintesis en lenguas africanas y para comparar tecnicas de fonemizacion con gruut frente a otros enfoques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en sistemas sin GPU.
- Opciones de despliegue: phoonnx (Python y OVOS), con backend ONNX Runtime; integracion mediante ovos-tts-plugin-phoonnx.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la variante "low" sugiere latencia reducida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano repo | Licencia | Formato |
|---|---|---|---|---|---|
| vits-sw-lanfrica-low-gruut | VITS | suajili (sw) | 0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS de Mycroft (mimic3-voices) | VITS | varios | variable | CC-BY-SA-4.0 | ONNX |
| Coqui TTS (modelos multilingues) | VITS / Tacotron2 | varios | variable | MPL-2.0 / otras | PyTorch, ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza suajili (sw); no soporta otros idiomas.
- Calidad "low": la variante lanfrica_low esta disenada para priorizar latencia y tamano sobre naturalidad, por lo que la prosodia y la expresividad pueden ser limitadas.
- Dependencia del fonemizador gruut: la calidad de sintesis depende de la correcta fonemizacion del texto de entrada; errores en la normalizacion o en la conversion a IPA degradan el audio.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos o pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento.
- Sesgos: no se documentan sesgos especificos, pero al proceder de un corpus de Mycroft AI puede reflejar las caracteristicas de la variedad de suajili presente en dicho corpus.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; es necesario revisar las condiciones de atribucion al distribuir el modelo o sus salidas.
- Sin garantias de produccion: no se documentan pruebas de robustez, latencia ni calidad en entornos de produccion; se recomienda validacion propia antes de desplegar.
- Repositorio con pocas descargas (70) y sin likes, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-sw-lanfrica-low-gruut
- Repositorio upstream (MycroftAI/mimic3-voices, voz sw/lanfrica_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/sw/lanfrica_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS: no disponible en la informacion proporcionada
