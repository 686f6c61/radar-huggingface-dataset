# shefowl/neutts-mini-1-polish

## Resumen

NeuTTS Mini 1 Polish es un ajuste fino en polaco de NeuTTS Mini 1, un modelo de síntesis de voz (text-to-speech) de 37 millones de parámetros desarrollado originalmente por Neuphonic y adaptado por el usuario shefowl. El modelo base no habla polaco, por lo que este fine-tune reentrena el backbone de voz sobre corpus polacos abiertos y modifica los parámetros de muestreo internos, manteniendo sin cambios el decodificador de audio y el codificador de voz originales.

Su relevancia radica en que ofrece clonación de voz a partir de 5-8 segundos de audio de referencia con un modelo lo bastante pequeño para ejecutarse en el procesador de un teléfono móvil (aproximadamente 0,5 s para una respuesta de un segundo en un Pixel 10a usando dos núcleos). Según las mediciones del autor, obtiene la tasa de error de palabra más baja en respuestas cortas (3,1 %) frente a alternativas como ZONOS3-Mini y Pocket TTS Polish, y es el más rápido de los tres (20× tiempo real en dos núcleos de escritorio).

El modelo se distribuye en formato GGUF cuantizado q8_0 y requiere aplicar un parche (`polish.patch`) al motor oficial de NeuTTS, ya que este aún no incluye soporte nativo para polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (backbone de 37M + decodificador de audio + codificador de voz para clonación); arquitectura interna no detallada en la información disponible |
| Parametros totales | 10.731.473 (metadatos del Hub); la model card indica 37M para el modelo de voz |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | Polaco (pl) |
| Licencia | neutts-open-license-1.1 (`other`) |
| Formato de pesos | GGUF (`neutts-mini-1-polish-q8_0.gguf`, `neutts-decoder-q8_0.gguf`, `neutts-voice-encoder-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo se compone de tres piezas: un backbone de síntesis de voz de 37M parámetros (reentrenado en este fine-tune), un decodificador de audio (sin cambios respecto al modelo base) y un codificador de voz necesario únicamente para la clonación (también sin cambios). La model card no detalla la arquitectura interna del backbone (transformer, SSM u otra), por lo que este dato no está disponible.

El entrenamiento utilizó aproximadamente 175 horas de voz en polaco procedente de corpus publicados abiertamente, más 4,5 horas de inglés mantenidas en la mezcla. La fuente principal documentada son audiolibros de Wolne Lektury (163 horas, 1134 libros, con licencias libres por grabación) y CML-TTS. No se menciona el uso de RLHF ni DPO. Además del reentrenamiento, se modificaron los parámetros de muestreo internos del modelo.

## Capacidades

- Síntesis de voz (text-to-speech) en polaco con salida de audio en streaming.
- Clonación de voz a partir de 5-8 segundos de audio de referencia y la transcripción literal de lo dicho en esa grabación.
- Ejecución on-device: el modelo está diseñado para correr en el procesador de un teléfono móvil.
- Latencia baja: primer sonido tras unos 54 ms (mediana en escritorio) o unos 0,15 s en Pixel 10a con streaming.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Asistentes de voz en dispositivos móviles: el modelo cabe en un teléfono y sintetiza respuestas de 1-4 segundos en 0,5-0,8 s con dos núcleos, lo que permite integrarlo en aplicaciones de asistente personal sin depender de la nube.
- Audiolibros y lectura de textos en polaco: las 163 horas de audiolibros de Wolne Lektury en el entrenamiento lo hacen adecuado para narrar contenido literario, aunque requiere escribir números, fechas y abreviaturas en palabras porque no hay normalizador de texto.
- Atención al cliente con voz personalizada: la clonación a partir de 5-8 segundos permite generar respuestas habladas con la voz de un agente concreto en aplicaciones de IVR o soporte telefónico.
- Contenido accesible: conversión de texto a voz para personas con discapacidad visual o para lectura de notificaciones y mensajes en polaco en entornos de baja latencia.
- Integración en pipelines de generación de audio por lotes: el rendimiento de 20× tiempo real en dos núcleos de escritorio permite sintetizar grandes volúmenes de texto en servidores modestos.
- Pruebas de concepto de clonación de voz en investigación: el tamaño reducido (54,1 MB el backbone q8_0) y la licencia abierta facilitan experimentos reproducibles con corpus como FLEURS o Clarin-PL.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (240 tomas por modelo, seis voces no vistas en entrenamiento, medición con Cohere Transcribe 2):

| Metrica | NeuTTS Mini 1 Polish | ZONOS3-Mini | Pocket TTS Polish 6L |
|---|---:|---:|---:|
| Parametros | 37M | 800M (~100M activos) | 110M |
| WER, respuestas cortas | 3,1 % | 10,7 % | 5,6 % |
| WER, frases cotidianas | 1,0 % | 1,7 % | 3,9 % |
| WER, frases FLEURS | 2,7 % | 3,1 % | 5,5 % |
| Tomas silenciosas (de 240) | 0 | 0 | 6 |
| Similitud de voz (coseno ECAPA) | 0,49 | 0,68 | 0,35 |
| Velocidad (dos núcleos de escritorio) | 20× tiempo real | 2,2× tiempo real | 9,5× tiempo real |
| Primer sonido (mediana) | 54 ms | 274 ms | 30 ms |

Condiciones de medida: Ryzen 7 7700X con dos núcleos, modelos cuantizados (este modelo tal como se publica, ZONOS3-Mini en su motor nativo con decodificador int8, Pocket TTS con `quantize=True`). No hay resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explícita; los tres ficheros GGUF q8_0 suman aproximadamente 128 MB en disco (54,1 MB backbone + 24,5 MB decodificador + 49,2 MB codificador de voz).
- GPU recomendadas: no se documentan; el modelo está orientado a CPU, incluido el procesador de un teléfono móvil.
- Cabe en cualquier GPU consumer y en CPUs de escritorio; en Pixel 10a con dos núcleos tarda unos 0,5 s para una respuesta de un segundo y 0,8 s para una frase de cuatro segundos.
- Opciones de despliegue: motor oficial de NeuTTS (https://github.com/neuphonic/neutts) compilado con CMake, aplicando `polish.patch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20× tiempo real en dos núcleos de Ryzen 7 7700X; primer sonido tras 54 ms de mediana en escritorio y ~0,15 s en Pixel 10a con streaming.

## Comparativa con modelos similares

| Modelo | Parametros | WER respuestas cortas | WER frases cotidianas | Similitud de voz | Velocidad | Licencia |
|---|---:|---:|---:|---:|---:|---|
| NeuTTS Mini 1 Polish | 37M | 3,1 % | 1,0 % | 0,49 | 20× tiempo real | neutts-open-license-1.1 |
| ZONOS3-Mini | 800M (~100M activos) | 10,7 % | 1,7 % | 0,68 | 2,2× tiempo real | no disponible en la información |
| Pocket TTS Polish 6L | 110M | 5,6 % | 3,9 % | 0,35 | 9,5× tiempo real | no disponible en la información |

Según los datos del autor, este modelo lidera en precisión de palabras y velocidad, ZONOS3-Mini en similitud de voz, y Pocket TTS en tiempo hasta el primer sonido (30 ms).

## Limitaciones y advertencias

- El modelo base no habla polaco; este fine-tune es una versión modificada y requiere aplicar `polish.patch` al motor oficial, que aún no lista polaco.
- No dispone de normalizador de texto en la ruta polaca: números, fechas y abreviaturas deben escribirse en palabras.
- La transcripción de la grabación de referencia (`--voice-text`) debe incluir puntuación; sin ella, el WER sube de ~4 % a 8-15 % en dos de las seis voces probadas.
- La similitud de voz (0,49) queda por debajo de ZONOS3-Mini (0,68), por lo que la fidelidad del clon es menor que la de la alternativa.
- Licencia `neutts-open-license-1.1` (categoría `other`): las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero LICENSE del repositorio.
- Riesgo de alucinación o errores de pronunciación en textos fuera del dominio de entrenamiento (audiolibros y corpus abiertos); no se documentan sesgos específicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria extensa.
- Los benchmarks son mediciones propias del autor con un único evaluador automático (Cohere Transcribe 2), cuyos errores se incluyen en las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/neutts-mini-1-polish
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Motor oficial de NeuTTS: https://github.com/neuphonic/neutts
- ZONOS3-Mini (comparativa): https://huggingface.co/Zyphra/ZONOS3-Mini
- Pocket TTS Polish 6L (comparativa): https://huggingface.co/shefowl/pocket-tts-polish-6l
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Wolne Lektury (fuente de audiolibros): https://wolnelektury.pl
