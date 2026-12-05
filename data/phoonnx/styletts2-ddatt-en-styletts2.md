# Phoonnx/styletts2-ddatt-en-styletts2

## Resumen

StyleTTS2-ddatt-en-styletts2 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por el autor ddatt en el repositorio DDATT/StyleTTS2-ONNX-Cpp y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo convierte texto en ingles estadounidense en audio, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng. Su formato ONNX permite inferencia portable sin depender de frameworks de deep learning completos.

El modelo resuelve el problema de disponer de una voz TTS ligera y ejecutable en entornos con recursos limitados, integrable tanto en Python como en el ecosistema OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx. Con un tamano de repositorio de 0,3 GB, esta pensado para despliegues locales y embebidos mas que para servicios de sintesis de alta fidelidad.

La relevancia actual radica en su empaquetado estandarizado dentro de la coleccion StyleTTS2 de Phoonnx, que facilita el cambio entre voces y la integracion en asistentes de voz open source. No obstante, la ausencia de una licencia registrada y de datos de rendimiento publicados limita su adopcion en produccion sin una evaluacion previa del release upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz neuronal, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,3 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, un sistema de sintesis de voz neuronal que combina un generador acustico con un decodificador y un vocoder integrados, y que se caracteriza por su capacidad de generar habla con estilo expresivo y prosodia natural. En este caso, el modelo ha sido exportado a formato ONNX para su ejecucion mediante la libreria phoonnx, lo que elimina la dependencia de PyTorch en tiempo de inferencia y facilita el despliegue en entornos heterogeneos.

El front-end de texto no forma parte del modelo: phoonnx delega la normalizacion y la conversion a fonemas en la libreria scriptconv, concretamente en el componente EspeakPhonemizer, que requiere espeak-ng instalado en el sistema (o el puerto espyak como alternativa, con posibles discrepancias foneticas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning estilistico en esta variante concreta.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Generacion de audio con estilo expresivo y prosodia natural, propia de la arquitectura StyleTTS2.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite un control preciso de la pronunciacion.
- Integracion en Python mediante phoonnx (TTSModelManager y synthesize_wav).
- Integracion en asistentes de voz OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Ejecucion mediante runtime ONNX, sin necesidad de PyTorch.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx y permite dotar de voz a un asistente domestico sin conexion a servicios en la nube, gracias a su formato ONNX ligero.
- Lectura de notificaciones y alertas: en sistemas embebidos o de escritorio, el modelo puede sintetizar mensajes cortos en ingles con baja latencia y sin dependencias pesadas.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual, ejecutandose localmente y preservando la privacidad del contenido leido.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz de referencia rapida en ingles pueden cargar el modelo con phoonnx en pocas lineas y sustituirlo despues por una voz de mayor calidad.
- Generacion de audiolibros o contenido narrado de dominio publico: el modelo permite sintetizar parrafos largos en ingles, aunque sin datos publicados de estabilidad en textos extensos.
- Pruebas de pipelines TTS en CI: al ser ONNX y de 0,3 GB, puede incluirse en entornos de integracion continua para validar la cadena texto-fonema-audio sin GPU dedicada.
- Investigacion en sintesis de voz: util como linea base StyleTTS2 empaquetada y reproducible para comparar variantes de voces dentro de la coleccion Phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,3 GB) se estima un consumo de memoria moderado, apto para CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno, puede ejecutarse en CPU y en GPUs consumer de gama baja.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no hay datos oficiales de consumo de VRAM.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.
- Requisito adicional: espeak-ng instalado en el sistema (o el puerto espyak mediante el extra phoonnx[espeak]).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/styletts2-ddatt-en-styletts2 | no disponible | no aplica (TTS) | sin benchmarks publicados | other (sin registrar) | Hugging Face, ONNX |
| Otras voces de la coleccion StyleTTS2 de Phoonnx | no disponible | no aplica (TTS) | sin benchmarks publicados | variable segun voz | Hugging Face, ONNX |
| DDATT/StyleTTS2-ONNX-Cpp (upstream) | no disponible | no aplica (TTS) | sin benchmarks publicados | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas fuera de la coleccion Phoonnx.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" sin licencia registrada; es imprescindible revisar el release upstream (DDATT/StyleTTS2-ONNX-Cpp) antes de cualquier uso comercial.
- La pronunciacion depende de espeak-ng; con el puerto espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No hay benchmarks publicados que permitan evaluar la calidad subjetiva (MOS) ni la robustez frente a textos complejos.
- Riesgo de errores en la normalizacion de texto para numeros, siglas o abreviaturas, ya que depende de scriptconv y no del propio modelo.
- Alucinacion en el sentido de texto generado no aplica, pero si existe riesgo de prosodia incorrecta o artefactos acusticos en frases largas o anomalas.
- No se dispone de informacion sobre sesgos de voz (genero, acento, edad) ni sobre la diversidad del dataset de entrenamiento.
- El numero de descargas (138) y de likes (0) sugiere una adopcion muy limitada; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-ddatt-en-styletts2
- Upstream (DDATT/StyleTTS2-ONNX-Cpp): https://huggingface.co/DDATT/StyleTTS2-ONNX-Cpp
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
