# Zkshazly/hunafa-quran-small

## Resumen

`Zkshazly/hunafa-quran-small` es un modelo de reconocimiento automático del habla (ASR) especializado en recitación del Corán, publicado por el usuario Zkshazly para su uso en la aplicación Hunafa, que verifica la memorización de un recitador directamente en el teléfono y sin conexión a internet. Se trata de una conversión a ONNX en formato sherpa-onnx del modelo `deepdml/whisper-small-ar-quran-mix-norm`, que a su vez es un ajuste fino de `openai/whisper-small` sobre audio de recitación coránica en árabe.

El modelo base conserva la arquitectura encoder-decoder de Whisper en su variante small (unos 244 millones de parámetros en el modelo original), con pesos exportados a ONNX y cuantizados a int8 de forma dinámica en las capas MatMul del encoder y del decoder. El resultado son tres ficheros que ocupan aproximadamente 0,4 GB en total, pensados para ejecutarse en dispositivos móviles con sherpa-onnx en modo offline, con idioma `ar` y tarea `transcribe`.

La relevancia de este modelo es práctica: demuestra un flujo completo de despliegue de Whisper especializado en árabe coránico en el borde (edge), con cuantización int8 y sin dependencia de servidores. No se realizó ningún entrenamiento adicional durante la conversión, de modo que la calidad de reconocimiento es la del modelo original, ligeramente degradada por la cuantización int8. El repositorio se creó el 28 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) exportado a ONNX para sherpa-onnx |
| Parametros totales | Aproximadamente 244 millones (modelo base Whisper small); no se indica cifra exacta en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small original: ventana de audio de 30 segundos) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de las capas MatMul en encoder y decoder) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) para sherpa-onnx; ficheros `quran-small-encoder.int8.onnx`, `quran-small-decoder.int8.onnx` y `quran-small-tokens.txt` |

Tamanos de fichero declarados en la model card:

| Fichero | Bytes |
|---|---|
| `quran-small-encoder.int8.onnx` | 112.413.417 |
| `quran-small-decoder.int8.onnx` | 262.200.764 |
| `quran-small-tokens.txt` | 866.987 |

Tamano total del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Whisper: un encoder que procesa espectrogramas log-Mel de audio y un decoder autoregresivo que genera tokens de texto. En esta publicación los pesos se exportaron al formato esperado por sherpa-onnx (encoder, decoder y tokens) y se cuantizaron a int8 mediante cuantización dinámica de las capas MatMul, con el objetivo de reducir el tamano y acelerar la inferencia en telefonos.

No se llevo a cabo entrenamiento adicional en esta conversión. El linaje es: `openai/whisper-small` (Apache 2.0), ajustado en `deepdml/whisper-small-ar-quran-mix-norm` (Apache 2.0) sobre audio de recitación coránica en árabe, y posteriormente convertido a ONNX int8 por Zkshazly. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el ajuste del modelo base; únicamente indica que se uso el modelo `deepdml/whisper-small-ar-quran-mix-norm` como origen.

No se documentan innovaciones técnicas adicionales más allá de la exportación a ONNX y la cuantización int8 dinámica. El uso previsto es el reconocedor Whisper offline de sherpa-onnx con idioma `ar` y tarea `transcribe`.

## Capacidades

- Reconocimiento automático del habla en árabe, orientado específicamente a recitación coránica.
- Transcripción offline: la model card indica uso sin conexión a internet para comprobar la memorización de un recitador en el telefono.
- Ejecución en dispositivos móviles mediante sherpa-onnx, con pesos en ONNX int8.
- Soporte de la tarea `transcribe` en el reconocedor Whisper offline de sherpa-onnx, con idioma `ar`.
- No se documentan capacidades de traducción, tool calling, function calling, razonamiento multi-paso, visión ni audio adicional en la información disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Verificación de memorización coránica en el telefono: el modelo transcribe la recitación del usuario en local, sin internet, y la aplicación compara el texto reconocido con el texto esperado. La ejecución int8 en ONNX y sherpa-onnx lo hace viable en dispositivos que no pueden cargar un modelo Whisper en punto flotante.
- Aplicaciones educativas de recitación: se puede integrar en una app para adultos y niños que practican la lectura del Corán, ofreciendo retroalimentación inmediata sobre el texto recitado a partir de la transcripción generada.
- Soporte a comunidades con conectividad limitada: al no requerir red, el modelo es adecuado para entornos rurales o con acceso intermitente a internet donde se enseña memorización coránica.
- Procesamiento por lotes en dispositivos modestos: la cuantización int8 reduce el tamaño del modelo a unos pocos cientos de megabytes, lo que permite empaquetarlo en una aplicación móvil sin servidores.
- Transcripción offline de grabaciones de recitación para archivo o indexación local.
- Evaluación de sistemas ASR específicos de dominio: el modelo sirve como referencia para comparar el impacto de la cuantización int8 frente al modelo en precisión original en tareas de recitación coránica.
- Prototipos de investigación sobre ASR en árabe clásico y lectura coránica, reutilizando el formato estándar ONNX y el ecosistema sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño total de pesos en int8: aproximadamente 0,4 GB (encoder 112,4 MB, decoder 262,2 MB, tokens 0,9 MB), según los ficheros listados.
- Inferencia en CPU de movil y de escritorio con sherpa-onnx (formato ONNX int8), sin necesidad de GPU.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo está pensado para ejecución en el dispositivo, no para servir en GPU de datacenter.
- Cabe en cualquier dispositivo con al menos ~1 GB de memoria libre aproximadamente para cargar los ficheros int8 y el runtime de sherpa-onnx; no se especifican minimos exactos.
- Opciones de despliegue: sherpa-onnx (reconocedor Whisper offline, `language=ar`, `task=transcribe`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX de sherpa-onnx y la tarea es ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato de despliegue |
|---|---|---|---|---|---|
| `Zkshazly/hunafa-quran-small` | ~244M (Whisper small) | No disponible (Whisper small: ventana de 30 s) | Arabe (`ar`) | Apache 2.0 | ONNX int8 para sherpa-onnx |
| `deepdml/whisper-small-ar-quran-mix-norm` | ~244M (Whisper small) | No disponible | Arabe (`ar`) | Apache 2.0 | PyTorch / safetensors (modelo base del anterior) |
| `openai/whisper-small` | ~244M | 30 s (nativo en Whisper) | Multilingue | Apache 2.0 | PyTorch / safetensors / ONNX |
| `openai/whisper-tiny` | ~39M | 30 s (nativo en Whisper) | Multilingue | Apache 2.0 | PyTorch / safetensors / ONNX |

Notas de la comparativa: `hunafa-quran-small` es una conversión del modelo `deepdml/whisper-small-ar-quran-mix-norm`, por lo que su precisión de int8 es función de ese modelo base. Frente a `openai/whisper-small`, el modelo está especializado en árabe coránico y viene preempaquetado para sherpa-onnx; frente a `openai/whisper-tiny`, tiene una huella de memoria sustancialmente mayor pero no se dispone de comparación de precisión en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente que la calidad de reconocimiento es la del modelo original, ligeramente reducida por la cuantización int8.
- El modelo es específico de árabe (`ar`) y está orientado a recitación coránica; el rendimiento fuera de ese dominio no está documentado.
- No se publican datos de evaluación, benchmarks ni métricas de error (WER/CER) en la información disponible.
- Al ser un modelo Whisper small, su capacidad para vocabulario largo o términos fuera del dominio de recitación coránica es limitada; no se documenta un vocabulario adicional.
- Se desconoce si el modelo soporta traducción o la tarea `translate` de Whisper; la model card solo menciona `task: transcribe`.
- Licencia Apache 2.0, compatible con uso comercial, pero el usuario debe respetar la licencia del modelo base original (`deepdml/whisper-small-ar-quran-mix-norm`) y de `openai/whisper-small`.
- El repositorio registra 0 descargas y 1 like en el momento de redactar la ficha; no hay evidencia publicada de uso en producción salvo la referencia a la app Hunafa en la model card.
- No se detallan sesgos, porque el modelo no se ha evaluado por minoritería dialectales u otras variantes del árabe en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Zkshazly/hunafa-quran-small
- Modelo base: https://huggingface.co/deepdml/whisper-small-ar-quran-mix-norm
- Modelo original: https://huggingface.co/openai/whisper-small
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
