# Phoonnx/vits-piper_de_DE-thorsten_emotional-medium

## Resumen

Phoonnx/vits-piper_de_DE-thorsten_emotional-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx a partir de la voz original `de_DE/thorsten_emotional/medium` del proyecto Rhasspy Piper. El modelo convierte texto en aleman (variante de Alemania, `de-DE`) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. No se trata de un modelo de lenguaje generativo, sino de un sistema TTS neuronal de proposito especifico, distribuido en formato ONNX para su ejecucion en Python, en el asistente OVOS y en el navegador mediante phoonnx.js.

El modelo procede del ecosistema Piper, una familia de voces VITS ligeras pensadas para sintesis local de baja latencia. La variante "emotional" del locutor Thorsten anade expresividad prosodica respecto a las voces neutras del mismo catalogo. Su tamano de repositorio (0,1 GB) lo situa en la categoria de modelos TTS compactos, aptos para ejecucion en CPU y en dispositivos de recursos limitados.

Es relevante ahora porque ofrece una voz alemana expresiva, con licencia MIT, empaquetada con una libreria moderna (phoonnx) que unifica la carga, la gestion de voces y la fonemizacion, y que ademas permite su uso en navegador y en asistentes de voz open source. La informacion publica disponible es escasa: no se detallan parametros, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech neuronal end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | aleman (`de-DE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Repositorio | 0,1 GB |
| Autor upstream | Rhasspy (Piper) |
| Empaquetado por | Phoonnx |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz neuronal end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en entrenamiento. VITS produce audio de forma directa a partir de la secuencia de fonemas, sin etapas separadas de alineamiento o vocoder externo, lo que se traduce en inferencia rapida y modelos compactos.

La entrada no es texto crudo, sino fonemas en alfabeto IPA generados por espeak-ng. El pipeline de phoonnx delega la normalizacion y conversion del texto en la libreria scriptconv, que aplica el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`. La voz original proviene de `rhasspy/piper-voices/de/de_DE/thorsten_emotional/medium`, dentro de la coleccion Piper. No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional en la informacion proporcionada.

## Capacidades

- Sintesis de voz en aleman (`de-DE`) a partir de texto.
- Estilo expresivo ("emotional") del locutor Thorsten, con prosodia mas variada que las voces neutras.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fino de la pronunciacion.
- Ejecucion local mediante ONNX, sin dependencia de servicios en la nube.
- Integracion con el asistente de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- No soporta vision, audio de entrada, tool calling ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, el modelo permite dotar de voz alemana a un asistente domestico que funcione sin conexion, aprovechando su tamano reducido y su inferencia en CPU.
- Lectura de textos y articulos: la API `synthesize_wav` convierte parrafos en aleman en audio WAV, adecuada para generar audiolibros o versiones habladas de documentacion tecnica.
- Accesibilidad: sintesis de voz para personas con discapacidad visual o dificultades de lectura, ejecutable localmente en equipos modestos gracias al formato ONNX.
- Sistemas de anuncios y notificaciones: generacion de mensajes hablados dinamicos en aplicaciones de transporte, domotica o industria, donde la latencia baja y la ejecucion offline son requisitos.
- Prototipado de interfaces conversacionales: la voz expresiva permite evaluar la naturalidad de un producto de voz en aleman antes de invertir en soluciones comerciales, con licencia MIT sin coste.
- Demos web interactivas: mediante phoonnx.js se puede ofrecer una demostracion de TTS aleman directamente en el navegador, sin backend, usando la demo publica de TigreGotico como referencia.
- Generacion de contenido multimedia: doblaje o locucion automatizada de videos y podcasts en aleman con un estilo mas expresivo que las voces neutras del catalogo Piper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) se trata de un modelo muy ligero que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no es necesario GPU; cualquier GPU moderna (por ejemplo, RTX 3060 o superior) aceleraria la inferencia, pero el modelo esta pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; tambien funciona en navegador mediante phoonnx.js.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador, y ejecucion directa de ONNX con ONNX Runtime.
- Dependencias: es necesario instalar espeak-ng (por ejemplo, `apt install espeak-ng`) o el extra `phoonnx[espeak]` que incluye el port espyak; este ultimo puede pronunciar mal algunas palabras por diferencias de fonemas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-piper_de_DE-thorsten_emotional-medium | VITS | de-DE | MIT | ONNX | Hugging Face, via phoonnx |
| rhasspy/piper-voices (de_DE/thorsten_emotional/medium) | VITS | de-DE | MIT | ONNX (original) | Hugging Face |
| Otras voces Piper de_DE (neutras, p. ej. thorsten medium) | VITS | de-DE | MIT | ONNX | Hugging Face |
| Modelos TTS comerciales en aleman (p. ej. servicios en la nube) | variable | de-DE | propietaria | API | servicios gestionados |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta aleman (`de-DE`); no es multilingue.
- Requiere espeak-ng o el port espyak; con espyak algunas palabras pueden pronunciarse incorrectamente por diferencias en los fonemas.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la diversidad de locutores (parece una voz unica, Thorsten).
- Riesgo de prosodia incorrecta en textos con abreviaturas, numeros o terminos extranjeros, ya que la normalizacion depende de scriptconv y espeak-ng.
- La licencia MIT se hereda del modelo upstream segun la model card; conviene verificar los terminos del proyecto Piper y de las voces originales antes de un uso comercial a gran escala.
- No hay benchmarks publicados ni datos de calidad (MOS) en la informacion disponible, por lo que la evaluacion subjetiva queda a cargo del integrador.
- El modelo esta empaquetado por un tercero (Phoonnx); la trazabilidad de cambios respecto al original de Rhasspy debe comprobarse en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-piper_de_DE-thorsten_emotional-medium
- Voz upstream (Rhasspy Piper): https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten_emotional/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
