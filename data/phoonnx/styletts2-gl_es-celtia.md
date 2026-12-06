# Phoonnx/styletts2-gl_es-celtia

## Resumen

StyleTTS2-gl_es-celtia es un modelo de sintesis de voz (text-to-speech) en gallego empaquetado en formato ONNX por Phoonnx para su libreria de inferencia `phoonnx`. El modelo original, desarrollado por Proxecto Nos bajo el nombre `Nos_StyleTTS2-Celtia-GL`, se ha reconvertido y distribuido con el identificador `Phoonnx/styletts2-gl_es-celtia` para facilitar su ejecucion en Python y en el ecosistema OVOS (Open Voice OS) sin necesidad de dependencias de entrenamiento.

La arquitectura subyacente es StyleTTS2, un sistema TTS neuronal que combina un modelo acustico con un decoder basado en difusion y un discriminador de estilo para generar voz natural. El modelo esta especializado en gallego (`gl-ES`) y utiliza fonemas del alfabeto Cotovia como entrada de texto, lo que lo vincula a la cadena de procesamiento `scriptconv` del mismo ecosistema.

Su relevancia actual radica en que cubre un hueco practico: TTS neuronal de calidad para gallego con licencia Apache 2.0, empaquetado para despliegue en produccion mediante ONNX Runtime. El repositorio ocupa 0,8 GB y acumula 88 descargas, lo que indica un uso incipiente pero real en proyectos de sintesis de voz para esta lengua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gallego (`gl`, `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Cotovia (alfabeto Cotovia) |
| Tamano del repositorio | 0,8 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Autor original | Proxecto Nos |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura TTS neuronal que integra un encoder de estilo y un decoder basado en difusion para modelar prosodia y timbre de forma mas expresiva que los sistemas TTS clasicos basados en Tacotron o FastSpeech. El modelo emplea un discriminador de estilo durante el entrenamiento que permite separar contenido linguistico de caracteristicas del hablante, lo que habilita clonacion de voz a partir de audio de referencia.

En el caso de esta ficha, el modelo es una reconversion del checkpoint original `proxectonos/Nos_StyleTTS2-Celtia-GL` al formato ONNX para su ejecucion con `phoonnx`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el empaquetado ONNX con integracion del fonemizador Cotovia mediante `scriptconv[gl]`, que normaliza el texto y lo convierte a fonemas antes de la sintesis.

## Capacidades

- Sintesis de voz en gallego (`gl-ES`) a partir de texto.
- Clonacion de voz zero-shot a partir de audio de referencia, segun la model card del empaquetado.
- Normalizacion y fonemizacion de texto mediante el fonemizador Cotovia (`CotoviaPhonemizer` de `scriptconv_copyleft.phonemizers.gl`).
- Generacion de audio WAV mediante la API `voice.synthesize_wav(text, wav_file)`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python con la libreria `phoonnx` y pesos ONNX.
- No se documentan capacidades de vision, audio de entrada distinto de la referencia de voz, tool calling ni razonamiento multi-paso.

## Casos de uso

- **Asistentes de voz en gallego:** el modelo puede integrarse en OVOS mediante `ovos-tts-plugin-phoonnx` para dotar de voz a asistentes domesticos en gallego, aprovechando la configuracion JSON de `mycroft.conf` documentada en la model card.
- **Lectura de contenido web y documentos:** sintesis de articulos, noticias o documentacion en gallego para accesibilidad o consumo en audio, usando la API `synthesize_wav` sobre texto normalizado por Cotovia.
- **Clonacion de voz para locuciones personalizadas:** a partir de un audio de referencia, el modelo permite generar locuciones con el timbre de un hablante concreto, util para audiolibros o contenido de marca.
- **Subtitulado y doblaje automatizado:** generacion de pistas de audio en gallego para videos previamente transcritos, integrándose en pipelines de postproduccion.
- **Sistemas de navegacion y avisos hablados:** sintesis de instrucciones cortas en gallego para aplicaciones de movilidad o kioscos interactivos, donde la latencia de un modelo ONNX es adecuada.
- **Investigacion en TTS para lenguas minorizadas:** uso del checkpoint como base para experimentos de adaptacion, fine-tuning o evaluacion de prosodia en gallego, dado que la licencia Apache 2.0 permite modificaciones y redistribucion.
- **Prototipado de interfaces conversacionales:** integracion en bots de voz o IVR en gallego para pruebas de concepto, gracias a la instalacion ligera (`pip install --pre phoonnx "scriptconv[gl]"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explicita; el repositorio ocupa 0,8 GB, por lo que la inferencia ONNX deberia caber en GPUs consumer con 4-8 GB de VRAM, aunque no se confirma en la documentacion.
- **GPU recomendadas:** no disponible. Al ejecutarse en ONNX Runtime, puede correr en CPU y en GPUs NVIDIA/AMD compatibles con ONNX Runtime.
- **GPU consumer:** probablemente compatible con RTX 3060, RTX 4060 o superiores, dado el tamano del modelo, aunque no se documenta oficialmente.
- **Opciones de despliegue:** `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/styletts2-gl_es-celtia | StyleTTS2 | Gallego | Apache 2.0 | ONNX | Hugging Face |
| proxectonos/Nos_StyleTTS2-Celtia-GL | StyleTTS2 | Gallego | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | Multiples | Apache 2.0 | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma unico:** el modelo solo soporta gallego (`gl-ES`); no se documenta soporte multilingue.
- **Dependencia del fonemizador Cotovia:** la calidad de la sintesis depende de la normalizacion y fonemizacion de `scriptconv[gl]`; textos con abreviaturas, numeros o simbolos no cubiertos pueden degradar la salida.
- **Clonacion de voz:** la capacidad de clonar hablantes a partir de audio de referencia conlleva riesgos de uso indebido (suplantacion, deepfakes); no se documentan salvaguardas en la model card.
- **Sesgos:** no se documentan sesgos conocidos, pero al entrenarse presumiblemente con voces de Proxecto Nos, el timbre y prosodia pueden estar limitados a un registro concreto.
- **Alucinacion en TTS:** no aplica en el sentido textual, pero pueden aparecer artefactos acusticos o pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento.
- **Licencia:** Apache 2.0 permite uso comercial y modificacion, pero se recomienda verificar la licencia del checkpoint original `proxectonos/Nos_StyleTTS2-Celtia-GL` antes de produccion.
- **Madurez:** 88 descargas y 0 likes indican un modelo poco validado por la comunidad; conviene evaluar la calidad acustica antes de desplegarlo en produccion.
- **Formato ONNX:** aunque facilita el despliegue, limita el fine-tuning directo; para reentrenar habria que partir del checkpoint original.

## Enlaces

- [Hugging Face: Phoonnx/styletts2-gl_es-celtia](https://huggingface.co/Phoonnx/styletts2-gl_es-celtia)
- [Checkpoint original: proxectonos/Nos_StyleTTS2-Celtia-GL](https://huggingface.co/proxectonos/Nos_StyleTTS2-Celtia-GL)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion StyleTTS2 de Phoonnx](https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7)
