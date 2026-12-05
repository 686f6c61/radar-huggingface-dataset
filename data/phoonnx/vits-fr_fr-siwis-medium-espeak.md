# Phoonnx/vits-fr_fr-siwis-medium-espeak

## Resumen

vits-fr_fr-siwis-medium-espeak es un modelo de sintesis de voz (text-to-speech) en frances de Francia, empaquetado por Phoonnx a partir del modelo original de Rhasspy incluido en el repositorio piper-voices (ruta fr/fr_FR/siwis/medium). No es un modelo de lenguaje: es un sistema TTS neuronal basado en la arquitectura VITS, distribuido en formato ONNX para su uso con la libreria phoonnx, que lo ejecuta tanto en Python como en el asistente OVOS.

El modelo toma como entrada fonemas generados por espeak-ng en alfabeto IPA, no texto en bruto; la conversion de texto a fonemas la realiza la libreria scriptconv mediante su componente EspeakPhonemizer. El repositorio pesa aproximadamente 0,1 GB, lo que corresponde a una voz de tamano "medium" dentro de la familia Piper, y esta bajo licencia MIT.

Es relevante ahora sobre todo por su caracter de pieza de infraestructura: permite sintesis de voz en frances completamente offline y ligera dentro del ecosistema OVOS/phoonnx. Conviene senalar que el propio autor indica que este repositorio ha sido reemplazado por la version reentrenada vits-fr_fr-siwis-medium-espeak-v2, que usa los modelos base de Piper 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es una frase en fr-FR) |
| Tipos de cuantizacion | no disponible (pesos ya distribuidos en ONNX) |
| Idiomas soportados | frances de Francia (fr-FR) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Autor upstream | Rhasspy (piper-voices, fr/fr_FR/siwis/medium) |
| Empaquetado | Phoonnx (libreria phoonnx) |
| Tamano del repositorio | aproximadamente 0,1 GB |
| Identificador de voz | piper/fr_FR-siwis-medium |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema neuronal de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial durante el entrenamiento. La entrada no es texto plano sino fonemas en IPA producidos por espeak-ng, lo que fija la pronunciacion a traves del fonemizador y hace que la calidad dependa tanto del modelo acustico como de la calidad de la transcripcion fonetica.

Los detalles de entrenamiento (numero de horas de audio, composicion del corpus siwis, numero de pasos, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card si indica que la voz original fue reentrenada por el proyecto upstream sobre los modelos base de Piper 1.5, y que esa version reentrenada se publica como vits-fr_fr-siwis-medium-espeak-v2, reemplazando a este repositorio. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Sintesis de voz en frances de Francia (fr-FR) a partir de texto, mediante conversion previa a fonemas espeak en IPA.
- Generacion de audio en formato WAV a traves de la API `synthesize_wav` de phoonnx.
- Ejecucion offline y local: no requiere servicios en la nube ni conexion a internet en tiempo de inferencia.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecucion en navegador a traves de phoonnx.js, con entrada espeak o unicode, segun el proyecto relacionado.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al frances; no se declaran otros idiomas.

## Casos de uso

- Asistente de voz domestico offline: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, el modelo permite que un asistente local responda en frances sin enviar texto a servicios externos, algo adecuado por su tamano reducido (0,1 GB) y su licencia MIT.
- Lectura de notificaciones y alertas en frances: un sistema domestico o industrial puede sintetizar mensajes cortos en fr-FR en tiempo real, con latencia baja al ejecutarse en CPU sobre ONNX.
- Accesibilidad para personas con discapacidad visual: conversion de texto de documentos o interfaces a voz en frances, ejecutable localmente en equipos modestos.
- Locucion automatizada de contenido breve: generacion de avisos, menus telefonicos o mensajes de espera en frances, donde la voz "medium" de Piper ofrece un equilibrio entre calidad y coste computacional.
- Pruebas y prototipado de pipelines TTS: al estar empaquetado para phoonnx y scriptconv, sirve como voz de referencia para validar la cadena texto a fonemas a audio antes de desplegar otras voces de la coleccion VITS.
- Síntesis en el navegador: mediante phoonnx.js, se puede ofrecer lectura en voz alta en frances dentro de una aplicacion web sin backend de inferencia, usando la demo publica como referencia de integracion.
- Generacion de datos de audio para entrenamiento o evaluacion: produccion de muestras de voz en frances de forma reproducible y local para pruebas de sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (aproximadamente 0,1 GB en ONNX), la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime, por lo que no requiere GPU dedicada.
- GPU de consumo: no aplica como requisito; cualquier GPU compatible con ONNX Runtime podria acelerar la inferencia, pero no se documentan modelos concretos.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y phoonnx.js en navegador.
- Dependencias: espeak-ng instalado en el sistema (`apt install espeak-ng`) o, alternativamente, el extra `phoonnx[espeak]` que incluye el port espyak; la model card advierte que algunos fonemas de espyak difieren de espeak-ng y pueden producir pronunciaciones incorrectas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| vits-fr_fr-siwis-medium-espeak (este) | VITS | fr-FR | ONNX | MIT | Reemplazado por v2 |
| Phoonnx/vits-fr_fr-siwis-medium-espeak-v2 | VITS (base Piper 1.5) | fr-FR | ONNX | MIT (upstream) | Version vigente |
| rhasspy/piper-voices fr/fr_FR/siwis/medium | VITS | fr-FR | ONNX (Piper) | MIT | Origen upstream |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la diferencia documentada es que la v2 fue reentrenada sobre los modelos base de Piper 1.5.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica explicitamente que la version v2 lo reemplaza; para nuevos despliegues conviene usar vits-fr_fr-siwis-medium-espeak-v2.
- Dependencia critica de espeak-ng: sin espeak-ng instalado, el uso de espyak puede provocar errores de pronunciacion en algunas palabras.
- Idioma unico: solo frances de Francia; no hay soporte declarado para otras variantes del frances ni otros idiomas.
- Entrada basada en fonemas: el modelo no acepta texto en bruto directamente; requiere la cadena de normalizacion y fonemizacion de scriptconv, lo que anade puntos de fallo en produccion.
- Sin datos de evaluacion: no hay benchmarks publicados de naturalidad (MOS), inteligibilidad ni latencia, por lo que la calidad debe validarse empiricamente en el caso de uso concreto.
- Sesgos: no se documentan sesgos conocidos, pero al ser una voz entrenada sobre un corpus concreto (siwis), su prosodia y timbre estan limitados a ese dominio.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es una pronunciacion incorrecta o una prosodia inadecuada en frases fuera del dominio de entrenamiento.
- Licencia MIT: permite uso comercial, pero debe conservarse la atribucion correspondiente y verificarse la licencia del upstream en rhasspy/piper-voices.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fr_fr-siwis-medium-espeak
- Version reentrenada (v2): https://huggingface.co/Phoonnx/vits-fr_fr-siwis-medium-espeak-v2
- Upstream Piper voices: https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/siwis/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
