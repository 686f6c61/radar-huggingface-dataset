# strangelab/KittenTTS-2-Nano-French-ONNX

## Resumen

KittenTTS 2 Nano French ONNX es una variante cuantizada y adaptada al frances del modelo de sintesis de voz KittenML/kitten-tts-2-nano, publicada por el usuario strangelab. Su proposito es mitigar uno de los defectos tipicos del modelo base en frances: la pausa inicial excesiva (a menudo percibida como un "euh" alargado) antes de la primera palabra de la frase. La solucion pasa por limitar a 250 ms la apertura predicha antes de la sintesis, sin eliminar palabras reales introducidas por el usuario en el texto de entrada.

El modelo se distribuye en formato ONNX, con dos variantes de cuantizacion (int8 e int4), orientadas a inferencia en CPU y a entornos completamente offline, como la generacion de audiolibros. Mantiene las tres voces francesas del modelo base (Juliette, Gabriel y Nicolas) y genera salida WAV mono a 24 kHz. Su licencia Apache 2.0 y su dependencia de ONNX Runtime lo hacen especialmente adecuado para despliegues ligeros sin GPU.

La relevancia actual radica en que ofrece una mejora concreta y medible sobre una tarea de produccion (sintesis francesa de baja latencia en CPU) sin cambiar el modelo de referencia, algo interesante para pipelines de lectura por voz en los que la latencia de arranque y el peso del fichero importan mas que la calidad maxima subjetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz (KittenTTS 2 Nano); arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | int8 (17,37 MB el grafo) e int4 (8,83 MB el grafo) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos: int8 e int4) |

Datos adicionales de la model card: el fichero de voces francesas ocupa 1,57 MB; la salida es WAV mono a 24 kHz; el repositorio ocupa 0,0 GB en Hugging Face; el modelo base es KittenML/kitten-tts-2-nano.

## Arquitectura y entrenamiento

Se trata de una version cuantizada del modelo base KittenML/kitten-tts-2-nano, exportada a ONNX en precisiones int8 e int4. No se proporciona en la informacion disponible la arquitectura interna del modelo base (tipo de backbone, numero de capas, diseno del vocoder, etc.), por lo que no se puede detallar mas alla de su identificacion como modelo TTS de la familia KittenTTS 2 en variante Nano.

La innovacion tecnica principal es el recorte de la apertura predicha: en el grafo original, el modelo tiende a predecir una pausa o vocalizacion inicial larga que se manifiesta como un "euh" prolongado antes de hablar. El grafo ONNX publicado aplica un limite de 250 ms a esa apertura predicha antes de la sintesis, lo que reduce el numero de frames activos previos al habla y no altera las palabras reales del texto de entrada (un "Euh" escrito explicitamente sigue pronunciandose). No se indica en la informacion disponible si el modelo base se entreno con datos adicionales, RLHF/DPO u otros procedimientos, ni datos sobre cantidad de horas de audio o composicion del dataset de entrenamiento.

## Capacidades

- Sintesis de texto a voz en frances con salida WAV mono a 24 kHz.
- Tres voces francesas disponibles: Juliette, Gabriel y Nicolas.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Funcionamiento completamente offline una vez descargados el grafo seleccionado, las voces francesas y la configuracion.
- Dos variantes de tamano: int8 (mayor fidelidad frente al grafo original) e int4 (menor huella en disco).
- Limite de 250 ms en la pausa inicial predicha para reducir el arranque con vocalizaciones largas.
- Compatibilidad con el paquete `kittenml` 0.9.9 mediante la API `KittenTTS`.
- Integracion verificada con el worker de TTS de ebook2audiobook (v26.12.16) en CPU.
- No se documentan en la informacion disponible capacidades adicionales como clonacion de voz, control de emocion, tool calling o agentes.

## Casos de uso

- Generacion de audiolibros offline: el modelo convierte texto frances en WAV mono a 24 kHz en CPU, lo que encaja en flujos batch donde no se dispone de GPU; la reduccion de la pausa inicial evita silencios largos o "euh" no deseados al principio de cada parrafo.
- Integracion en ebook2audiobook: la model card confirma que funciona en el worker `kitten_tts_worker.py` de ebook2audiobook (v26.12.16) en CPU, reemplazando el grafo int8 de Nano; es un uso directo para automatizar la conversion de libros electronicos en audiolibros en frances.
- Asistentes de voz locales y privados: al ejecutarse sobre ONNX Runtime en CPU sin llamadas de red tras la primera descarga, sirve para sistemas de lectura o aviso por voz en entornos sin GPU y con requisitos de privacidad.
- Notificaciones y locuciones automatizadas en frances: con grafos de 8,83 MB (int4) o 17,37 MB (int8) y apertura limitada a 250 ms, el modelo es util para alertas de sistema, mensajes embebidos o avisos en dispositivos de recursos limitados.
- Prototipado rapido con Python: via `KittenTTS("strangelab/KittenTTS-2-Nano-French-ONNX")` y `generate_to_file(...)`, se puede integrar la sintesis en scripts y pipelines de evaluacion sin montar un servidor de inferencia.
- Pruebas comparativas de cuantizacion: la disponibilidad simultanea de int8 e int4 permite evaluar el compromiso entre tamano del grafo y calidad percibida para un caso de uso concreto antes de elegir una variante en produccion.

## Benchmarks y rendimiento

Los siguientes datos provienen del model-index declarado por el autor (sin verificacion externa). El conjunto de prueba son seis frases cortas en frances y las tres voces de Nano, 18 clips por grafo, ejecutados en CPU. Se comparan el grafo original con el grafo con limite de apertura de 250 ms; las metricas de "first word" se obtuvieron con Whisper Small o energia temprana, sin valoracion humana.

| Grafo | Mediana de apertura predicha | Frames activos antes del habla (18 clips) | Primera palabra correcta |
|---|---|---:|---:|
| int8 original (17,37 MB) | 900 ms | 346 | 9 de 18 |
| int8 limitado a 250 ms (17,37 MB) | 250 ms | 44 | 10 de 18 |
| int4 original (8,83 MB) | 912,5 ms | 340 | 9 de 18 |
| int4 limitado a 250 ms (8,83 MB) | 250 ms | 43 | 11 de 18 |

Notas del autor: los frames activos son tramas de 25 ms con RMS superior a -45 dBFS dentro de la apertura predicha, excluyendo los ultimos 50 ms; cuentan respiraciones y partes de palabras reales, no palabras no deseadas. El reconocimiento con Whisper Small a veces omitio hesitaciones escritas o mal interpreto numeros, y la prueba no permite concluir mejoras generales de calidad de voz.

## Requisitos de hardware

- Inferencia en CPU: probado por el autor en un Apple M4 con Python 3.12 y `onnxruntime`, con el paquete `kittenml` 0.9.9.
- Huella de disco: 17,37 MB para el grafo int8 mas 1,57 MB del fichero de voces francesas, mas 8,83 MB si se usa int4.
- GPU: no es necesaria; no se documentan pruebas en GPU (A100, H100, RTX 4090 u otras) en la informacion disponible.
- Cabida en GPU de consumo: irrelevante para el caso documentado, ya que la ejecucion de referencia es en CPU.
- Opciones de despliegue: ONNX Runtime con Python (`kittenml==0.9.9`, `onnxruntime`, `soundfile`, `numpy`, `huggingface_hub`, `phonemizer`, `espeakng-loader`, `num2words`) e integracion en ebook2audiobook; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia: la mediana de apertura predicha se reduce de 900/912,5 ms a 250 ms; no se publican cifras de throughput ni de tiempo total por frase.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Voces / idioma | Licencia | Observaciones |
|---|---|---|---|---|---|
| KittenTTS 2 Nano French ONNX (este) | TTS ONNX int8/int4 | 17,37 MB (int8) / 8,83 MB (int4) de grafo | 3 voces, frances | Apache 2.0 | Pausa inicial limitada a 250 ms |
| KittenML/kitten-tts-2-nano (base) | TTS KittenTTS 2 Nano | no disponible | Frances (entre otros) | Apache 2.0 segun modelo base | Grafo original; apertura mediana 900-912,5 ms en la prueba del autor |
| KittenML/kitten-tts-2-pico | TTS KittenTTS 2 Pico | no disponible | Frances, 4 voces distintas segun la model card | Apache 2.0 segun modelo base | Alternativa pequena si cualquier voz francesa es aceptable |

No se dispone en la informacion proporcionada de otros modelos TTS directamente comparables (mismos parametros, mismo entorno ONNX y misma tarea en frances) con datos de rendimiento.

## Limitaciones y advertencias

- El recorte de apertura reduce el tiempo en el que puede haber sonido al inicio, pero no corrige la pronunciacion ni la calidad general de la voz; el propio autor advierte que la prueba no permite concluir mejoras subjetivas.
- Las metricas de benchmarks estan declaradas por el autor y no verificadas, y proceden de un conjunto muy pequeno (seis frases, 18 clips) con Whisper Small como evaluador auxiliar, que a veces omite hesitaciones o confunde numeros.
- La duracion real del silencio puede variar entre ejecuciones; la apertura de 250 ms es la predicha, no necesariamente la observada.
- Solo esta soportado el frances; no hay multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base KittenML/kitten-tts-2-nano y de las dependencias (por ejemplo, espeakng-loader y phonemizer) antes de produccion.
- La integracion documentada con ebook2audiobook exige una copia separada de la carpeta de Nano con el fichero frances int8 reemplazado, porque el preset integrado descarga el original; este proceso no es automatico.
- El uso en produccion debe asumir riesgo de artefactos de sintesis propios de modelos pequenos y cuantizados (int4 especialmente), no evaluados cualitativamente en la informacion disponible.
- El repositorio indica 0,0 GB de tamano y 86 descargas, lo que sugiere poca adopcion y validacion comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/KittenTTS-2-Nano-French-ONNX
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-nano
- Alternativa Pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Paquete Python kittenml 0.9.9: https://pypi.org/project/kittenml/0.9.9/
- Worker de ebook2audiobook usado en las pruebas: https://github.com/DrewThomasson/ebook2audiobook/blob/616129c3b498436f91ea3fc571fec777f1a10843/lib/classes/tts_engines/workers/kitten_tts_worker.py
- Whispers Small para la comprobacion de la primera palabra: https://huggingface.co/Systran/faster-whisper-small/tree/536b0662742c02347bc0e980a01041f333bce120
