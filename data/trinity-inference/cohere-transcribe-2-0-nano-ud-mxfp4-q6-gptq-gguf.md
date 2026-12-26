# Trinity-Inference/cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen

Este repositorio contiene una cuantización mixta en formato GGUF del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-03-2026`, un sistema ASR multilingüe de 456 millones de parámetros desarrollado por Cohere Labs. La variante publicada por Trinity Inference aplica una combinación de MXFP4 y Q6 con GPTQ que reduce el peso a 352,15 MiB (6,48 bits por peso), es decir, 2,55 veces menos que el original en BF16 de 898,3 MiB. El resultado es un modelo de menos de 400 MiB pensado para transcripción local en GPUs de escritorio, CPUs, iPhone y Android.

El modelo base emplea una arquitectura híbrida con un codificador Conformer de 24 capas y un decodificador Transformer de 4 capas, operando sobre audio a 16 kHz. Cubre 14 idiomas (alemán, árabe, español, francés, griego, inglés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. Su relevancia práctica reside en que mantiene una precisión casi idéntica a la versión sin cuantizar (variaciones de entre 0,02 y 0,03 puntos porcentuales en el promedio) y cero alucinaciones en 108 pruebas de audio no vocal, lo que lo hace apto para despliegue en producción y en dispositivos con recursos limitados mediante `transcribe.cpp` o `tacita`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (codificador de 24 capas) + Transformer (decodificador de 4 capas) |
| Parametros totales | 456.018.823 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (entrada de audio a 16 kHz, orientado a clips y flujo largo en tramos de 85-180 s) |
| Tipos de cuantizacion | MXFP4 + Q6 con GPTQ (mixta, 6,48 bits por peso, W4A16/W4A8); el original en BF16 |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ.gguf`, 352,15 MiB) |
| SHA-256 | 8e7e78c3399fcd399d4a2fed7edfdd0501557a8ee62907adc085db276c8e1948 |
| Tamaño del repositorio | 0,4 GB |
| Modelo base | CohereLabs/cohere-transcribe-03-2026 |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR híbrido Conformer: un codificador de 24 capas que procesa la señal de audio a 16 kHz y un decodificador Transformer autoregresivo de 4 capas que genera la secuencia de texto. Esta configuración combina las ventajas de la atención global (Transformer) y la convolución local (Conformer), que es habitual en sistemas de transcripción precisos para contextos largos y con timestamps a nivel de palabra.

La cuantización se aplica sobre una base publicada por `handy-computer` (`cohere-transcribe-2.0-nano-gguf`) y se distribuye como un único fichero GGUF. No se han publicado detalles en la información disponible sobre el corpus de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). Sí se documenta que la cuantización emplea MXFP4 combinado con Q6 y GPTQ, y que se evaluó en W4A16 y W4A8 para mantener la precisión.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas, con idioma automático o especificado.
- Generación de transcripciones con timestamps a nivel de palabra (desviación media de inicio de 1,16 ms y de fin de 1,32 ms en 3.280 palabras).
- Detección de audio no vocal: 0 alucinaciones en 108 pruebas en seis modos de idioma (auto, en, zh, ja, ar, el).
- Transcripción de audio de formato largo mediante flujos en tramos de 85-180 s (WER de 7,84% en siete idiomas).
- Funcionamiento en tiempo real en hardware móvil y de escritorio, con tasas de 6,4x a 89,0x tiempo real según dispositivo.
- No dispone de vision, tool calling, modo de razonamiento ni capacidades de agente según la información disponible.

## Casos de uso

- Transcripción de audio local en escritorio: puede ejecutarse con `transcribe.cpp` sobre GPU Radeon 780M Vulkan a 69,9x tiempo real, idóneo para dictado y generación de subtítulos sin enviar audio a la nube.
- Dictado en aplicaciones móviles: el modelo ocupa 352 MiB y se ejecuta en iPhone 17 Pro a 89,0x tiempo real (Metal) o 27,9x en CPU, lo que permite integrar dictado sin conexión en apps iOS.
- Reuniones y actas en tiempo real: con WER de 9,21% en AMI-IHM (1.000 clips), es adecuado para transcribir reuniones corporativas y generar actas automáticas con timestamps.
- Atención al cliente con audio: el soporte multilingüe en 14 idiomas y la protección contra alucinaciones en silencios permiten procesar llamadas grabadas y clasificarlas por idioma.
- Análisis de contenidos audiovisuales: transcripción de pódcast, entrevistas o vídeos de 85-180 s por tramo con timestamps a nivel de palabra para búsqueda y subtitulado.
- Despliegue en dispositivos con recursos limitados: en Pixel 8 CPU (2 hilos) mantiene 6,4x tiempo real con W4A8, lo que facilita transcripciones locales en Android sin GPU dedicada.
- Evaluación de calidad de audio y telemetría: usar las pruebas de audio no vocal para filtrar grabaciones corruptas o silenciosas que provoquen transcripciones basura.

## Benchmarks y rendimiento

Evaluación en FLEURS (9.911 enunciados, 14 idiomas, normalización de texto Whisper, W4A16). CER para chino, japonés y coreano; WER para el resto:

| Idioma | Código | Métrica | Enunciados | BF16 (898,3 MiB) | Cuantización (352,2 MiB) |
|---|---|---:|---:|---:|---:|
| Chino mandarín | zh | CER | 945 | 5,97% | 6,08% |
| Japonés | ja | CER | 650 | 4,24% | 4,25% |
| Coreano | ko | CER | 382 | 4,70% | 4,68% |
| Vietnamita | vi | WER | 857 | 7,09% | 6,88% |
| Árabe | ar | WER | 428 | 7,10% | 7,27% |
| Griego | el | WER | 650 | 8,94% | 9,04% |
| Italiano | it | WER | 865 | 3,49% | 3,46% |
| Español | es | WER | 908 | 3,96% | 3,94% |
| Alemán | de | WER | 862 | 4,91% | 5,01% |
| Inglés | en | WER | 647 | 5,08% | 5,19% |
| Portugués | pt | WER | 919 | 5,21% | 5,30% |
| Neerlandés | nl | WER | 364 | 6,15% | 5,95% |
| Francés | fr | WER | 676 | 5,98% | 6,09% |
| Polaco | pl | WER | 758 | 6,85% | 6,79% |

Promedios globales:

| Suite | Enunciados | BF16 | Cuantización |
|---|---:|---:|---:|
| Media Core-6 (zh, ja, ko, vi, ar, el) | 5.272 | 6,34% | 6,37% |
| Media de los 14 idiomas | 9.911 | 5,69% | 5,71% |
| Dictado en vivo (en-dict) | 24 | 4,32% | 4,28% |
| Reuniones AMI-IHM | 1.000 | 9,03% | 9,21% |
| Flujo largo (85-180 s, 7 idiomas) | 15 | 7,74% | 7,84% |
| Audio no vocal (6 modos de idioma) | 108 | 0 alucinaciones | 0 alucinaciones |
| Alineación de timestamps | 3.280 palabras | — | 1,16 ms inicio / 1,32 ms fin |

Throughput en 140 clips FLEURS (26,9 min de audio):

| Hardware y backend | Activaciones | Throughput |
|---|---|---:|
| Radeon 780M Vulkan | W4A16 | 69,9x tiempo real |
| Ryzen 7 8845H CPU (4 hilos) | W4A8 | 36,6x tiempo real |
| iPhone 17 Pro Metal | W4A16 | 89,0x tiempo real |
| iPhone 17 Pro CPU (2 hilos) | FP16 | 27,9x tiempo real |
| Pixel 8 CPU (2 hilos) | W4A8 | 6,4x tiempo real |

## Requisitos de hardware

- Tamaño del fichero: 352,15 MiB; con caché KV en F16 y activaciones W4A16 o W8A8, el consumo estimado es inferior a 1 GB de memoria, aunque no se publican cifras exactas de VRAM.
- GPUs de escritorio: Radeon 780M Vulkan a 69,9x tiempo real (69,9 veces más rápido que la reproducción).
- Móviles: iPhone 17 Pro (Metal 89,0x; CPU 27,9x) y Pixel 8 (CPU 6,4x con W4A8).
- CPU: Ryzen 7 8845H con 4 hilos a 36,6x tiempo real.
- No se publican cifras para NVIDIA A100, H100 ni RTX 4090 específicamente, pero el tamaño reducido permite ejecutarlo en cualquier GPU consumer con soporte GGUF; no se recomienda usar activaciones W4A4 en GPUs NVIDIA Blackwell (sm_120) porque degrada la precisión.
- Motores compatibles: `transcribe.cpp`/`ggml` (requiere soporte MXFP4 y `cohere_v2`), `tacita`; no se indica compatibilidad con vLLM, Ollama o TGI.
- En CPUs big.LITTLE móviles, 2 hilos suelen superar a 4 o más durante la decodificación autoregresiva.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales del modelo frente a alternativas en la información proporcionada. Como referencia, el modelo base `CohereLabs/cohere-transcribe-03-2026` (BF16, 456M, 898,3 MiB) obtiene prácticamente los mismos resultados que esta cuantización (media de 5,69% frente a 5,71%). No se dispone de datos de Whisper, Wav2Vec2 u otros sistemas ASR para comparar WER, contexto, licencia o disponibilidad.

## Limitaciones y advertencias

- La cuantización MXFP4/Q6 reduce el tamaño pero introduce ligeras caídas de precisión: en alemán, inglés, portugués, francés y chino el WER/CER empeora entre 0,01 y 0,11 puntos porcentuales.
- Riesgo de alucinaciones: el informe reporta 0 alucinaciones en 108 pruebas no vocales, pero no se detallan pruebas en audio corrupto, música o entornos ruidosos fuera de ese conjunto.
- Requiere un runtime con soporte MXFP4 y `cohere_v2` (transcribe.cpp/ggml con MXFP4). No funcionará en versiones antiguas o en backends sin esa implementación.
- En GPUs NVIDIA Blackwell (sm_120) hay que evitar rutas CUDA con activaciones en FP4 (W4A4), que degradan la precisión con pesos MXFP4.
- Licencia Apache 2.0 permite uso comercial y modificación; no se indican restricciones adicionales en la documentación disponible.
- No se especifican las longitudes máximas de contexto ni el número exacto de tokens de audio procesables; solo se reportan pruebas hasta 180 s por tramo.
- Los datos de WER/CER corresponden a FLEURS con normalización de texto Whisper; los valores pueden variar en dominios reales (reuniones, dictado, audio telefónico).

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Trinity-Inference/cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- GGUF de origen: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Tacita: https://gitlab.com/integral-inference/tacita
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
