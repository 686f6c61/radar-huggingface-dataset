# threebobss/tinyasr-int4-packs

## Resumen

TinyASR int4 packs es un repositorio de artefactos de reconocimiento automático del habla (ASR) para ejecución en dispositivo, publicado por el usuario threebobss. Contiene cinco paquetes de cuantización int4 del modelo TinyASR, desarrollado por Telegram en colaboración con el proyecto dkaraush, desempaquetados tal cual a partir del repositorio oficial sin ninguna modificación adicional. Cada paquete cubre un conjunto cerrado de idiomas y pesa entre 36 y 43 MB, lo que permite transcripción offline en dispositivos con recursos muy limitados.

El modelo resuelve el problema del dictado y la transcripción en local sin depender de servicios en la nube: los ficheros se ejecutan con el motor propio de TinyASR, que requiere indicar el idioma de la grabación. El repositorio incluye además un detector de actividad de voz Silero VAD en formato ONNX de 644 KB. Su relevancia ahora radica en que demuestra una alternativa ultraligera (menos de 50 MB por pack) frente a los modelos ASR habituales en el rango de cientos de megabytes a varios gigabytes, con licencia Apache-2.0 y formato pensado para despliegue en móvil y sistemas embebidos.

No se dispone de detalles sobre la arquitectura interna del transformador, el número de parámetros ni la longitud de contexto, ya que la model card solo documenta los ficheros empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (packs `.tzf` empaquetados en formato propio de TinyASR); ONNX para el VAD Silero |
| Idiomas soportados | en, de, fr, es, pt, it, ro, nl (y, según los ficheros, también ru, uk, sv, no, da, is, af, sq) |
| Licencia | Apache-2.0 (modelos); MIT para Silero VAD |
| Formato de pesos | `.tzf` (formato propio de TinyASR) y `.onnx` (detector de voz); no se incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base: no consta si se trata de un transformador estándar, de una variante convolucional o de un híbrido, ni el número de capas, cabezas o parámetros. El paquete se publica como una cuantización int4 de TinyASR, cuyos pesos originales están disponibles en el repositorio TelegramMessenger/TinyASR y en el proyecto dkaraush/tinyasr.

Según la atribución de la model card, los datos de entrenamiento provienen principalmente de YODAS v3 de ESPnet, publicado bajo licencia CC BY 3.0. No se documenta el número de horas de audio, la composición exacta del conjunto, ni si hubo fases de RLHF o DPO. Tampoco se describe ningún mecanismo técnico específico como decodificación especulativa o atención lineal. El único componente adicional es un detector de actividad de voz Silero VAD (ONNX, licencia MIT) tomado de la release `asr-models` de sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla multilingüe con paquetes por grupo de idiomas: `en-ru-uk`, `en-es-it-pt`, `fr-de`, `nl-sv-no-da-is-af` y `ro-sq`.
- Ejecución offline en dispositivo, con paquetes de 36 a 43 MB.
- Necesita que el usuario indique el idioma de la grabación al usar el motor de TinyASR.
- Detección de actividad de voz mediante Silero VAD para segmentar audio antes o durante la transcripción.
- Transcripción orientada a dictado, según la descripción del autor.
- No hay información sobre soporte de tool calling, agentes, visión, audio de otra índole, generación de texto ni modo de razonamiento.
- No hay información sobre puntuación, formato de salida (JSON, SRT) o diarización de hablantes.

## Casos de uso

- Dictado en aplicaciones móviles: los paquetes de 36 a 43 MB permiten incluir la transcripción de voz dentro de una app sin conexión y sin enviar audio a servidores, adecuado para notas personales y campos de texto por voz.
- Aplicaciones en mercados con varios idiomas europeos: el fichero `en-es-it-pt` cubre cuatro idiomas de forma conjunta, útil para teclados por voz o buscadores que deban funcionar en español, inglés, italiano y portugués con un solo artefacto.
- Sistemas embebidos y de bajo consumo: los packs int4 y el VAD ONNX de 644 KB encajan en dispositivos con poca memoria (por ejemplo, Raspberry Pi o microcontroladores con NPU), donde no cabe un modelo ASR de cientos de megabytes.
- Segmentación previa de audio en pipelines de grabación: el detector Silero VAD permite recortar silencios y dividir largas grabaciones antes de pasarlas a TinyASR, reduciendo el consumo y las alucinaciones en tramos sin voz.
- Transcripción de reuniones o entrevistas en el propio portátil: al funcionar con el motor TinyASR y no requerir GPU, se puede ejecutar en CPU durante una llamada o reunión y guardar el texto localmente.
- Preservación de privacidad en salud o administración: al no salir el audio del dispositivo, es viable transcribir notas clínicas o documentos dictados en entornos con requisitos estrictos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Los paquetes pesan entre 36,9 y 42,8 MB en disco; un modelo int4 de ese tamaño cabe holgadamente en cualquier memoria de dispositivo, incluida RAM de gama baja.
- GPU recomendadas: no aplica a GPU de servidor; el diseño es para CPU móvil o NPU. No hay datos sobre Aceleración en A100, H100, RTX 4090 ni similares.
- Compatibilidad con GPU de consumo: por tamaño, cualquiera de los paquetes cabe en cualquier GPU de consumo, aunque no se documenta un backend de inferencia para GPU.
- Opciones de despliegue: exclusivamente el motor TinyASR (proyecto dkaraush/tinyasr). El componente VAD puede ejecutarse con runtime ONNX estándar o sherpa-onnx. No consta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR int4 packs (este) | no disponible | no disponible | 8 idiomas según tags; más por packs | Apache-2.0 | Hugging Face, `.tzf` para motor TinyASR |
| TinyASR (TelegramMessenger/TinyASR) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Whisper (variantes pequeñas, referencia general) | decenas de millones a cientos | 30 s de ventana | ~99 | MIT | Amplia, GGUF y ONNX |
| Silero VAD | ~1 MB | no aplica (VAD) | multilingüe | MIT | ONNX, sherpa-onnx |

La comparación de rendimiento con Whisper u otros sistemas ASR no puede establecerse porque no hay métricas publicadas en la información disponible. Para el componente VAD, Silero se ofrece como fichero concreto en este repositorio, sin datos comparativos de precisión.

## Limitaciones y advertencias

- El motor TinyASR exige indicar el idioma de la grabación; no se documenta detección automática de idioma.
- No hay información sobre sesgos: el entrenamiento con YODAS v3 sigue una distribución de audio de dominio abierto no especificada.
- Riesgo de alucinación: en ASR, especialmente en segmentos de silencio o ruido, pero no se publican tasas de error ni estudios de robustez.
- La cobertura de idiomas tiene carencias: no consta soporte para todos los idiomas de los tags en un único fichero; los packs agrupan idiomas específicos y el usuario debe elegir el adecuado.
- La cuantización int4 puede degradar la precisión frente al modelo original de TinyASR, pero no hay datos comparativos que cuantifiquen dicha pérdida.
- Los ficheros `.tzf` son propietarios del motor TinyASR; no se pueden cargar con vLLM, llama.cpp ni transformers directamente.
- Uso comercial: el modelo es Apache-2.0 y el VAD MIT, ambos compatibles con uso comercial, siempre que se respeten las atribuciones (mencionar TinyASR, YODAS y Silero VAD).
- En producción: no se documentan medidas, pruebas de calidad ni estado de mantenimiento del repositorio; las descargas y likes son 0, lo que indica un artefacto recién publicado y sin validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/threebobss/tinyasr-int4-packs
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Proyecto TinyASR: https://github.com/dkaraush/tinyasr
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Silero VAD: https://github.com/snakers4/silero-vad
