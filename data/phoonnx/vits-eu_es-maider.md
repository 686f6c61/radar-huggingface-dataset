# Phoonnx/vits-eu_es-maider

## Resumen

vits-eu_es-maider es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del Pais Vasco/EHU) y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo esta especializado en euskera (eu-ES) y convierte texto en audio mediante un front-end fonemizador basado en AhoTTS y el alfabeto IPA. Su relevancia radica en que cubre una lengua de bajos recursos como el euskera dentro de un ecosistema de TTS ligero y desplegable en local.

El paquete tiene un tamano de repositorio de aproximadamente 0,1 GB y se distribuye en formato ONNX, lo que facilita la inferencia en CPU y en entornos con recursos limitados. Forma parte de la coleccion de modelos VITS empaquetados por Phoonnx, que busca estandarizar la ejecucion de TTS en Python y en el asistente de voz OVOS.

No es un modelo de lenguaje generativo ni un LLM: es un sistema neuronal de sintesis de voz de un solo hablante (voz "maider"), por lo que sus capacidades se limitan a la conversion texto-a-habla en euskera. La licencia declarada es Apache 2.0, lo que permite uso comercial con las condiciones habituales de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no gestiona contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; cuantizacion no documentada) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multi-periodo, entrenado con perdidas de reconstruccion, KL y adversariales. El modelo genera directamente la forma de onda o un espectrograma mediante decodificacion neuronal, sin necesidad de vocoder externo separado.

El modelo deriva de HiTZ/TTS-eu_maider, un sistema TTS del HiTZ Center para euskera. No se dispone en la informacion proporcionada de detalles sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El front-end de texto utiliza el fonemizador AhoTTS (AhoTTSPhonemizer de scriptconv) que convierte el texto en euskera a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en euskera (eu-ES).
- Conversion de texto a fonemas IPA mediante el fonemizador AhoTTS integrado en scriptconv.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el asistente de voz OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Voz unica de un solo hablante (identificada como "maider").
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en euskera: conversion de articulos, noticias o documentacion a audio para accesibilidad o consumo pasivo, aprovechando el soporte nativo de la lengua y su front-end fonemizador especifico.
- Asistentes de voz locales en OVOS: integracion como modulo TTS en mycroft.conf para dotar de voz en euskera a asistentes domesticos que funcionan en local sin dependencia de la nube.
- Sistemas de navegacion o avisos por voz: generacion de mensajes cortos y dinamicos en euskera para aplicaciones de transporte, industria o domotica donde se requiere sintesis rapida en CPU.
- Audiolibros y podcast automatizados: sintesis por lotes de textos largos en euskera, dado el reducido tamano del modelo (0,1 GB) que permite procesar grandes volumenes con recursos modestos.
- Educacion y aprendizaje de euskera: generacion de pronunciaciones de referencia a partir de texto, usando la salida fonetica IPA y el audio sintetizado como apoyo didactico.
- Prototipado de interfaces conversacionales: despliegue rapido en entornos de desarrollo con phoonnx en Python para validar flujos de voz antes de invertir en soluciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero puede ejecutarse en CPU y en GPU consumer de gama baja sin problemas.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos cientos de MB de memoria libre, aunque no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y ejecucion ONNX Runtime subyacente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-eu_es-maider (este modelo) | VITS | eu-ES | no aplica | Apache 2.0 | Hugging Face (Phoonnx) |
| HiTZ/TTS-eu_maider | VITS | eu-ES | no aplica | Apache 2.0 (segun upstream) | Hugging Face (HiTZ) |
| Otros VITS de la coleccion Phoonnx | VITS | varias lenguas | no aplica | variable | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de un solo hablante: no permite cambiar de voz ni clonar voces.
- Limitado exclusivamente al euskera (eu-ES); no soporta otros idiomas ni code-switching.
- Al ser un modelo TTS, puede presentar errores de pronunciacion en palabras extranas, siglas, numeros o nombres propios no cubiertos por el fonemizador AhoTTS.
- No se dispone de informacion sobre sesgos acusticos, calidad subjetiva (MOS) ni robustez ante textos ruidosos.
- Riesgo de artefactos o prosodia poco natural en frases muy largas o con puntuacion atipica, comun en arquitecturas VITS.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-eu_maider y de las dependencias (scriptconv, AhoTTS) antes de produccion.
- El modelo depende de la libreria phoonnx y del extra scriptconv[eu]; cambios en estas dependencias pueden afectar a la reproducibilidad.
- No apto para tareas de comprension, razonamiento o generacion de texto: es unicamente un sintetizador de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-eu_es-maider
- Modelo upstream: https://huggingface.co/HiTZ/TTS-eu_maider
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
