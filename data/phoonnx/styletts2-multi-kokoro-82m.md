# Phoonnx/styletts2-multi-kokoro-82m

## Resumen

styletts2-multi-kokoro-82m es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, derivado del modelo Kokoro-82M desarrollado por hexgrad. Lo publica Phoonnx, que lo empaqueta en formato ONNX para su uso con su propia libreria de TTS en Python, phoonnx. El modelo original Kokoro-82M se ha convertido en una referencia dentro del TTS open source por su relacion calidad-tamano, y esta version lo pone a disposicion de un ecosistema concreto (phoonnx y OVOS).

El modelo resuelve la sintesis de voz multilingue con un tamano muy reducido (82 millones de parametros) y una licencia permisiva (Apache 2.0), lo que lo hace adecuado para despliegues en local, entornos embebidos y asistentes de voz. Soporta ocho idiomas (ingles britanico y estadounidense, espanol, frances, hindi, italiano, japones, portugues de Brasil y chino) a traves de un front-end fonemico basado en espeak-ng y en los fonemizadores misaki.

La relevancia de esta ficha concreta radica en el empaquetado: no es un modelo nuevo entrenado desde cero, sino una conversion ONNX del Kokoro-82M orientada a la libreria phoonnx, con un conjunto amplio de voces predefinidas y una integracion directa con el asistente OVOS. Es, por tanto, una pieza de infraestructura mas que un avance en modelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz) |
| Parametros totales | 82 millones (heredados de Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | en-GB, en-US, es, fr, hi, it, ja-JP, pt-BR, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (IPA), misaki_en (IPA), misaki_ja (IPA), misaki_zh (IPA) |
| Tamano del repositorio | 0,5 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis de voz neuronal que combina un generador acustico con un discriminador de estilo y un decodificador vocacional (vocoder) integrado. StyleTTS2 se caracteriza por su capacidad de generar habla con prosodia natural y por su entrenamiento con objetivos adversarios y de reconstruccion, lo que le permite alcanzar calidad cercana a la humana con un numero de parametros reducido. En este caso, el modelo subyacente es Kokoro-82M, entrenado por hexgrad y publicado originalmente en Hugging Face.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento original. La contribucion de esta publicacion es la conversion a ONNX (a partir de onnx-community/Kokoro-82M-v1.0-ONNX) y el empaquetado para phoonnx, junto con un front-end de texto que normaliza y convierte la entrada a fonemas mediante espeak-ng o los fonemizadores misaki.

## Capacidades

- Sintesis de voz multilingue en ocho idiomas (en-GB, en-US, es, fr, hi, it, ja-JP, pt-BR, zh).
- Generacion de audio WAV a partir de texto mediante la API de phoonnx (`synthesize_wav`).
- Conjunto amplio de voces predefinidas (mas de 50 identificadores `kokoro/*`), incluyendo voces femeninas y masculinas en varios idiomas.
- Normalizacion y conversion de texto a fonemas mediante scriptconv, con soporte de espeak-ng y de los fonemizadores misaki para ingles, japones y chino.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de sintesis de voz.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en local: el modelo puede generar respuestas habladas en un asistente tipo OVOS o Mycroft, con la ventaja de su reducido tamano y su licencia permisiva, que permiten ejecutarlo en hardware modesto sin depender de servicios en la nube.
- Lectura de articulos y documentos: integrado en un pipeline de TTS, convierte texto en audio para aplicaciones de accesibilidad, con soporte de varios idiomas para contenido multilingue.
- Audiolibros y contenido narrado: el conjunto de voces permite elegir timbres distintos y generar narraciones largas por fragmentos, aprovechando la calidad prosodica de StyleTTS2.
- Sistemas de anuncios y notificaciones: en entornos de domotica o industria, el modelo puede sintetizar mensajes cortos y dinamicos con baja latencia.
- Prototipado de interfaces conversacionales: los desarrolladores pueden integrar rapidamente TTS en aplicaciones Python mediante la API de phoonnx y evaluar distintas voces sin coste de licencia.
- Aplicaciones educativas de aprendizaje de idiomas: la variedad de idiomas y voces permite generar ejemplos de pronunciacion en ingles, espanol, frances, italiano, portugues, hindi, japones y chino.
- Despliegue en entornos embebidos o sin conexion: al ser un modelo ONNX de 82 M de parametros, puede ejecutarse en dispositivos con recursos limitados, lo que resulta util para kioscos, dispositivos IoT o aplicaciones de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo (82 M de parametros, repositorio de 0,5 GB), es previsible que quepa en GPU consumer con pocos GB de VRAM, pero no se confirma con datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la informacion; el formato ONNX y el reducido tamano sugieren que podria ejecutarse en GPUs de gama media, pero no se aportan datos.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| styletts2-multi-kokoro-82m (este) | 82 M | 8 | Apache 2.0 | ONNX | Empaquetado para phoonnx |
| hexgrad/Kokoro-82M | 82 M | 8 | Apache 2.0 | safetensors (original) | Modelo upstream de hexgrad |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82 M | 8 | Apache 2.0 | ONNX | Conversion ONNX de referencia |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo entre estas variantes; las diferencias principales son de empaquetado y de ecosistema de ejecucion (phoonnx frente a otras librerias).

## Limitaciones y advertencias

- Es un modelo de sintesis de voz, no de lenguaje: no genera texto, razonamiento ni codigo.
- La calidad de la pronunciacion depende del front-end fonemico; el uso del port espyak en lugar de espeak-ng puede provocar errores en algunas palabras, segun advierte la propia model card.
- Requiere instalar espeak-ng (o el extra `phoonnx[espeak]`) para el correcto funcionamiento del fonemizador.
- No se han publicado datos de sesgos, alucinacion (en el sentido de artefactos de audio) ni evaluaciones de robustez en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo upstream (hexgrad/Kokoro-82M) y de las voces incluidas.
- El modelo esta empaquetado para una libreria concreta (phoonnx); su uso fuera de ese ecosistema requiere adaptar la integracion.
- No se dispone de informacion sobre latencia, throughput ni calidad subjetiva (MOS) en la documentacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-multi-kokoro-82m
- Modelo upstream: https://huggingface.co/hexgrad/Kokoro-82M
- Conversion ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
