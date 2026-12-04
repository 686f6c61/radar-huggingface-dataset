# ruisv/rcdl-moonshine

## Resumen

rcdl-moonshine es una compilación del modelo de reconocimiento automático del habla Moonshine v2 streaming small de moonshine-ai, empaquetada por el autor ruisv en formato `.rnpu` para ejecutarse sobre la NPU del SoC Rockchip RK3588 y RK3588S. No se trata de un modelo entrenado desde cero, sino de una conversión a fp16 de los grafos de inferencia del modelo original, realizada con el compilador propio de RCDL (librería C++17/Python para visión y voz en placas Rockchip) a partir de una exportación ONNX generada con la clase `MoonshineStreaming` de transformers.

El modelo resuelve transcripción de voz a texto en inglés sobre hardware de borde de bajo consumo, sin necesidad de PyTorch, ONNX Runtime, librknnrt ni rknn-toolkit2. Se distribuye como dos grafos `.rnpu` (un encoder que procesa ventanas de 10 segundos y un decodificador que ejecuta un paso por token con caché de autoatención de 128 tokens en CPU) más un fichero JSON con el vocabulario SentencePiece.

Es relevante para quienes despliegan ASR en placas RK3588 porque ofrece latencias medidas de 759-818 ms para una frase de 5,9 segundos de LibriSpeech, con transcripciones idénticas al modelo float, y una licencia MIT que permite redistribución y uso comercial de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine v2 streaming small), compilado a grafos fp16 para NPU Rockchip |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 10 s (160 000 muestras a 16 kHz); máximo 128 tokens de salida por ventana; hasta 6,5 tokens por segundo de audio |
| Tipos de cuantización | fp16 (única precisión publicada) |
| Idiomas soportados | inglés (en) únicamente |
| Licencia | MIT (pesos Moonshine v2 streaming small); RCDL es Apache-2.0 |
| Formato de pesos | `.rnpu` (dos grafos: encoder y decoder step) más `moonshine_s_tokens.json` con el vocabulario |

## Arquitectura y entrenamiento

El modelo subyacente es Moonshine v2 streaming small de moonshine-ai, un transformer encoder-decoder orientado a ASR en streaming. En esta compilación, el encoder consume directamente muestras PCM crudas de 16 kHz con forma `[1, 160000]` (ventana de 10 s con relleno de ceros) y produce las claves y valores de cross-attention de todas las capas del decodificador con forma `[10, 8, 500, 64]`. El decodificador ejecuta un paso por token en modo greedy desde `<s>` hasta `</s>`, manteniendo en CPU entre pasos las claves y valores de los tokens ya generados, con una caché de autoatención de 128 tokens. La salida del paso es un vector de logits `[1, 32768]` y las nuevas claves y valores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable es el propio pipeline de compilación: RCDL genera los grafos ONNX con `scripts/moonshine_export.py`, los compila a `.rnpu` con sus flags registrados en `scripts/fetch_models.sh`, y el runtime ejecuta los grafos conduciendo directamente el driver de kernel rknpu de la placa, sin librknnrt ni rknn-toolkit2. El enmascaramiento de cross-attention oculta el relleno de ceros al decodificador cuando el clip es más corto que la ventana.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio PCM mono a 16 kHz (float en [-1, 1] o int16), sin front-end de características.
- Salida de texto con mayúsculas y puntuación, redactada tal como la produce el modelo float.
- Procesamiento por ventanas de 10 segundos con segmentación automática de grabaciones largas mediante `rcdl.quiet_cut` (corte en los 20 ms más silenciosos de los últimos 2 s de cada ventana).
- Integración con VAD externo (`rcdl-silero-vad`) para segmentar mejor el audio antes de transcribir.
- Modo de decodificación alternativo `asr.decode_window(pcm)` que devuelve los ids de token de una ventana en lugar de texto.
- Ejecución sobre NPU Rockchip RK3588/RK3588S con un solo núcleo NPU.
- No soporta tool calling, function calling, agentes, visión, audio de entrada distinto de voz, ni otros idiomas.

## Casos de uso

- Transcripción de voz en dispositivos de borde: el modelo cabe en una placa RK3588 y transcribe una frase de 5,9 s en 759-818 ms, lo que permite dictado o subtitulado local sin enviar audio a la nube.
- Asistentes de voz embebidos: al ejecutarse sobre la NPU con el runtime de RCDL y sin dependencias de PyTorch, se puede integrar en un pipeline de captura de micrófono, VAD (`rcdl-silero-vad`) y transcripción por segmentos.
- Subtitulado de reuniones o notas de voz en inglés: la segmentación por ventanas de 10 s con `quiet_cut` permite procesar grabaciones largas de forma incremental y con memoria acotada.
- Automatización de transcripción en kioscos o paneles industriales con RK3588: la licencia MIT de los pesos permite redistribuir el modelo dentro de un producto comercial sin obligaciones de copyleft.
- Evaluación y benchmarking de ASR en hardware de borde: sirve como referencia reproducible (latencia por ventana y por token, WER sobre LibriSpeech) para comparar implementaciones NPU frente a CPU/GPU.
- Procesamiento por lotes de audio en flotas de placas Rockchip: al no requerir GPU ni stack CUDA, se puede desplegar el mismo binario `.rnpu` en muchos dispositivos de bajo coste.
- Verificación de pipelines de exportación ONNX a NPU: el par de grafos y el vocabulario JSON permiten validar que una conversión reproduce exactamente las transcripciones del modelo float.

## Benchmarks y rendimiento

| Métrica | RK3588S | RK3588 |
|---|---|---|
| Frase de 5,9 s de LibriSpeech a texto | 818 ms | 759 ms |
| Palabras erróneas frente a la transcripción de LibriSpeech | 0 de 17 | 0 de 17 |
| Palabras erróneas sobre voz inglesa de `rcdl-kokoro` | 0 de 12 | 0 de 12 |
| Tiempo del encoder por ventana de 10 s | no disponible | 357 ms |
| Tiempo por token en el decodificador | no disponible | 17,5 ms |

Condiciones de medida: paquetes conda de RCDL 0.3.0, runtime NPU propio de RCDL, un núcleo NPU, driver NPU 0.9.8, kernel BSP 6.1.118 en RK3588S y 6.1.141 en RK3588, gobernador de CPU en `performance` y proceso fijado a los cuatro núcleos A76. Bajo el gobernador por defecto `schedutil`, las tareas que alternan NPU y CPU midieron hasta unas cuatro veces más lentas con los mismos resultados. Sobre LibriSpeech y los clips de prueba en inglés de SenseVoice, las builds NPU reproducen las transcripciones del modelo float carácter a carácter.

## Requisitos de hardware

- SoC objetivo: Rockchip RK3588 o RK3588S con NPU (un núcleo NPU es suficiente).
- Memoria: el repositorio ocupa 0,5 GB; los grafos pesan 131,4 MB (encoder) y 310,5 MB (decoder step) más 0,3 MB de vocabulario.
- No cabe en GPU de consumo convencional porque el formato `.rnpu` es específico de la NPU Rockchip; no se distribuyen pesos en safetensors ni GGUF en este repositorio.
- Software: RCDL 0.3.1 o superior, instalable vía conda desde `https://mirrors.ruis.ai/conda` con `conda-forge`; plataforma linux-aarch64.
- No requiere PyTorch, ONNX Runtime, librknnrt ni rknn-toolkit2.
- Latencia medida: 759-818 ms por frase de 5,9 s; en RK3588, 357 ms por ventana de encoder y 17,5 ms por token, de modo que el tiempo total crece con la longitud del texto generado.
- Throughput: no disponible más allá de las latencias por ventana y por token.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / ventana | Licencia | Despliegue |
|---|---|---|---|---|---|
| rcdl-moonshine (este) | ASR encoder-decoder compilado a NPU | inglés | ventana de 10 s, 128 tokens por ventana | MIT | NPU RK3588/RK3588S vía RCDL |
| Moonshine v2 streaming small (upstream) | ASR encoder-decoder | inglés | ventana de streaming | MIT | PyTorch/transformers, CPU/GPU |
| Whisper small | ASR encoder-decoder | multilingüe | ventana de 30 s | MIT | CPU/GPU, múltiples runtimes |
| SenseVoice | ASR | multilingüe | no disponible | no disponible | CPU/GPU |

La comparación directa con Whisper small y SenseVoice en parámetros y WER no está disponible en la información proporcionada. La diferencia principal de este modelo frente al upstream es el formato de despliegue (`.rnpu` para NPU Rockchip) y la ausencia de dependencias del stack de PyTorch.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas, y los modelos no ingleses de Moonshine tienen otra licencia y no están incluidos.
- Entrada estrictamente mono a 16 kHz; no hay resampler incorporado, por lo que el audio debe llegar ya en ese formato.
- Ventana fija de 10 s: las grabaciones más largas se cortan en ventanas y se transcriben por separado, con riesgo de perder contexto entre segmentos si el corte no cae en silencio.
- Límite de 128 tokens por ventana y de 6,5 tokens por segundo de audio, lo que acota la longitud de transcripción posible.
- El texto puede variar en formato: con silencio alrededor de una frase puede escribir "Mr." donde en otro contexto escribiría "Mister".
- Riesgo de alucinación inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no vistos en entrenamiento; no se han publicado datos de sesgos en la información disponible.
- Dependencia de la versión de RCDL (0.3.1 o superior) y del driver NPU de la placa; bajo el gobernador `schedutil` el rendimiento puede degradarse hasta cuatro veces.
- La licencia MIT cubre los pesos y ficheros de este repositorio; RCDL se distribuye aparte bajo Apache-2.0 y no está cubierto por esos términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-moonshine
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-small
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU propio: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Script de exportación: https://github.com/ruisv/rcdl/blob/main/scripts/moonshine_export.py
- Flags de compilación: https://github.com/ruisv/rcdl/blob/main/scripts/fetch_models.sh
- Contrato de entrada de modelos: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- VAD complementario: https://huggingface.co/ruisv/rcdl-silero-vad
- Modelo TTS complementario: https://huggingface.co/ruisv/rcdl-kokoro
