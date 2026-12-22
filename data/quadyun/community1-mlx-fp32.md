# Quadyun/community1-mlx-fp32

## Resumen

`Quadyun/community1-mlx-fp32` es una conversion no oficial del pipeline de diarizacion de hablantes `pyannote/speaker-diarization-community-1` al formato MLX (Apple Silicon) en precision FP32. El modelo original lo desarrolla pyannote (CNRS / pyannoteAI) y combina un modelo de segmentacion PyanNet, un extractor de embeddings de hablante WeSpeaker ResNet34 y un modelo PLDA de BUT Speech@FIT para agrupar segmentos por hablante.

El objetivo de esta conversion es permitir que una aplicacion macOS nativa escrita en Swift/MLX cargue los pesos sin depender de `pyannote.audio` ni de Python. No se trata de un modelo de lenguaje ni de un pipeline de `pyannote.audio`: los ficheros estan reorganizados (convoluciones en channels-last, BatchNorm congelado plegado en las convoluciones, filtros SincNet precalculados, suma de sesgos de las LSTM) y se acompanan de un `model.json` con parametros del pipeline y checksums.

Es relevante para desarrolladores que quieran ejecutar diarizacion de hablantes en local sobre Apple Silicon con un runtime nativo y sin dependencias Python, siempre teniendo en cuenta que es una conversion no revisada ni respaldada por los autores originales y que no se ha validado su precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion: PyanNet (segmentacion) + WeSpeaker ResNet34 (embeddings de hablante) + PLDA (agrupamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | FP32 unicamente (sin cuantizacion) |
| Idiomas soportados | no disponible (independiente del idioma en teoria, no declarado) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (MLX) + `model.json` |

## Arquitectura y entrenamiento

La conversion reproduce el pipeline Community-1 de pyannote: un modelo de segmentacion PyanNet que detecta regiones de voz y cambios de hablante, un extractor de embeddings WeSpeaker ResNet34 (`wespeaker-voxceleb-resnet34-LM`) que genera x-vectors por segmento, y un modelo PLDA (VBx, BUT Speech@FIT) que agrupa los segmentos en hablantes. Los pesos se exportan en FP32 a `segmentation.safetensors`, `embedding.safetensors` y `plda.safetensors`.

Las modificaciones respecto al original son de formato y no de entrenamiento: filtros SincNet precalculados, convoluciones en channels-last, BatchNorm congelado plegado en las convoluciones, suma de los dos vectores de sesgo de las LSTM y descomposicion propia (eigen-decomposition) del PLDA aplicada en tiempo de carga. Los pesos no se reentrenaron ni se cuantizaron. La model card indica explicitamente que no se hace ninguna afirmacion de precision sobre esta conversion.

## Capacidades

- Diarizacion de hablantes: identifica quien habla y cuando en una grabacion de audio.
- Segmentacion de voz y deteccion de cambios de hablante mediante PyanNet.
- Extraccion de embeddings de hablante (x-vectors) con WeSpeaker ResNet34.
- Agrupamiento de segmentos por hablante mediante PLDA/VBx.
- Ejecucion nativa en Apple Silicon a traves de MLX (integrada en una app Swift).
- Sin soporte de texto, codigo, vision, tool calling ni agentes: no es un modelo generativo.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablante: se ejecuta la diarizacion sobre el audio y se alinean los segmentos con la salida de un ASR para atribuir cada frase a su interlocutor.
- Actas y resumenes de reuniones en local: al ejecutarse en Apple Silicon sin Python, encaja en aplicaciones de escritorio que procesan audio confidencial sin enviarlo a la nube.
- Analisis de entrevistas y podcasts: separa intervenciones de entrevistador y entrevistados para facilitar la edicion y el analisis posterior.
- Grabaciones de atencion al cliente: permite medir tiempos de habla por agente y cliente en llamadas grabadas.
- Investigacion en linguistica o ciencias sociales: cuantificacion de turnos de palabra y solapamientos en corpus de audio.
- Integracion en pipelines de accesibilidad: subtitulado en directo con identificacion de quien habla en apps de macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se hace ninguna afirmacion de precision para esta conversion.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible (el repo ocupa 0.0 GB segun Hugging Face, lo que sugiere pesos ligeros, pero no se especifica el tamano exacto).
- GPU recomendadas: Apple Silicon con soporte MLX (serie M). No aplica a GPU NVIDIA/AMD en este formato.
- Cabe en equipos consumer: si, al estar disenado para macOS con MLX en FP32.
- Opciones de despliegue: MLX (runtime nativo de Apple) y la app Swift propietaria del autor; no es compatible con vLLM, llama.cpp, Ollama ni TGI, y no carga con `Pipeline.from_pretrained` de `pyannote.audio`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Quadyun/community1-mlx-fp32` | Diarizacion (conversion MLX) | safetensors MLX | CC-BY-4.0 | Hugging Face, no oficial |
| `pyannote/speaker-diarization-community-1` | Diarizacion original | pyannote.audio | CC-BY-4.0 | Hugging Face, oficial |
| `pyannote/speaker-diarization-3.1` | Diarizacion | pyannote.audio | no disponible | Hugging Face, oficial |

La diferencia clave es el runtime: la conversion MLX solo funciona en Apple Silicon con una implementacion Swift/MLX propia, mientras que los modelos oficiales de pyannote requieren `pyannote.audio` en Python. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Conversion no oficial: no ha sido revisada, respaldada ni publicada por pyannoteAI, CNRS, WeSpeaker ni BUT Speech@FIT.
- No es un pipeline de `pyannote.audio`: no carga con `Pipeline.from_pretrained` y solo es utilizable por la app Swift/MLX del autor.
- Sin validacion de precision: no se aportan metricas de DER ni comparativas con el modelo original.
- Solo FP32: sin cuantizacion, por lo que el consumo de memoria es mayor que en versiones reducidas.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribucion a los autores originales (Plaquet & Bredin, Wang et al., Landini et al.).
- Dependencia de ecosistema: limitado a macOS/Apple Silicon con MLX; no hay soporte para otras plataformas.
- Riesgo de errores en la conversion: los cambios de formato (channels-last, plegado de BatchNorm, eigen-decomposition del PLDA) podrian introducir diferencias numericas frente al original, no cuantificadas.
- Sesgos y alucinacion: no aplica como modelo generativo, pero la diarizacion puede fallar en audio con solapamientos, ruido o numero elevado de hablantes; no se documentan limites concretos.

## Enlaces

- Hugging Face: https://huggingface.co/Quadyun/community1-mlx-fp32
- Modelo original: https://huggingface.co/pyannote/speaker-diarization-community-1
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia pyannote (Plaquet & Bredin, Interspeech 2023): no disponible como enlace directo en la informacion
- Referencia WeSpeaker (Wang et al., ICASSP 2023): no disponible como enlace directo en la informacion
- Referencia VBx (Landini et al., Computer Speech & Language 2022): no disponible como enlace directo en la informacion
