# OpenVoiceOS/precise-hey-mycroft-loom

## Resumen

Precise "hey mycroft" para loom es un modelo de deteccion de palabra de activacion (wake word) derivado del modelo `hey_mycroft` de Mycroft Precise-lite, mantenido por el proyecto OpenVoiceOS. No es un modelo de lenguaje: es un clasificador binario de audio que recibe una ventana de 1,5 segundos de audio en crudo a 16 kHz y devuelve una puntuacion sigmoide que indica la probabilidad de que esa ventana contenga la frase "hey mycroft". El modelo se distribuye como un unico fichero GGUF de 1,15 MB en F32 que empaqueta tanto el frontend MFCC como el clasificador GRU.

La relevancia de esta publicacion es de infraestructura: traslada el clasico modelo Precise-lite de Keras/TensorFlow a un formato GGUF ejecutable con la libreria loom, de modo que el motor de wake word puede correr en el mismo runtime que otros componentes del asistente. El modelo declara 271.778 parametros reales y una paridad numerica muy alta frente a onnxruntime con MFCC de sonopy (diferencia maxima de 1,5e-5 en 71 ventanas de prueba). Esta pensado para entornos de bajos recursos: en una Raspberry Pi Zero W procesa una ventana de 1,5 s en unos 140 ms.

La conversion fue realizada automaticamente por Claude Opus 5.5 mediante Claude Code y, segun la propia model card, no ha sido revisada por humanos, lo que conviene tener en cuenta antes de usarla en produccion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend MFCC + clasificador GRU (red recurrente) |
| Parametros totales | 271.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24.000 muestras (1,5 s a 16 kHz) |
| Tipos de cuantizacion | F32 (unico formato publicado) |
| Idiomas soportados | no disponible (deteccion de una frase concreta en ingles: "hey mycroft") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`hey_mycroft.gguf`, 1,15 MB) |
| Entrada | 24.000 muestras, 16 kHz mono float (int16 / 32768), 1,5 s |
| Salida | `speech2class`, granularidad de clip, etiquetas `[not-wake, wake]` |
| Puntuacion | sigmoide en crudo; el decodificador de umbral y el detector de disparo se aplican en el host |

## Arquitectura y entrenamiento

El modelo reproduce la arquitectura de Precise-lite: un frontend de extraccion de caracteristicas MFCC integrado en el grafo, seguido de un clasificador GRU que opera sobre la secuencia de coeficientes y produce una unica puntuacion sigmoide por clip. La conversion a loom reimplementa la GRU de Keras de forma desenrollada, con `reset_after=False` y sigmoide duro, y mantiene el calculo MFCC dentro del grafo para que el modelo acepte audio en crudo sin preprocesado externo en Python.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de horas de audio, la composicion de voces o si hubo aumento de datos; esos detalles pertenecen al modelo Precise-lite original y no se recogen en la model card. Tampoco se documenta ningun proceso de ajuste fino adicional durante la conversion: el objetivo declarado es la paridad funcional con la implementacion de referencia. La validacion de conversion se realizo contra onnxruntime con MFCC de sonopy sobre 71 ventanas (frases de espeak-ng en tres voces, un clip de habla, silencio, ruido y un tono), con una diferencia maxima de puntuacion de 1,5e-5 y una media de 3,2e-7; con umbral 0,5 la deteccion coincide en 71 de 71 ventanas.

## Capacidades

- Deteccion de palabra de activacion: clasifica una ventana de 1,5 s de audio a 16 kHz como `wake` o `not-wake` para la frase "hey mycroft".
- Entrada de audio en crudo: el GGUF incluye el frontend MFCC, por lo que no requiere calculo de caracteristicas en el host.
- Puntuacion continua: devuelve la sigmoide en crudo, lo que permite aplicar umbrales y ventanas de confirmacion configurables en el host.
- Integracion como motor de wake word en el plugin `ovos-ww-plugin-loom` de OpenVoiceOS.
- Ejecucion en CPU: no requiere GPU ni aceleradores; funciona en arquitecturas ARM de 32 bits como armv6l.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un clasificador de audio.

## Casos de uso

- Asistente por voz local: el modelo actua como primera etapa de un pipeline de asistente tipo OpenVoiceOS, detectando "hey mycroft" en audio continuo del microfono antes de activar el reconocimiento de voz y el LLM. Su tamano de 1,15 MB y su coste de CPU lo hacen adecuado para dispositivos siempre encendidos.
- Dispositivos embebidos de bajo consumo: con unos 140 ms por ventana en una Raspberry Pi Zero W, permite procesar audio en tiempo real en hardware muy limitado, incluidos SoC ARMv6, sin necesidad de GPU.
- Kioscos y electrodomesticos con activacion por voz: integrado en el plugin de OpenVoiceOS, sirve para despertar el asistente en entornos donde no se quiere enviar audio a la nube hasta que se detecta la frase.
- Prototipado de pipelines de voz: al ser un GGUF pequeno con paridad verificada frente a onnxruntime, es util para comparar runtimes y validar cadenas de captura de audio, MFCC y clasificacion en un solo fichero.
- Investigacion sobre wake words: sirve como referencia de linea base para medir tasas de falsos positivos y falsos negativos con distintos umbrales y condiciones de ruido, ya que expone la puntuacion sigmoide en crudo.
- Despliegue en entornos con restricciones de red: al ejecutarse en local y ocupar poco mas de 1 MB, puede distribuirse y actualizarse en dispositivos con conectividad intermitente o sin acceso a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta datos de paridad y de velocidad:

| Metrica | Valor |
|---|---|
| Diferencia maxima de puntuacion frente a onnxruntime + sonopy MFCC (71 ventanas) | 1,5e-5 |
| Diferencia media de puntuacion | 3,2e-7 |
| Coincidencia de deteccion con umbral 0,5 | 71 de 71 ventanas |
| Latencia por ventana de 1,5 s en Raspberry Pi Zero W (armv6l, CPU) | ~140 ms |

Las ventanas de prueba son habla sintetica (espeak-ng en tres voces) mas un clip de habla, silencio, ruido y un tono, por lo que no constituyen una evaluacion de calidad de deteccion en condiciones reales.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para ejecucion en CPU.
- Memoria: el fichero GGUF ocupa 1,15 MB en F32, por lo que el consumo de RAM es minimo y dominado por el runtime de loom.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente; se ha validado en Raspberry Pi Zero W (armv6l).
- GPU de consumo: irrelevante para este modelo; no aporta ventaja sobre CPU.
- Opciones de despliegue: libreria loom (`loom.Model.from_file("hey_mycroft.gguf", "cpu")`) y el plugin `ovos-ww-plugin-loom` de OpenVoiceOS.
- Latencia y throughput: aproximadamente 140 ms por ventana de 1,5 s en Raspberry Pi Zero W, lo que deja margen para procesar audio de forma continua con solapamiento en ese hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Precise "hey mycroft" para loom (este modelo) | MFCC + GRU | 271.778 | Audio crudo 16 kHz, 1,5 s | GGUF | Apache 2.0 | Conversion automatica, paridad verificada con onnxruntime |
| Mycroft Precise-lite `hey_mycroft` original | MFCC + GRU | no disponible | Audio crudo | Keras/TensorFlow y ONNX | no disponible | Modelo de referencia del que deriva esta conversion |
| Alternativas de wake word (Porcupine, openWakeWord) | no disponible | no disponible | Audio | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Conversion no revisada por humanos: la model card indica explicitamente que el proceso lo realizo Claude Opus 5.5 via Claude Code, lo que anade riesgo de errores no detectados en el grafo exportado.
- Frase unica: solo detecta "hey mycroft"; no es un modelo general de reconocimiento de voz ni admite otras frases sin reentrenar.
- Evaluacion limitada: la paridad se midio sobre habla sintetica mayoritariamente (espeak-ng), no sobre corpus de habla real con acentos, ruido de fondo variable o microfonos distintos.
- Umbral en el host: la salida es una sigmoide en crudo; sin el decodificador de umbral y el detector de disparo de Precise, el modelo no produce decisiones de activacion por si mismo.
- Idioma: no se documentan idiomas soportados; la frase objetivo es inglesa y no hay datos sobre robustez con hablantes no nativos.
- Sin datos de entrenamiento: se desconoce la composicion del dataset original, los sesgos acusticos y el rendimiento en poblaciones o entornos poco representados.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Precise-lite conviene verificar las condiciones del proyecto original y de las dependencias de conversion.
- Sin benchmarks de calidad: no hay tasas de falsos positivos o negativos publicadas, por lo que no puede compararse su precision real con otros motores de wake word.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS/precise-hey-mycroft-loom
- Modelos Precise-lite de OpenVoiceOS: https://github.com/OpenVoiceOS/precise-lite-models
- Plugin de wake word para loom: `ovos-ww-plugin-loom` (OpenVoiceOS)
