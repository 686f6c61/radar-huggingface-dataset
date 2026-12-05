# Phoonnx/vits-fa_ir-amir

## Resumen

vits-fa_ir-amir es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo original fue desarrollado por SadeghK como parte de su proyecto persian-text-to-speech, concretamente la voz "amir" para farsi (fa-IR). Phoonnx se limita a reempaquetar los pesos para que funcionen con su runtime ONNX y su pipeline de fonemizacion basado en espeak-ng.

El modelo resuelve el problema de la sintesis de voz en persa con una huella de almacenamiento muy reducida (0,1 GB en el repositorio) y una licencia permisiva Apache 2.0. Es relevante para aplicaciones de asistencia por voz en persa que necesiten un TTS ligero, desplegable en CPU o GPU modesta, e integrable en el ecosistema OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx.

La informacion disponible sobre el modelo es limitada: no se publican detalles sobre el numero de parametros, la composicion del dataset de entrenamiento ni resultados de benchmarks. Ademas, el propio autor indica que este repositorio ha sido reemplazado por una version retreinada sobre los modelos base de Piper 1.5 (Phoonnx/vits-fa_ir-amir-espeak-v2), por lo que esta ficha debe considerarse como referencia de un modelo obsoleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | farsi (fa-IR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Upstream | SadeghK/persian-text-to-speech/farsi/amir |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un normalizing flow condicional, un decoder generativo basado en HiFi-GAN y un discriminador adversarial entrenado con perdidas de reconstruccion y de matching temporal. El modelo genera audio directamente a partir de fonemas sin necesidad de un vocoder separado, lo que simplifica el despliegue.

Segun la model card, el autor original (SadeghK) entreno esta voz para farsi y posteriormente la retreino sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. No se especifica el numero de tokens, horas de audio, composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning preferencial. La innovacion practica de este empaquetado es la conversion a ONNX y la integracion con el fonemizador espeak-ng a traves de scriptconv.

## Capacidades

- Sintesis de voz en farsi (fa-IR) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (demo en tigregotico.pt/demo).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en persa para OVOS/Mycroft: el modelo se selecciona en `mycroft.conf` mediante el plugin ovos-tts-plugin-phoonnx y permite respuestas habladas en farsi en asistentes domoticos o de escritorio.
- Lectura de articulos y noticias en farsi: dado su tamano reducido (0,1 GB) y ejecucion ONNX, puede desplegarse en servidores modestos para convertir texto web en audio bajo demanda.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual en persa en lectores de pantalla o aplicaciones de asistencia.
- Sistemas de navegacion por voz en farsi: generacion de indicaciones habladas en tiempo real, aprovechando la baja latencia esperada de un modelo VITS pequeno en ONNX.
- Audiolibros y contenido educativo en persa: sintesis por lotes de textos largos, troceando el texto en frases y concatenando los WAV resultantes.
- Prototipado de interfaces conversacionales en farsi: al ser Apache 2.0 y ejecutable en CPU, es adecuado para pruebas de concepto y demos sin infraestructura GPU.
- Integracion en aplicaciones web: mediante phoonnx.js se puede ejecutar la sintesis en el navegador, evitando enviar texto a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) es plausible su ejecucion en CPU, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles. Un modelo VITS de este tamano suele caber en GPUs consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano reducido, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS/Mycroft), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-fa_ir-amir (este) | VITS | fa-IR | Apache 2.0 | ONNX | Obsoleto, reemplazado por v2 |
| Phoonnx/vits-fa_ir-amir-espeak-v2 | VITS (Piper 1.5) | fa-IR | no disponible | ONNX | Version retrenada que sustituye a este modelo |
| SadeghK/persian-text-to-speech (amir) | VITS | fa-IR | Apache 2.0 | no disponible | Modelo upstream original |
| Otros TTS persas (p. ej. Piper fa_IR) | VITS | fa-IR | variable | ONNX | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica explicitamente que este repositorio ha sido reemplazado por Phoonnx/vits-fa_ir-amir-espeak-v2; se recomienda migrar a la version v2.
- Solo soporta farsi (fa-IR); no es multilingue.
- Requiere espeak-ng instalado en el sistema; con el port espyak algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- No se publican datos sobre sesgos, calidad de sintesis ni robustez ante texto ruidoso o dominios especializados.
- Riesgo de alucinacion acustica: como todo TTS generativo, puede producir artefactos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- No hay informacion sobre el dataset de entrenamiento, por lo que se desconoce la cobertura de acentos, generos y edades.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo upstream tiene restricciones adicionales no reflejadas en la model card.
- No apto para clonacion de voz ni control de estilo: la model card no menciona capacidades de voice cloning ni de prosodia controlable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fa_ir-amir
- Version v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-fa_ir-amir-espeak-v2
- Upstream original: https://huggingface.co/SadeghK/persian-text-to-speech/tree/main/farsi/amir
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
