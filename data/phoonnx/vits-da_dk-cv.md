# Phoonnx/vits-da_dk-cv

## Resumen

`Phoonnx/vits-da_dk-cv` es un modelo de sintesis de voz (text-to-speech) de tipo VITS, originalmente entrenado por Coqui y empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su libreria de inferencia TTS. El modelo convierte texto en danes (`da-DK`) en audio, tomando como entrada caracteres (grafemas) del texto y generando la forma de onda directamente, sin necesidad de un fonemizador externo basado en reglas linguisticas.

El modelo resuelve el problema de la sintesis de voz en danes dentro del ecosistema OVOS/Mycroft, donde Phoonnx actua como motor TTS. Su relevancia actual radica en que es una de las pocas opciones abiertas para TTS en danes con licencia permisiva (BSD-3-Clause) y en formato ONNX, lo que facilita el despliegue en entornos de produccion sin depender del framework original de Coqui. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia en CPU o GPU de gama baja.

Se trata de un modelo de un solo hablante (la model card no menciona multi-hablante), entrenado sobre el corpus Common Voice en danes, y empaquetado para la libreria `phoonnx`, que gestiona la carga del modelo, la normalizacion del texto y la sintesis a WAV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech, Coqui) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | danes (`da-DK`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (grafemas) via `GraphemePhonemizer` de scriptconv |
| Dataset de entrenamiento | Common Voice (danes) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python y plugin OVOS) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech), introducida por Kim et al. y adoptada por Coqui en su toolkit TTS. VITS combina un encoder de texto, un prior normalizing flow, un decoder generativo basado en HiFi-GAN y un discriminador adversarial multi-periodo, lo que permite sintesis end-to-end sin un vocoder separado. La entrada se procesa a nivel de grafema mediante el `GraphemePhonemizer` de la libreria `scriptconv`, que normaliza el texto y lo convierte en la secuencia de caracteres que consume el modelo.

Los datos de entrenamiento provienen del corpus Common Voice en danes, segun se declara en la model card y en la lista de licencias de Coqui TTS. No se especifican en la informacion disponible el numero de horas de audio, el numero de tokens de texto, ni si se aplicaron tecnicas de RLHF o DPO (habitualmente no se usan en TTS). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; el modelo es una implementacion estandar de VITS empaquetada en ONNX.

## Capacidades

- Sintesis de voz en danes (`da-DK`) a partir de texto plano.
- Entrada basada en grafemas: no requiere un lexico fonetico externo ni un G2P especifico del danes.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto y conversion de script delegadas a `scriptconv`.
- Inferencia en ONNX Runtime, lo que permite ejecucion en CPU y GPU sin dependencias de PyTorch en tiempo de ejecucion.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es un modelo puramente TTS).
- No es multilingue: solo danes.

## Casos de uso

- Asistentes de voz en danes para OVOS/Mycroft: el modelo se selecciona como voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en danes sin infraestructura adicional.
- Lectura de articulos o noticias en danes: integrado en un pipeline de extraccion de texto y sintesis frase a frase, aprovechando la entrada por grafemas para manejar vocabulario abierto sin lexico previo.
- Accesibilidad para personas con discapacidad visual en Dinamarca: conversion de contenido web o documentos a audio en danes con un modelo de licencia permisiva que puede desplegarse en local.
- Generacion de audiolibros o podcasts automatizados: sintesis por lotes de guiones en danes, con salida WAV lista para post-procesado.
- Sistemas de navegacion o anuncios por megafonia en entornos daneses: frases cortas y repetitivas donde la latencia de un modelo compacto en ONNX es adecuada.
- Prototipado de interfaces conversacionales en danes: su tamano reducido (~0,1 GB) y su formato ONNX permiten desplegarlo en contenedores ligeros o dispositivos de borde para pruebas de concepto.
- Dooblaje o previsualizacion de contenido en danes: generacion rapida de pistas de voz temporales antes de una locucion profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, MCD) ni comparaciones cuantitativas con otros sistemas TTS en danes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (~0,1 GB) se estima un consumo inferior a 1 GB, apto para CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100, H100); no se requiere una GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-da_dk-cv | VITS (Coqui) | da-DK | BSD-3-Clause | ONNX | Hugging Face |
| Coqui TTS `tts_models--da--cv--vits` | VITS (Coqui) | da-DK | BSD-3-Clause | PyTorch (upstream) | GitHub releases de Coqui |
| Otros VITS empaquetados por Phoonnx | VITS (Coqui) | varios | segun upstream | ONNX | Coleccion VITS de Phoonnx |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La diferencia principal entre el modelo de Phoonnx y el upstream de Coqui es el formato (ONNX frente a PyTorch) y la integracion con la libreria phoonnx/OVOS.

## Limitaciones y advertencias

- Modelo de un solo idioma (danes); no admite otros idiomas ni cambio de voz.
- Al entrenarse sobre Common Voice, puede heredar sesgos de acento, edad y genero presentes en el corpus, y mostrar menor calidad en voces o registros poco representados.
- Riesgo de errores de pronunciacion en nombres propios, siglas y palabras extranjeras, al usar entrada por grafemas sin lexico fonetico.
- Posible inestabilidad en frases muy largas o con puntuacion atipica; se recomienda sintetizar por frases.
- No se documentan datos sobre alucinacion o artefactos acusticos; conviene validar la calidad subjetiva antes de produccion.
- Licencia BSD-3-Clause permisiva para uso comercial, pero se recomienda revisar la licencia del upstream de Coqui y del corpus Common Voice para cumplir con sus condiciones de atribucion.
- No se especifican requisitos de atribucion adicionales en la model card; verificar la nota de licencia de Coqui TTS.
- El modelo esta empaquetado para `phoonnx`; su uso fuera de esa libreria requiere cargar el ONNX manualmente y replicar el preprocesado de grafemas de `scriptconv`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-da_dk-cv
- Upstream (Coqui TTS v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--da--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
