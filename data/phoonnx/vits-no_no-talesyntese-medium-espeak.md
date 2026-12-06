# Phoonnx/vits-no_no-talesyntese-medium-espeak

## Resumen

vits-no_no-talesyntese-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en noruego (no-NO) a audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Se distribuye como un artefacto ONNX de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues ligeros en CPU o entornos embebidos.

El modelo procede de la voz talesyntese en su variante medium del repositorio rhasspy/piper-voices, y su relevancia practica es limitada: el propio autor indica que esta version ha sido reemplazada por vits-no_no-talesyntese-medium-espeak-v2, un reentrenamiento sobre los modelos base de Piper 1.5. Por tanto, esta ficha describe un modelo historico o de referencia, no la version recomendada para nuevos desarrollos.

No se trata de un modelo de lenguaje ni de un transformer generativo de texto: es un sistema TTS condicionado por fonemas, sin capacidades de razonamiento, codigo ni tool calling. Su interes reside en la integracion con el ecosistema phoonnx/OVOS y en su licencia MIT, que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada en fonemas IPA, no en tokens de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye en formato ONNX) |
| Idiomas soportados | noruego (no-NO) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de ejecucion | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta, con alineamiento monotono aprendido. El resultado es un modelo que genera formas de onda directamente a partir de fonemas sin necesidad de vocoder externo. En este caso concreto, la entrada no es texto crudo sino fonemas IPA producidos por espeak-ng, lo que traslada la normalizacion linguistica al front-end (scriptconv).

El modelo original fue entrenado por Rhasspy como parte de las voces Piper para noruego, en la variante medium de la voz talesyntese. No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico, ya que la model card no los detalla. La model card si menciona que el autor upstream reentreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que sustituye a este repositorio.

## Capacidades

- Sintesis de voz a partir de texto en noruego (no-NO), con salida en fichero WAV.
- Conversion texto a fonemas mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Generacion de audio de un solo hablante (voz talesyntese).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio de entrada ni capacidades multimodales.
- Capacidad multilingue limitada exclusivamente al noruego.

## Casos de uso

- Asistentes de voz en noruego sobre OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` con la voz `piper/no_NO-talesyntese-medium`, permitiendo respuestas habladas en un asistente domestico sin depender de servicios en la nube.
- Lectura de notificaciones y avisos en aplicaciones de escritorio o moviles: al ocupar 0,1 GB en ONNX, puede empaquetarse dentro de la propia aplicacion y sintetizar mensajes cortos en local.
- Accesibilidad para personas con discapacidad visual: conversion de texto de interfaz o documentos a voz noruega en tiempo real en equipos de bajos recursos.
- Sistemas de megafonia o anuncios automatizados en entornos cerrados (transporte, comercio) donde se requiera una voz noruega consistente y sin conexion.
- Pruebas de integracion y desarrollo de pipelines TTS: sirve como voz de referencia para validar el front-end de scriptconv y el flujo de fonemizacion con espeak-ng antes de migrar a la version v2.
- Generacion de audiolibros o contenido educativo en noruego por lotes: la sintesis por frases con salida WAV permite procesar textos largos de forma secuencial sin GPU.
- Demos web de TTS en navegador: mediante phoonnx.js se puede ofrecer sintesis noruega en el cliente sin backend, usando la demo publica de TigreGotico como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo ONNX de 0,1 GB puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; al ser un modelo VITS medium, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es mas que suficiente si se desea aceleracion.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con soporte ONNX Runtime, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-no_no-talesyntese-medium-espeak (este) | VITS | no-NO | fonemas IPA | MIT | Hugging Face (Phoonnx) |
| vits-no_no-talesyntese-medium-espeak-v2 | VITS | no-NO | fonemas IPA | MIT (upstream) | Hugging Face (Phoonnx), reemplaza a este |
| Voces Piper originales (rhasspy/piper-voices) | VITS | multiples | fonemas | MIT (upstream) | Hugging Face (rhasspy) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo reemplazado: el autor indica explicitamente que la version v2 sustituye a este repositorio; no se recomienda para nuevos proyectos.
- Dependencia de espeak-ng: sin el binario instalado, la fonemizacion puede fallar; el port espyak incluido puede pronunciar mal algunas palabras por diferencias en los fonemas.
- Cobertura linguistica unica: solo noruego (no-NO); no admite otros idiomas ni cambio de hablante.
- Sin datos de sesgo: la model card no documenta sesgos de genero, dialecto ni prosodia; la calidad puede variar segun el texto.
- Riesgo de pronunciacion incorrecta en palabras extranjeras, siglas o numeros mal normalizados por el front-end.
- No apto para tareas de razonamiento, codigo o agentes; es exclusivamente un sintetizador de voz.
- Licencia MIT declarada por el upstream, lo que permite uso comercial, pero conviene verificar la cadena de licencias de las voces Piper originales en despliegues productivos.
- Sin garantias de latencia ni throughput publicadas; requiere validacion propia antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-no_no-talesyntese-medium-espeak
- Version que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-no_no-talesyntese-medium-espeak-v2
- Upstream Piper voices (no_NO/talesyntese/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/no/no_NO/talesyntese/medium
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
