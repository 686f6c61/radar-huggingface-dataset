# Phoonnx/vits-en_us-cmu_arctic-low-gruut

## Resumen

vits-en_us-cmu_arctic-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente desarrollado por Mycroft AI para su motor Mimic 3 y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo produce voz en ingles estadounidense (en-US) y se distribuye como un artefacto ligero de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en entornos con recursos limitados.

El modelo no es un modelo de lenguaje: es un sistema TTS condicionado por fonemas. La entrada de texto se procesa mediante la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA usando el fonemizador Gruut, antes de alimentar la red neuronal VITS. Esta cadena de procesamiento (scriptconv + phoonnx) es lo que permite pasar de texto plano a audio WAV de forma directa.

Su relevancia actual radica en su integracion con el ecosistema OVOS (Open Voice OS), heredero de Mycroft, donde se instala como plugin (`ovos-tts-plugin-phoonnx`). Es una opcion practica para asistentes de voz autoalojados, sistemas de lectura por voz y aplicaciones de domotica que necesitan sintesis local sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotono, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado. En este caso concreto, la variante "low" indica una configuracion de menor capacidad orientada a inferencia rapida en CPU.

El modelo fue entrenado originalmente por Mycroft AI sobre el corpus CMU Arctic, un conjunto de datos de voz en ingles disenado para sintesis. No se dispone de informacion detallada sobre el numero de pasos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de refinamiento posteriores. La innovacion principal del empaquetado de Phoonnx es la conversion a ONNX y la integracion con el fonemizador Gruut, que sustituye al front-end original de Mimic 3 y permite un pipeline de texto a fonemas reproducible y ligero.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador Gruut integrado en scriptconv.
- Ejecucion local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con el ecosistema OVOS como plugin TTS (`ovos-tts-plugin-phoonnx`).
- Carga y gestion de voces mediante `TTSModelManager` de la libreria phoonnx.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistentes de voz autoalojados: el modelo se integra en OVOS como plugin TTS, permitiendo que un asistente domestico genere respuestas habladas de forma local sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas: en sistemas de domotica, el modelo puede sintetizar mensajes cortos (avisos de sensores, recordatorios) con baja latencia gracias a su tamano reducido y ejecucion en CPU.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de escritorio, convierte texto seleccionado en audio en tiempo real.
- Generacion de audio para pruebas automatizadas: en pipelines de CI/CD de aplicaciones de voz, el modelo puede producir locuciones de referencia para validar reconocedores de voz o sistemas de dialogos.
- Prototipado de interfaces conversacionales: desarrolladores que construyen skills para OVOS pueden usar esta voz para probar flujos de dialogo sin depender de APIs comerciales de TTS.
- Sistemas embebidos y dispositivos de bajo consumo: al ejecutarse en ONNX Runtime sobre CPU y ocupar ~0,1 GB, es viable en Raspberry Pi y hardware similar para aplicaciones de anuncios hablados.
- Educacion y aprendizaje de idiomas: puede generar pronunciaciones de referencia en ingles estadounidense a partir de texto, util para herramientas de practica de pronunciacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime, aunque no se documenta aceleracion por GPU.
- Cabe en GPU de consumo: si, aunque su uso previsto es CPU; el repositorio ocupa aproximadamente 0,1 GB.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la variante "low" sugiere un compromiso orientado a velocidad en detrimento de calidad.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vits-en_us-cmu_arctic-low-gruut | VITS | en-US | ONNX | CC-BY-SA-4.0 | Voz "low" de Mimic 3, empaquetada para phoonnx |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | ONNX | segun modelo | Misma libreria, distintas voces e idiomas |
| Piper (rhasspy) | VITS | varios | ONNX | MIT (mayoria) | Alternativa popular para TTS local en CPU |
| Coqui TTS | VITS / otros | varios | PyTorch | MPL-2.0 / otras | Framework mas pesado, no solo ONNX |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es multilingue.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, razona ni responde preguntas.
- La variante "low" prioriza velocidad y tamano sobre calidad de voz; la naturalidad puede ser inferior a variantes "high" o a modelos mas grandes.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o nombres propios, ya que depende del fonemizador Gruut.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir obras derivadas bajo la misma licencia; conviene revisar implicaciones para productos propietarios.
- No se documentan sesgos especificos, pero al entrenarse sobre CMU Arctic (voz unica de un hablante) la diversidad de voces es nula.
- Dependencia de la libreria phoonnx y scriptconv, que estan en fase "pre" (`pip install --pre`), lo que implica posible inestabilidad de API.
- No hay informacion sobre tasas de error o calidad subjetiva (MOS) publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-cmu_arctic-low-gruut
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/cmu-arctic_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
