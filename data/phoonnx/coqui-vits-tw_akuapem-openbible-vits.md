# Phoonnx/coqui-vits-tw_akuapem-openbible-vits

## Resumen

El modelo `coqui-vits-tw_akuapem-openbible-vits`, publicado por el usuario Phoonnx en Hugging Face, es un sistema de sintesis de voz (text-to-speech) basado en la arquitectura VITS y entrenado originalmente por Coqui para la variante akuapem del idioma twi (`tw-GH`), hablado en Ghana. Phoonnx se limita a empaquetar los pesos originales de Coqui en formato ONNX para que puedan ejecutarse con su libreria de inferencia `phoonnx`, sin reentrenar ni modificar el modelo subyacente.

El modelo procede del corpus OpenBible, un conjunto de grabaciones de audio alineadas con texto biblico, lo que condiciona tanto el dominio como el estilo de la voz. La entrada de texto se procesa mediante un fonemizador basado en grafemas (`GraphemePhonemizer` de la libreria `scriptconv`), es decir, sin conversion fonetica explicita: el modelo consume directamente caracteres del texto.

Es relevante para proyectos de sintesis de voz en lenguas de bajos recursos, especialmente en el ecosistema OVOS (Open Voice OS), donde se integra como plugin `ovos-tts-plugin-phoonnx`. El repositorio ocupa aproximadamente 0,1 GB y acumula 79 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | twi, variante akuapem (`tw-GH`, Ghana) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para la libreria `phoonnx`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador generativo basado en flujos normales y un discriminador adversarial multiperiodo entrenado con perdidas GAN. El objetivo es generar formas de onda directamente a partir de texto sin vocoder externo, lo que simplifica el despliegue.

El modelo fue entrenado por Coqui (version 0.6.2 de su suite TTS) sobre el corpus OpenBible en twi akuapem. No se dispone de informacion sobre el numero de horas de audio, el numero de pasos de entrenamiento ni la composicion exacta del dataset, mas alla del origen biblico. Tampoco consta que se haya aplicado RLHF ni DPO, algo esperable en un modelo TTS de esta generacion. La innovacion practica aportada por Phoonnx no esta en el entrenamiento sino en el empaquetado: conversion a ONNX y adaptacion del front-end de texto mediante `scriptconv`, con un fonemizador de grafemas que evita dependencias de diccionarios foneticos para una lengua de bajos recursos.

## Capacidades

- Sintesis de voz a partir de texto en twi akuapem (`tw-GH`), con salida en formato WAV.
- Procesamiento de entrada por grafemas: no requiere transcripcion fonetica manual.
- Integracion con la libreria `phoonnx` en Python mediante `TTSModelManager`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion sobre runtime ONNX, lo que permite despliegue sin depender del framework original de Coqui.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada a un unico idioma y variante dialectal.

## Casos de uso

- Lectura de contenido biblico y textos religiosos en twi akuapem: el modelo se entreno sobre OpenBible, por lo que su dominio natural es este tipo de texto y su prosodia resulta mas fiable en ese registro.
- Accesibilidad para hablantes de twi con discapacidad visual: permite convertir articulos o documentos en audio mediante una llamada a `voice.synthesize_wav` dentro de una aplicacion de lectura.
- Asistentes de voz locales en OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar esta voz en `mycroft.conf` para dar respuestas habladas en twi en dispositivos de voz autoalojados.
- Preservacion linguistica y digitalizacion: generacion de audiolibros o materiales educativos en una lengua de bajos recursos donde los sistemas TTS comerciales no suelen ofrecer cobertura.
- Prototipado de interfaces de voz para hablantes de twi: el formato ONNX y el reducido tamano del repositorio (0,1 GB) facilitan pruebas rapidas en entornos de desarrollo sin GPU dedicada.
- Investigacion en TTS multilingue de bajos recursos: sirve como linea base VITS para comparar con modelos entrenados sobre otros corpus o con enfoques de adaptacion a partir de modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza de VITS, la inferencia cabe holgadamente en GPUs de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna con soporte ONNX Runtime; no se requiere A100 ni H100 para este modelo.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 2060, RTX 3060 y superiores; tambien es viable en CPU para sintesis por frases.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y ONNX Runtime como backend. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coqui-vits-tw_akuapem-openbible-vits | VITS (ONNX) | twi akuapem | no aplica | CC-BY-SA 4.0 | Hugging Face, via phoonnx |
| Coqui TTS vits-tw_akuapem-openbible (original) | VITS (PyTorch) | twi akuapem | no aplica | CC-BY-SA 4.0 | GitHub releases de Coqui |
| Otros modelos VITS empaquetados por Phoonnx | VITS (ONNX) | varios idiomas de bajos recursos | no aplica | variable por modelo | Coleccion VITS de Phoonnx en Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre OpenBible, por lo que la prosodia y pronunciacion pueden degradarse fuera de textos religiosos o formales.
- Cobertura de un unico idioma y variante dialectal (twi akuapem); no es adecuado para otras variantes del twi ni para otras lenguas.
- Entrada por grafemas sin fonemizacion: la calidad depende de que el texto use la ortografia esperada; abreviaturas, numeros o caracteres especiales pueden requerir normalizacion previa por `scriptconv`.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos, ruidos o pronunciaciones incorrectas en entradas atipicas.
- Sesgos: el corpus biblico puede introducir un sesgo de estilo y registro; no se documentan evaluaciones de sesgo.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- No se documentan parametros, datos de entrenamiento ni metricas de calidad, lo que dificulta evaluar su idoneidad en produccion sin pruebas propias.
- Modelo empaquetado por un tercero (Phoonnx) a partir de pesos de Coqui; la responsabilidad sobre la calidad del checkpoint original recae en Coqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-tw_akuapem-openbible-vits
- Pesos originales de Coqui (v0.6.2): https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--tw_akuapem--openbible--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
