# TelegramMessenger/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingües desarrollada por TelegramMessenger y publicada en el repositorio `TelegramMessenger/TinyASR` de Hugging Face. El proyecto combina una biblioteca de inferencia escrita en Rust con modelos Zipformer/Zapformer cuantizados a INT4, junto con checkpoints en float32 para reentrenamiento y ajuste fino. Su objetivo es ofrecer precisión competitiva en 75 idiomas con un tamaño de descarga muy reducido (aproximadamente 30–38 MiB comprimidos por modelo) y un consumo de memoria en torno a 100 MiB en RAM, lo que permite ejecución en dispositivos móviles, escritorio y navegador mediante WebAssembly.

La propuesta resulta relevante porque traslada un ASR multilingüe de calidad a entornos con recursos limitados, con inferencia en streaming y una segunda pasada de mayor precisión sobre audio completo. El paquete incluye componentes auxiliares: detección de actividad de voz con Silero VAD, identificación del idioma hablado (`tinylid`, 78 idiomas, basada en el encoder de Whisper-tiny en 4 bits, unos 4 MiB) y segmentación de párrafos (`tinypar`, 700 KB). La licencia es Apache 2.0 y el repositorio ocupa 11,4 GB, aunque los modelos de ejecución individuales son mucho más pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (red neuronal para ASR en streaming) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio en streaming; segunda pasada sobre contexto completo) |
| Tipos de cuantizacion | INT4 (modelos de ejecución `*.tzf.gz`); checkpoints float32 en safetensors |
| Idiomas soportados | 75 idiomas y variantes de escritura (entre ellos es, en, fr, de, pt, ru, zh, ar, hi, ja, ko, yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) y `.tzf.gz` (runtime cuantizado INT4) |
| Tamano por modelo | ~30–38 MiB comprimido (gzip); ~100 MiB en RAM |
| Libreria | tinyasr (Rust, con C API y WebAssembly) |
| Pipeline | automatic-speech-recognition |
| Componentes auxiliares | `tinylid` (LID, 78 idiomas, ~4 MiB), `tinypar` (segmentación de párrafos, ~700 KB), `silero_vad.onnx.gz` |

## Arquitectura y entrenamiento

Los modelos principales son variantes de Zipformer/Zapformer, una familia de arquitecturas de codificador para reconocimiento del habla orientada a streaming con atención eficiente y bloques con estructura tipo transformer apilada. El repositorio incluye 40 modelos: 30 checkpoints originales de entrenamiento/maestro (`model.safetensors`) y 10 checkpoints de ejecución desquantizados (`model.dequantized.safetensors`), todos ellos en float32 dentro de `checkpoints/float32/`, junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados.

El flujo de entrenamiento documentado en `train/` cubre preparación de datos, entrenamiento del tokenizador, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, entrenamiento consciente de cuantización (QAT) y exportación a `.tzf.gz`. La cuantización a INT4 se aplica sobre los modelos de ejecución, mientras que los checkpoints float32 se conservan para entrenamiento y ajuste. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el material se centra en la biblioteca y en el procedimiento de entrenamiento más que en la descripción del corpus.

## Capacidades

- Reconocimiento automático del habla en 75 idiomas y variantes de escritura.
- Inferencia en streaming con actualizaciones en tiempo real de la frase abierta.
- Segunda pasada de mayor precisión sobre grabaciones completas (modo de contexto completo).
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo a nivel de palabra.
- Segmentación automática en párrafos para textos largos (>300 caracteres) mediante `tinypar`.
- Detección de actividad de voz integrada (Silero VAD) y detección de fin de turno.
- Identificación del idioma hablado con `tinylid` (78 idiomas), con API C propia (`include/tinylid.h`).
- Ejecución local sin dependencias externas: biblioteca Rust multihilo con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- No se mencionan capacidades de visión, audio generativo ni tool calling; el alcance es exclusivamente ASR y componentes asociados.

## Casos de uso

- Atención al cliente automatizada: el modelo puede transcribir conversaciones multi-turno en tiempo real gracias al streaming y a la detección de fin de turno, con la segunda pasada disponible para transcribir con mayor precisión las llamadas grabadas.
- Subtitulado y transcripción de reuniones: la salida con puntuación, capitalización y marcas de tiempo por palabra permite generar subtítulos sincronizados y actas segmentadas en párrafos mediante `tinypar`.
- Aplicaciones móviles sin conexión: con modelos de ~30–38 MiB y ~100 MiB de RAM, es viable incluir ASR multilingüe en apps nativas que no pueden depender de la nube, con rendimiento de ~39× tiempo real en Samsung Galaxy Z Fold7.
- Transcripción en navegador: la compilación a WebAssembly con SIMD128 permite dictado y transcripción local en páginas web, con ~60× tiempo real en Chrome sobre Apple M5 Pro con 4 hilos.
- Procesado por lotes de audio en servidores ligeros: la segunda pasada con `beam=4` ofrece mayor precisión sobre grabaciones completas para pipelines de transcripción de archivos, podcasts o archivos de voz.
- Detección de idioma en flujos de entrada: `tinylid` permite enrutar audio hacia el paquete de idioma adecuado antes de la transcripción, útil en plataformas multilingües de contenidos de usuario.
- Integración en sistemas de telefonía y VoIP: la API C (`libtinyasr.a`, cabeceras `tinyasr.h` y `tinylid.h`) facilita incrustar el reconocedor en servicios existentes escritos en C/C++ o Rust.

## Benchmarks y rendimiento

Los datos publicados corresponden a WER/CER sobre FLEURS y Common Voice 17 para una parte de los idiomas. La tabla siguiente recoge la comparación con MLKit, Apple Speech y Apple Dict en inglés y ruso, con el tamaño del modelo indicado.

| Tamano | Idioma | Dataset | tinyasr (WER/CER) | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|---|---|
| 31,9 MiB | Inglés | FLEURS | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 |
| 31,9 MiB | Inglés | Common Voice 17 | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| 31,9 MiB | Ruso | FLEURS | 5,1 / 1,4 | 11,6 / 3,4 | — | 10,8 / — |

Los resultados completos para los 75 idiomas están en el benchmark publicado en `https://dkaraush.github.io/tinyasr/benchmark.html`. La información disponible no incluye números propios de latencia o throughput medidos en microcontroladores ni en GPUs dedicadas; las cifras de rendimiento recogidas corresponden a factores de tiempo real en dispositivos concretos (Galaxy Z Fold7 y Apple M5 Pro).

## Requisitos de hardware

- VRAM/RAM: los modelos cuantizados INT4 requieren aproximadamente 100 MiB de RAM en ejecución; los checkpoints float32 ocupan más espacio y no están pensados para inferencia en producción directa.
- GPU recomendadas: no se especifican GPU concretas. El proyecto prioriza CPU y aceleración SIMD (ARM NEON, `i8mm`, `dotprod`; x86 AVX-512 VNNI, AVX-VNNI, AVX2). Cabe en cualquier GPU de consumo si se porta la inferencia, pero la información disponible no documenta soporte CUDA o ROCm.
- Ejecución en dispositivos de consumo: sí, el caso de uso declarado es móvil, escritorio y navegador. Rendimiento medido: ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× tiempo real en Apple M5 Pro con 4 hilos (nativo) y ~60× tiempo real en Chrome (WebAssembly, M5 Pro, 4 hilos) en segunda pasada con `beam=4`.
- Opciones de despliegue: biblioteca Rust con C API (`cargo build --release --features c-api`), WebAssembly, y modelos descargables por separado desde Hugging Face (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: expresados como múltiplos de tiempo real; no se proporcionan cifras absolutas de milisegundos por segundo de audio.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Ejecucion local | Rendimiento (referencia disponible) |
|---|---|---|---|---|---|
| tinyasr | ~30–38 MiB INT4 (~100 MiB RAM) | 75 | Apache 2.0 | Si, nativo y WebAssembly | WER inglés FLEURS 7,8; ruso FLEURS 5,1 (según idoma) |
| MLKit | no disponible | no disponible | Propietaria | Si, SDK de Google | Inglés FLEURS 11,6 / 5,6; ruso 11,6 / 3,4 |
| Apple Speech | no disponible | no disponible | Propietaria | Solo ecosistema Apple | Inglés FLEURS 7,4 / 3,2; ruso no disponible |
| Apple Dict | no disponible | no disponible | Propietaria | Solo ecosistema Apple | Inglés FLEURS 12,1 / 5,6; ruso 10,8 |

La comparativa se limita a los sistemas de referencia que aparecen en el benchmark oficial; no se incluyen en la información disponible otros modelos open source de ASR como Whisper o Conformer para comparar directamente.

## Limitaciones y advertencias

- No se publican datos sobre sesgos lingüísticos, acento o género; al cubrir 75 idiomas, el rendimiento será desigual entre idiomas y variantes de escritura, como muestran los benchmark parciales.
- El riesgo de alucinación en ASR se traduce en transcripciones erróneas o inserciones en audio ruidoso; la doble pasada y el VAD ayudan, pero no eliminan este riesgo.
- La longitud de contexto de audio no está especificada; la segunda pasada opera sobre "contexto completo", pero no se documenta el límite exacto por segmento.
- Los checkpoints float32 y los modelos cuantizados INT4 no son intercambiables sin reexportación; para ajuste fino debe partirse de `checkpoints/float32/` y seguir el flujo de `train/`.
- Aunque la licencia Apache 2.0 permite uso comercial, los componentes auxiliares (Silero VAD, `tinypar`, `tinylid`) tienen sus propias condiciones que deben revisarse antes de redistribuir.
- Para producción en navegador debe verificarse el soporte de WebAssembly SIMD128 y el tamaño del binario resultante; el rendimiento variará de forma significativa según CPU y número de hilos.
- No se documentan garantías sobre idiomas con escritura no latina ni sobre el parámetro de beam fuera de los valores medidos (`beam=4`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demostración web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Documentación de integración: https://huggingface.co/TelegramMessenger/TinyASR/blob/main/INTEGRATION.md
- Checkpoints float32: https://huggingface.co/TelegramMessenger/TinyASR/tree/main/checkpoints
- Scripts de entrenamiento: https://huggingface.co/TelegramMessenger/TinyASR/tree/main/train
