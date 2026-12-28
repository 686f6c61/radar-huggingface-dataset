# ttv20/zipformer2-he-personal-v7

## Resumen

Zipformer2 66M v7 es un modelo de reconocimiento automático del habla (ASR) en hebreo y hebreo con inserciones en inglés, publicado por el usuario ttv20 como un fine-tune de `ivrit-ai/zipformer2-66m-streaming-he`. El proyecto incluye cinco exportaciones ONNX cuantizadas en INT8 orientadas a casos de uso distintos: transcripción general, dictado, mensajes de voz y conversaciones grabadas, y streaming en tiempo real con texto parcial y final.

La relevancia práctica del modelo está en su formato de despliegue: las exportaciones se ejecutan con sherpa-onnx, incluyen tokenizer, Silero VAD, scripts de inferencia y checksums, y están empaquetadas en archivos ZIP de descarga directa. Además se ofrecen dos archivos ZFP1 compactos de unos 29 MB para una aplicación web propia.

Se trata de un modelo de 66 millones de parámetros, por lo que está pensado para inferencia local en CPU o GPU modesta, no para servidores de gran escala. La evaluación publicada son puntuaciones locales del autor sobre exportaciones ONNX concretas y no entradas oficiales de leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transformer streaming para ASR), exportado a ONNX |
| Parametros totales | 66M (según el modelo base `ivrit-ai/zipformer2-66m-streaming-he`); el detalle exacto no está desglosado en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; en streaming usa chunk 64 y left context 512 |
| Tipos de cuantizacion | INT8 (exportaciones ONNX) y cuantizaciones propias de los archivos ZFP1 |
| Idiomas soportados | he (hebreo), en (inglés) |
| Licencia | Otra: `zipformer-v7-source-notices` (archivo LICENSE.md) |
| Formato de pesos | ONNX, ZFP1 (Rattle) y archivos ZIP con paquetes de ejecución |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer2, una arquitectura de codificador ASR de tipo transformer optimizada para inferencia en streaming y con atención por chunks. El modelo base es `ivrit-ai/zipformer2-66m-streaming-he`, de aproximadamente 66 millones de parámetros, y este repositorio contiene un fine-tune del mismo realizado por ttv20. La model card no detalla el corpus de entrenamiento, los tokens vistos ni si hubo etapas de ajuste con datos personales.

Sí se describe el pipeline de inferencia: las exportaciones ONNX en INT8 se ejecutan con sherpa-onnx, incorporan Silero VAD para segmentación y admiten decodificación con distintos valores de beam (4 en los modelos general/equilibrado y 16 en los modelos de dictado, mensajes y streaming). Para streaming, el modelo consume audio PCM a 16 kHz y produce transcripciones parciales que se sustituyen entre sí hasta la transcripción final.

Una peculiaridad documentada del modo streaming es el relleno final: tras el último fragmento de habla hay que alimentar una sola vez 25.600 muestras de silencio a 16 kHz (1,6 s) antes de llamar a `input_finished()` y vaciar el decodificador, sin añadir silencio tras cada chunk. Los scripts de la variante Live ya añaden este silencio automáticamente.

## Capacidades

- Reconocimiento automático del habla en hebreo, con reconocimiento de expresiones en inglés.
- Transcripción offline sobre archivos WAV o FLAC cortos (se recomienda dividir archivos largos en pausas naturales).
- Transcripción en streaming con texto parcial y final, mediante la variante Soup Live.
- Segmentación de voz con Silero VAD incluida en los paquetes.
- Salida en texto plano y en JSON (opción `--json`) para integrar en pipelines.
- Exportaciones especializadas: general (mejor WER público medio), equilibrada (más peso en el codificador adaptado), para dictado, para mensajes de voz y conversaciones, y para streaming.
- Ejecución local sin dependencia de API, sobre CPU o GPU modesta mediante sherpa-onnx.
- Aplicación web de demostración disponible en adva.ttv20.com y archivos ZFP1 para integrarla.
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni agentes.

## Casos de uso

- Dictado por teclado en aplicaciones de escritorio o móvil: la variante Dictation usa beam 16 y está optimizada para grabaciones cortas, con un WER del 8,21% en eval-d1.
- Transcripción automática de notas de voz de mensajería (WhatsApp, Telegram): la variante Soup está pensada para mensajes de voz y conversaciones grabadas, con beam 16 y 0,5 s de relleno final.
- Subtitulado o transcripción en directo de reuniones y clases en hebreo: la variante Soup Live produce texto parcial y final con chunk 64 y contexto izquierdo de 512, aunque su WER es el más alto del conjunto (por ejemplo, 8,50% en SASpeech frente al 6,13% de la general).
- Procesado por lotes de archivos de audio largos en un servidor modesto: la variante General 20/90 con beam 4 y 0,5 s de relleno da el mejor WER público medio entre las exportaciones v7, y puede ejecutarse en sherpa-onnx sin GPU potente.
- Integración en aplicaciones web: los archivos ZFP1 de unos 29 MB con el runtime `zipformer-rattle` permiten ejecutar inferencia en el navegador o en un entorno local ligero, como se usa en adva.ttv20.com.
- Preprocesado de grabaciones para análisis posteriores (búsqueda, resumen, minería de contenido) en un corpus mayoritariamente hebreo con algunos términos en inglés.

## Benchmarks y rendimiento

Las puntuaciones publicadas son WER normalizado local sobre las exportaciones ONNX (instantánea eval-v1-v7p), calculado siguiendo el código de evaluación de ivrit.ai y sin corrección ortográfica adicional. La media pública pondera por igual los seis conjuntos.

| Dataset | Clips | 20/90 | 35/90 | Soup | Dictation | Live | Zipformer original | Whisper Large v3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| eval-d1 | 17 | 5,08% | 5,27% | 8,97% | 8,21% | 9,53% | 5,32% | 5,01% |
| Public WhatsApp | 54 | 8,35% | 9,03% | 13,40% | 12,40% | 13,70% | 8,82% | 7,19% |
| SASpeech | 2986 | 6,13% | 6,16% | 7,97% | 7,44% | 8,50% | 6,45% | 6,19% |
| Kan | 2000 | 11,82% | 12,59% | 15,60% | 14,62% | 17,07% | 11,83% | 8,06% |
| Common Voice 17 | 260 | 15,80% | 16,06% | 17,61% | 16,86% | 21,06% | 17,66% | 14,84% |
| FLEURS | 792 | 21,88% | 22,19% | 25,35% | 23,96% | 27,27% | 23,44% | 17,56% |

La model card menciona además una métrica propia, EMER (estimated meaning error rate), definida como el peso en palabras de los tramos considerados de cambio de contenido dividido por palabras de referencia normalizadas por estilo. No se han publicado cifras concretas de EMER en la información disponible, y el propio autor advierte de que parte de las referencias son automáticas y de que la métrica no tiene validación humana independiente.

Los datos anteriores corresponden a las exportaciones ONNX; el autor indica explícitamente que los archivos ZFP1 tienen otra cuantización y ajustes de decodificación y que estas puntuaciones no deben atribuírseles.

## Requisitos de hardware

- Modelo de 66M parámetros en INT8: aproximadamente 70–90 MB de pesos, más overhead del runtime y del VAD Silero; el repositorio completo ocupa 0,4 GB.
- Cabe holgadamente en CPU de portátil; para streaming en tiempo real es habitual que un núcleo moderno sea suficiente, aunque no hay cifras de latencia o throughput publicadas.
- En GPU, cualquier tarjeta con más de 1 GB de VRAM podría alojarlo (RTX 3060, RTX 4090, A100, H100); no se publican cifras específicas de rendimiento por GPU.
- Los archivos ZFP1 compactos (unos 29 MB cada uno) reducen aún más el espacio en disco y están pensados para la aplicación web con el runtime `zipformer-rattle`.
- Despliegue recomendado: sherpa-onnx (los paquetes incluyen scripts y `requirements.txt`) o el runtime Rattle para los archivos ZFP1 (`zfr-x86` y `zfr-x86` en variante Live con `--live`).
- No se publican cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER medio publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zipformer2 66M v7 General 20/90 | 66M | Chunk 64 / left 512 en Live | Mejor media pública entre las exportaciones v7 (ver tabla) | `zipformer-v7-source-notices` | ONNX/ZIP y ZFP1 en Hugging Face |
| Zipformer2 66M base | 66M | Streaming | Ligeramente peor que el fine-tune v7 en eval-d1, SASpeech, Kan, Common Voice y FLEURS | La del modelo base | Hugging Face `ivrit-ai/zipformer2-66m-streaming-he` |
| Whisper Large v3 | No disponible (modelo grande) | Offline, 30 s por ventana | Mejor que las exportaciones v7 en todos los conjuntos mostrados (por ejemplo 5,01% en eval-d1, 8,06% en Kan) | Licencia de Whisper Large v3 | OpenAI y Hugging Face |

No hay más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia `zipformer-v7-source-notices` es "other" y remite a LICENSE.md; conviene revisarla antes de cualquier uso comercial, ya que las condiciones no están resumidas en la model card.
- Los paquetes ZIP incluyen avisos y checksums propios; el autor pide que se respeten junto con la licencia base.
- Los resultados son locales del autor sobre una instantánea de evaluación propia (eval-v1-v7p), no son entradas oficiales de leaderboard y no están validados de forma independiente.
- La métrica EMER tiene referencias parcialmente automáticas y carece de validación humana; puede pasar por alto errores o contar referencias incorrectas como errores.
- Los archivos ZFP1 no comparten los WER publicados para los ONNX: tienen otra cuantización y decodificación y no deben asumir los mismos números.
- En streaming es obligatorio alimentar 1,6 s de silencio (25.600 muestras a 16 kHz) una sola vez al final y llamar a `input_finished()`, sin añadir silencio entre chunks; omitirlo incrementa la fragmentación de las últimas palabras.
- Los archivos largos deben dividirse en pausas naturales para uso offline.
- Rendimiento notablemente peor en Common Voice 17 y FLEURS (15,80% y 21,88% en la variante general) frente a datasets como SASpeech (6,13%), lo que sugiere mayor sensibilidad a dominios y acentos alejados de los datos de ajuste.
- El modelo solo cubre hebreo con inserciones en inglés; no se documentan otros idiomas ni comportamientos fuera de ese ámbito.
- Riesgo de alucinación en pasajes ininteligibles o silencios: no se documenta un mecanismo específico para mitigarlo, más allá de la normalización de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v7
- Licencia (LICENSE.md): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/LICENSE.md
- General 20/90 (ZIP): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-e20d90-b4.zip?download=true
- Balanced 35/90 (ZIP): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-e35d90-b4.zip?download=true
- Soup (ZIP): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-soup-adaptive-b16.zip?download=true
- Dictation (ZIP): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-dictation-adaptive-b16.zip?download=true
- Soup Live (ZIP): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-soup-live-adaptive-b16.zip?download=true
- Rattle General (ZFP1): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/rattle/v7-general.zfp?download=true
- Rattle Personal (ZFP1): https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/rattle/v7-personal.zfp?download=true
- Manifiesto Rattle: https://huggingface.co/ttv20/zipformer2-he-personal-v7/blob/main/rattle/manifest.json
- Runtime zipformer-rattle: https://github.com/ttv20/zipformer-rattle
- Código de evaluación de ivrit.ai: https://github.com/ivrit-ai/asr-training/blob/master/evaluate_model.py
- Demo web (Adva): https://adva.ttv20.com/
- Modelo base: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
