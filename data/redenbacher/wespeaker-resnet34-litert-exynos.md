# redenbacher/wespeaker-resnet34-litert-exynos

## Resumen

`redenbacher/wespeaker-resnet34-litert-exynos` es una conversión del modelo de extracción de embeddings de voz (speaker embedding) `pyannote/wespeaker-voxceleb-resnet34-LM`, compilada de forma anticipada (AOT) para las NPU de Samsung Exynos mediante LiteRT. El modelo original emplea una arquitectura ResNet34 entrenada con la librería WeSpeaker sobre VoxCeleb para producir vectores de 256 dimensiones que identifican la identidad del hablante a partir de un espectrograma fbank de 80 bandas y 500 frames.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tuning, sino un artefacto de despliegue para ejecutar inferencia de speaker embedding en hardware móvil con NPU, sin depender de CPU o GPU. El autor indica que los pesos se mantienen en float16 pero se reempaquetaron como float32 y se eliminaron las operaciones `DEQUANTIZE` para evitar un fallo del compilador de Samsung. Se trata, por tanto, de un modelo de nicho orientado a integradores que necesiten diarización o verificación de hablante en dispositivos Galaxy con Exynos 2500 o 2600.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 (red convolucional residual para speaker embedding, base WeSpeaker) |
| Parametros totales | no disponible (37 tensores de pesos segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de `[1, 500, 80]` (fbank) |
| Tipos de cuantizacion | float16 en pesos, reempaquetados a float32 para compilacion NPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), compilado AOT para NPU Samsung |

## Arquitectura y entrenamiento

El modelo base es `pyannote/wespeaker-voxceleb-resnet34-LM`, un extractor de embeddings de hablante basado en ResNet34 y entrenado dentro del proyecto WeSpeaker sobre el corpus VoxCeleb. La entrada es un tensor `[1, 500, 80]` de características fbank y la salida es un vector de 256 números que representa la identidad del hablante. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de audio, composición del dataset ni si hubo etapas de fine-tuning adicionales.

La innovación técnica de esta variante no está en el entrenamiento sino en el proceso de compilación: el autor tomó `wespeaker_emb_fp16.tflite` de `litert-community/Speaker-Diarization-LiteRT` (revisión `e42b3797b1f517063b05b84997926d27bede7628`), reempaquetó los 37 tensores de pesos de float16 a float32 y eliminó las operaciones `DEQUANTIZE` que hacían fallar al compilador de Samsung. El resultado se compiló con el plugin de Samsung de LiteRT 2.4.1 y Exynos AI LiteCore 1.3.0 como un único bloque NPU con las 71 operaciones en la NPU. En PC, el resultado es idéntico al original con entradas pseudoaleatorias, ya que todo float16 es exactamente representable en float32. La ejecución en dispositivo usa `CompiledModel` de LiteRT a través de la librería de despacho de Samsung, que invoca `libenn_public_api_cpp.so`.

## Capacidades

- Extracción de embeddings de hablante (speaker embedding) de 256 dimensiones a partir de audio.
- Clasificación de audio orientada a identidad de hablante (pipeline `audio-classification`).
- Verificación e identificación de hablante mediante comparación de embeddings (similitud coseno).
- Base para diarización de hablantes cuando se combina con un modelo de segmentación.
- Ejecución en NPU de Samsung Exynos 2500 y Exynos 2600.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües de lenguaje; es un modelo puramente de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Verificación de hablante en el dispositivo: el modelo produce un embedding de 256 dimensiones que puede compararse por similitud coseno contra un embedding de referencia almacenado localmente, permitiendo autenticación biométrica de voz sin enviar audio a la nube.
- Diarización de reuniones en móvil: combinado con un segmentador de voz, los embeddings permiten agrupar segmentos por hablante en grabaciones de reuniones o notas de voz procesadas íntegramente en el terminal.
- Transcripción atribuida por hablante: en pipelines de ASR local, los embeddings permiten etiquetar cada fragmento transcrito con el hablante correspondiente, útil en entrevistas y actas.
- Indexación y búsqueda de archivos de audio personales: generando un embedding por segmento, se puede construir un índice local que permita buscar "todo lo que dijo esta persona" sin salir del dispositivo.
- Detección de cambios de hablante en llamadas: en aplicaciones de grabación de llamadas o atención telefónica, el modelo puede señalar cuándo cambia el interlocutor para separar canales lógicos.
- Control de acceso en aplicaciones de banca o salud: como segundo factor biométrico local, aprovechando la NPU para mantener la latencia baja (6-7 ms por ejecución según la prueba del autor) y evitar el coste energético de la CPU.
- Anonimización selectiva de audio: identificando al hablante antes de aplicar transformaciones de voz o eliminar segmentos concretos en flujos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba parcial en un Galaxy Z Flip7 con entrada pseudoaleatoria: carga en 124 ms, ejecución de 6-7 ms, tres ejecuciones con salidas idénticas y similitud coseno de 0,999999 frente al modelo original en PC. No se ha verificado con audio real ni se ha ejecutado el fichero de Exynos 2600 en un teléfono.

## Requisitos de hardware

- Hardware objetivo: NPU de Samsung Exynos 2500 (fichero `wespeaker_emb_fp16_Samsung_E9955.tflite`) y Exynos 2600 (fichero `wespeaker_emb_fp16_Samsung_E9965.tflite`).
- No está pensado para GPU de escritorio ni para CUDA; el formato `.tflite` compilado AOT es específico de la NPU Samsung.
- VRAM estimada: no disponible; el modelo ocupa un espacio reducido en el repositorio (0.0 GB reportado) y está diseñado para memoria de dispositivo móvil.
- Cabe en hardware de consumo, pero únicamente en teléfonos con las NPU indicadas; no hay soporte documentado para RTX, A100, H100 ni otras GPU.
- Opciones de despliegue: LiteRT `CompiledModel` con la librería de despacho de Samsung (`libenn_public_api_cpp.so`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6-7 ms por ejecución en Exynos 2500 según la prueba del autor; carga de 124 ms. No hay datos de throughput para Exynos 2600.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| `redenbacher/wespeaker-resnet34-litert-exynos` | ResNet34, LiteRT AOT para NPU Exynos | fbank [1,500,80] / embedding 256 | CC BY 4.0 | Hugging Face, específico Exynos 2500/2600 |
| `pyannote/wespeaker-voxceleb-resnet34-LM` | ResNet34 (modelo base original) | fbank / embedding 256 | CC BY 4.0 | Hugging Face, ejecución en CPU/GPU |
| `litert-community/Speaker-Diarization-LiteRT` | Pipeline de diarización LiteRT con `wespeaker_emb_fp16.tflite` | fbank / embedding 256 | no disponible | Hugging Face, LiteRT genérico |
| WeSpeaker (repo `wenet-e2e/wespeaker`) | Implementación de referencia (varias arquitecturas) | audio / embedding | Apache 2.0 (repo) | GitHub |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks que permitan contrastar el rendimiento frente a otros extractores de hablante como ECAPA-TDNN o x-vector.

## Limitaciones y advertencias

- El modelo solo se ha probado parcialmente: la prueba en Exynos 2500 se hizo con entrada pseudoaleatoria y no con audio real; el fichero de Exynos 2600 no se ha ejecutado en un teléfono.
- El compilador de Samsung puede producir resultados incorrectos sin emitir errores, por lo que el autor recomienda comparar los embeddings con los del fichero original antes de confiar en ellos en producción.
- El proceso de compilación usó un plugin de Samsung "con cambios" y una versión concreta de LiteRT (2.4.1) y LiteCore (1.3.0); cambios de versión pueden alterar el comportamiento.
- No hay información sobre sesgos, tasas de error con audio real, ni rendimiento en condiciones de ruido, acento o idioma.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el modelo base y la conversión tienen autores distintos (pyannote, litert-community y redenbacher) que deben acreditarse.
- El modelo no es un clasificador de hablantes cerrado: produce embeddings que requieren un paso posterior de comparación o agrupamiento; no devuelve etiquetas de identidad por sí solo.
- El repositorio reporta 0 descargas y 0 likes, y no hay documentación de soporte ni issues; el mantenimiento no está garantizado.
- La entrada es de tamaño fijo `[1, 500, 80]`; audios más largos deben segmentarse externamente.

## Enlaces

- Hugging Face: https://huggingface.co/redenbacher/wespeaker-resnet34-litert-exynos
- Modelo base: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
- Pipeline LiteRT de referencia: https://huggingface.co/litert-community/Speaker-Diarization-LiteRT
- Repositorio WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
