# Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.1

## Resumen

Yogesh · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de texto a voz (text-to-speech) publicado por Suarify, distribuido en formato ONNX y disenado para sintetizar habla a 24 kHz mono con un peso de red de apenas 987.449 bytes (0,94 MiB). Forma parte de la familia Kuih TTS y deriva de la version compacta Suarify/kuih-tts-yogesh-rojak-1mb-v0.1, de la que conserva los pesos del hablante mientras sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador.

El modelo cubre Singlish, Manglish, malayo, mandarin y texto mezclado, lo que lo hace relevante para aplicaciones de voz en el sudeste asiatico donde conviven varias lenguas en una misma frase. Su interes principal es el tamano: al mantener un grafo ONNX por debajo de 1 MB, puede integrarse en entornos con restricciones fuertes de almacenamiento o memoria, aunque el runtime y los recursos de pronunciacion requieren almacenamiento adicional.

La version "Fast" se numera de forma independiente a la version de entrenamiento y tiene como objetivo reducir el coste computacional del grafo sin alterar los pesos del hablante. La validacion publicada se limita a comprobaciones de sintesis, no a evaluaciones perceptuales ni de precision de pronunciacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de sintesis de voz derivado de kuih-tts-yogesh-rojak-1mb-v0.1) |
| Parametros totales | no disponible (peso ONNX de 987.449 bytes; numero de parametros no declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo TTS) |
| Tipos de cuantizacion | no disponible (se distribuye un unico grafo ONNX sin variantes cuantizadas declaradas) |
| Idiomas soportados | en, ms, zh (Singlish, Manglish, malayo, mandarin y texto mezclado) |
| Licencia | Apache-2.0 (con excepciones por licencias upstream: CC BY-SA 4.0 para Wiktionary y lexicos Hokkien, CC BY 4.0 para fuentes de cantonés) |
| Formato de pesos | ONNX (kuih-tts-yogesh-rojak-1mb-fast-0.1.onnx) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna mas alla de lo indicado en la model card: el modelo se distribuye como un grafo ONNX derivado de `Suarify/kuih-tts-yogesh-rojak-1mb-v0.1` (revision `a7b4c6c42fbc11d2bbfb6dd9fbc205b64b0115cf`). La optimizacion "Fast 0.1" mantiene los pesos del hablante y aplica tres cambios concretos: reemplazo del banco armonico explicito por una suma en forma cerrada, precalculo de la normalizacion de solapamiento y simplificacion de la interpolacion del limitador. La salida es audio mono a 24 kHz.

Los datos de entrenamiento (numero de tokens o horas de audio, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se documenta el vocabulario fonetico ni el componente de normalizacion de texto; la ejecucion local requiere `spacy` con el modelo `en_core_web_sm`, lo que sugiere que el procesamiento linguistico previo se apoya en spaCy. La validacion publicada comprende 60 comprobaciones de sintesis que produjeron salida finita, no silenciosa y por debajo de full scale, con longitudes de demo coincidentes con la fuente compacta; el autor advierte explicitamente que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad especifica por dispositivo.

## Capacidades

- Sintesis de voz (text-to-speech) a 24 kHz mono en formato ONNX.
- Soporte de Singlish, Manglish, malayo, mandarin y texto mezclado entre estas lenguas.
- Control de prosodia en inferencia: pitch en semitonos, range (escala del movimiento de tono) y speed (acorta la lectura al aumentar).
- Ejecucion local mediante script (`synth.py`) y demo en navegador con gestion de streaming independiente.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara capacidad de vision, audio de entrada ni modo de razonamiento (thinking).

## Casos de uso

- Avisos y anuncios en transporte publico en Singapur o Malasia: el modelo sintetiza mensajes que mezclan ingles, malayo y mandarin en una misma locucion, algo frecuente en estaciones y aeropuertos, con un peso ONNX inferior a 1 MB que cabe en el firmware o la imagen de un panel embebido.
- Asistentes de voz en comercio local: respuestas habladas para clientes que alternan Singlish y Manglish ("Already close meh? Can wait lah."), con control de pitch y speed para ajustar el registro al contexto.
- Sistemas de megafonia en tiendas y food courts: generacion de promociones y turnos de atencion en malayo, mandarin e ingles, desplegable en dispositivos de bajo coste gracias al tamano reducido del grafo.
- Lectura de notificaciones en aplicaciones moviles: sintesis de avisos en el dispositivo sin depender de la nube, util cuando el almacenamiento o el ancho de banda son limitados.
- Prototipado de interfaces conversacionales multilingues: evaluacion rapida de prosodia (pitch, range, speed) en un pipeline local con Python, spaCy y ONNX Runtime antes de escalar a un modelo mayor.
- Accesibilidad en contenidos escritos: conversion a voz de textos en malayo o mandarin para usuarios con discapacidad visual en entornos con recursos de computo restringidos.
- Demos web de streaming: la model card indica que la demo de navegador gestiona el streaming por separado, lo que permite integrar la sintesis en interfaces de voz en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada son 60 comprobaciones de sintesis (salida finita, no silenciosa y por debajo de full scale, con longitudes coincidentes con la fuente compacta), sin metricas de MOS, WER de transcripcion, precision de pronunciacion ni velocidad por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el grafo ONNX pesa 987.449 bytes, por lo que la huella de pesos es inferior a 1 MB, pero el runtime y los recursos de pronunciacion anaden almacenamiento no cuantificado en la model card.
- GPU recomendadas: no disponible. Por el tamano del grafo, la inferencia en CPU es el escenario natural; no se documentan requisitos de GPU.
- Cabe en GPU de consumo: si, por tamano de pesos, aunque no se publican mediciones en RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnx`), script local `python synth.py` con `requirements.txt` y `spacy` (`en_core_web_sm`), y demo de navegador con streaming gestionado aparte. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor indica que las comprobaciones realizadas no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia interna es la version fuente de la que deriva:

| Modelo | Formato | Peso | Frecuencia de muestreo | Idiomas | Licencia |
|---|---|---|---|---|---|
| kuih-tts-yogesh-rojak-1mb-fast-0.1 | ONNX | 987.449 bytes | 24 kHz mono | en, ms, zh (Singlish, Manglish, malayo, mandarin) | Apache-2.0 |
| kuih-tts-yogesh-rojak-1mb-v0.1 (fuente) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible alternativas externas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La validacion publicada (60 comprobaciones de sintesis) no establece precision de pronunciacion ni equivalencia perceptual con la version fuente compacta.
- No se documentan sesgos conocidos, pero el modelo esta orientado a variantes del sudeste asiatico (Singlish, Manglish, malayo, mandarin) y no se declara cobertura de otras variantes del ingles o del chino.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta o prosodia inadecuada: no hay evaluacion perceptual publicada que lo descarte.
- Las comprobaciones de longitud de demo coinciden con la fuente compacta, pero el autor advierte que no se garantiza velocidad por dispositivo.
- Licencia Apache-2.0 para pesos y codigo de runtime, con excepciones por licencias upstream declaradas: CC BY-SA 4.0 (Wiktionary, lexicos Hokkien) y CC BY 4.0 (fuentes de cantonés). El uso comercial exige revisar `LICENSE` y `NOTICE` en el repositorio GitHub `suarify/kuih-tts`.
- El modelo se entrega "AS IS", sin garantia de ningun tipo ni cobertura de responsabilidad por parte de Suarify.
- El runtime y los recursos de pronunciacion requieren almacenamiento adicional mas alla del archivo ONNX de 987.449 bytes.
- La ejecucion local exige descargar el repositorio completo y ejecutar desde su raiz, con `requirements.txt` y `spacy` (`en_core_web_sm`) instalados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.1/tree/a7b4c6c42fbc11d2bbfb6dd9fbc205b64b0115cf
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Peso ONNX: kuih-tts-yogesh-rojak-1mb-fast-0.1.onnx (en el repositorio del modelo)
- Previsualizacion de audio: samples/preview.wav (en el repositorio del modelo)
- Comparativa de cuatro pares: samples/comparison.wav (en el repositorio del modelo)
- Validacion: validation.json (en el repositorio del modelo)
