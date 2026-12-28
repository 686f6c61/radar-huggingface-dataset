# OpenExplorer/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B para Horizon Matrix6P es una compilación del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B de Qwen, publicada por OpenExplorer para ejecutarse de forma nativa en el SoC Horizon Matrix6P (J6P, denominación interna `nash-p`). El paquete no contiene pesos en formato estándar de PyTorch: incluye grafos BPU compilados, una biblioteca de ejecución C++17 precompilada para `aarch64` y un servidor HTTP compatible con la API de OpenAI, con soporte para cambio en caliente entre dos variantes de cuantización.

El modelo combina un codificador de audio Whisper-Mel de 24 capas (`d_model=1024`) con un decodificador de texto Qwen3-1.7B de 28 capas, atención GQA (16 cabezas de consulta y 8 de clave/valor, `head_dim=128`), `mRoPE` tridimensional y un vocabulario de 151.936 tokens. La compilación emplea OE-LLM `v2.2.0_rc5` (`hbdk4 4.15.2` y `horizon_plugin_pytorch 3.5.4`) con una topología de grafo unificada no bucketed de `chunk=256` y `cache=4096`, sin operadores de respaldo en CPU.

Su relevancia radica en que demuestra inferencia de ASR multilingüe completamente en BPU sobre un SoC de automoción y robótica, con latencias de entre 133 ms y 2,88 s para clips de 0,6 s a 60 s según variante, y con exposición mediante una API estándar que facilita su integración en sistemas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: codificador de audio Whisper-Mel de 24 capas (`d_model=1024`) + decodificador de texto Qwen3 de 28 capas con GQA (`16Q/8KV`, `head_dim=128`), `mRoPE` 3D y `vocab=151.936` |
| Parametros totales | 1,7B (según la denominación del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `cache=4096` tokens en el decodificador; entrada de audio fija `[1, 128, 1500]` con máscara `[1, 1, 195, 195]` |
| Tipos de cuantizacion | W8A8 (linear W8A8 con cuantización dinámica y KV INT8 simétrico) y W4A8 híbrido (`k/v_proj` en W8, resto en W4 MSE, KV INT8); LayerNorm y GELU en FP16 |
| Idiomas soportados | `zh`, `en`, `ja`, `ko`, `de`, `es`, `fr`, `it`, `ru` |
| Licencia | `openexplorer-llm` (etiqueta `license: other`) |
| Formato de pesos | Grafos BPU compilados (HBM) para Horizon Matrix6P, no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder clásico de reconocimiento de voz: un codificador de audio tipo Whisper-Mel de 24 capas con dimensión de modelo 1024 procesa la entrada log-Mel de 128 canales y 1500 tramas, y un decodificador de 28 capas derivado de Qwen3-1.7B (hidden 2048, GQA con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, `mRoPE` 3D, vocabulario de 151.936 tokens) genera la transcripción token a token.

La innovación técnica de esta publicación reside en la compilación y el runtime, no en el entrenamiento. Se ha compilado una topología unificada de cuatro grafos —`audio`, `prefill`, `decode` y `decode_w4`— con un tamaño de bloque fijo de 256 y caché KV de 4096, sin *bucketing* de secuencias y con cero operadores delegados a CPU. El decodificador fusiona GQA en las 28 capas y mantiene una arena de caché KV INT8 de 476 MiB residente con copia cero. El runtime es un binario C++17 sin dependencias de PyTorch, librosa ni ffmpeg, y expone un servidor compatible con la API de OpenAI que permite alternar entre W8A8 y W4A8 sin reiniciar el proceso. No se han publicado datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF o DPO) en la información disponible.

## Capacidades

- Reconocimiento automático de voz multilingüe en nueve idiomas: chino, inglés, japonés, coreano, alemán, español, francés, italiano y ruso.
- Transcripción de clips cortos y grabaciones largas: las mediciones alcanzan clips de hasta 60 segundos con una latencia de 2,88 s en la variante W4A8.
- Inferencia completamente en BPU, sin operadores de respaldo en CPU en ninguno de los cuatro grafos.
- Servicio HTTP compatible con la API de OpenAI (`/v1/models` y transcripción), con los identificadores `Qwen3-ASR-1.7B-W8A8`, `Qwen3-ASR-1.7B-W4A8` y `Qwen3-ASR-1.7B`.
- Alternancia en caliente entre variantes de cuantización en un único proceso residente, sin reinicio.
- Interfaz web de telemetría con medición de velocidad en tiempo real.
- Modo de banco de pruebas (`--bench`) para reproducir los benchmarks de RTF de ambas variantes.
- Ejecución remota desde un host x86 que controla la placa por SSH sin contraseña.
- No se han documentado capacidades de *tool calling*, razonamiento multi-paso, visión o audio en tiempo real por streaming.

## Casos de uso

- Transcripción de voz a texto en sistemas embebidos de automoción: el modelo se ejecuta íntegramente en la BPU de un SoC Horizon Matrix6P, lo que permite integrar dictado y comandos de voz en la cabecera del vehículo sin GPU externa ni dependencias de Python en producción.
- Asistentes de voz en robótica y dispositivos autónomos: con RTF de 0,048 en la variante W4A8 para 60 segundos de audio, es viable transcribir órdenes o informes de estado en tiempo real en plataformas con recursos restringidos.
- Actas y notas de reuniones multilingües: el soporte de nueve idiomas permite transcribir conferencias o llamadas en las que se alterna entre español, inglés, francés o alemán dentro de un mismo dispositivo.
- Integración en pipelines existentes compatibles con OpenAI: el servidor HTTP replica la interfaz `/v1/models`, por lo que un cliente ya escrito contra la API de OpenAI puede apuntar a la placa cambiando únicamente la URL base.
- Procesamiento de audio en el borde con privacidad de datos: al ejecutarse de forma local en la placa, las grabaciones no salen del dispositivo, lo que resulta adecuado para entornos sanitarios o industriales con requisitos de confidencialidad.
- Evaluación y despliegue dual de precisión: la API permite comparar la variante W8A8 (pérdida de precisión nula declarada) y la W4A8 (hasta un 25,5 % más rápida) sobre el mismo audio sin reiniciar el servicio, lo que facilita la validación en campo antes de fijar una variante.
- Generación de subtítulos y transcripción de contenido en placas de bajo consumo: el modelo puede servir como backend de subtitulado en quioscos o terminales interactivos servidos por la propia placa.

## Benchmarks y rendimiento

Entorno de prueba: Horizon Matrix6P (J6P, `nash-p`), UCP/DNN `3.18.3`, BPULib `2.2.20`, HBRT4 `4.15.2`, topología no bucketizada con `chunk=256` y `cache=4096`; medias de cinco ejecuciones en caliente.

| Grabación | W8A8 (tiempo / RTF) | W4A8 (tiempo / RTF) | Diferencia |
|---|---:|---:|---:|
| 0,6 s, voz corta | 165,40 ms / 0,276 | 132,95 ms / 0,222 | -19,6 % |
| 1,25 s, chino | 180,85 ms / 0,145 | 147,83 ms / 0,119 | -18,3 % |
| 7,3 s, inglés medio | 530,38 ms / 0,0727 | 409,48 ms / 0,0561 | -22,8 % |
| 60 s, inglés largo | 3.859,91 ms / 0,0643 | 2.875,86 ms / 0,0479 | -25,5 % |
| LibriSpeech, 20 frases (media) | 623,41 ms / 0,0758 | 491,10 ms / 0,0597 | -21,2 % |

| Métrica | W8A8 | W4A8 |
|---|---:|---:|
| Velocidad de decodificación | 52,4 tok/s (19,08 ms/tok) | 69,5 tok/s (14,38 ms/tok) |
| Diferencia de velocidad | — | +32,6 % |
| Latencia estática del compilador (decode) | 17,45 ms / 57,30 FPS | 12,44 ms / 80,37 FPS |
| Tráfico DDR del grafo decode | 2.131,6 MiB | 1.367,2 MiB (-35,9 %) |

| Grafo | Entrada | Latencia estática | Latencia en placa | DDR | Respaldo CPU |
|---|---|---:|---:|---:|---:|
| `audio` | `[1, 128, 1500]` FP16 + máscara `[1, 1, 195, 195]` FP32 | 6,13 ms / 163,06 FPS | 8,14 ms | 352,4 MiB | 0 |
| `prefill` | `chunk=256, cache=4096` | 32,42 ms / 30,85 FPS | 37,20 ms | 3.582,0 MiB | 0 |
| `decode` (W8A8) | `seq=1, cache=4096`, GQA fusionada en 28/28 capas | 17,45 ms / 57,30 FPS | 19,08 ms | 2.131,6 MiB | 0 |
| `decode_w4` (W4A8) | `seq=1, cache=4096`, GQA fusionada en 28/28 capas | 12,44 ms / 80,37 FPS | 14,38 ms | 1.367,2 MiB | 0 |

No se han publicado resultados de benchmarks de calidad de transcripción (por ejemplo, WER en LibriSpeech o comparativas de precisión entre W8A8 y W4A8) en la información disponible; la etiqueta "lossless" para W8A8 es una afirmación del autor sin cifra asociada.

## Requisitos de hardware

- Plataforma objetivo: placa Horizon Matrix6P (J6P / `nash-p`) con UCP/DNN `3.18.3`, BPULib `2.2.20` y HBRT4 `4.15.2`.
- Memoria: arena de caché KV INT8 residente de 476 MiB, más los grafos HBM de ambas variantes y los embeddings en FP16 cargados al inicio.
- GPU o aceleradores de consumo: no aplica; no se ha publicado soporte para CUDA ni para GPU de consumo.
- Inicialización del motor: aproximadamente 3,44 s una sola vez al arranque del demonio; las peticiones posteriores no incurren en conversión de pesos.
- Opciones de despliegue: binario C++17 precompilado para `aarch64` incluido en el paquete; servidor HTTP compatible con OpenAI lanzado con `sh run.sh -s 8088`; modo de banco de pruebas con `sh run.sh --bench`.
- Dependencias en ejecución: ninguna de PyTorch, librosa, ffmpeg ni paquetes Python de terceros; las bibliotecas compartidas se incluyen en `Matrix6P/lib/`.
- Latencia y rendimiento: RTF de 0,0479 a 0,276 según duración del audio y variante; sobrecarga del servicio HTTP en bucle local de 1,7 ms (0,6 s), 2,9 ms (7,3 s) y 11,5 ms (60 s).
- Despliegue remoto: el servidor web puede ejecutarse en un host x86 y controlar la placa mediante SSH sin contraseña con `--board-ip` y `--board-dir`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ejecución | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B sobre Matrix6P (esta ficha) | 1,7B | `cache=4096`, audio fijo `[1, 128, 1500]` | BPU Horizon Matrix6P, 0 respaldos CPU | `openexplorer-llm` | RTF 0,0479-0,276 en placa; 69,5 tok/s en decodificación W4A8 |
| Qwen/Qwen3-ASR-1.7B (modelo base) | 1,7B | No disponible | GPU o CPU con PyTorch y safetensors | No disponible en la información | No disponible |
| Whisper-large-v3 | No disponible en la información | No disponible | GPU o CPU; no compilado para BPU Matrix6P | MIT | No disponible en la información |
| Whisper-small | No disponible en la información | No disponible | GPU o CPU; no compilado para BPU Matrix6P | MIT | No disponible en la información |

La comparativa de calidad de transcripción entre esta compilación y otras alternativas de ASR no está disponible, ya que el autor no publica cifras de WER ni de exactitud. Frente al modelo base Qwen3-ASR-1.7B, la aportación de esta publicación es la ejecución en BPU con latencias medidas en placa y un servidor compatible con OpenAI, no una mejora de la calidad del modelo.

## Limitaciones y advertencias

- Licencia `openexplorer-llm` (etiqueta `other`): las condiciones no están detalladas en la información disponible; hay que revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial.
- El paquete está ligado a la placa Horizon Matrix6P y a las versiones de firmware y bibliotecas indicadas (UCP/DNN `3.18.3`, BPULib `2.2.20`, HBRT4 `4.15.2`); otras versiones pueden requerir recompilación.
- No se ha publicado verificación de calidad de transcripción: no hay cifras de WER que respalden la afirmación de precisión sin pérdida de la variante W8A8 ni la degradación introducida por la W4A8.
- La entrada de audio está fija en `[1, 128, 1500]` con máscara `[1, 1, 195, 195]`; no se ha documentado el comportamiento con audios fuera de ese rango de tramas ni con streaming continuo.
- La caché de 4096 tokens limita la longitud máxima de la transcripción generada por petición.
- La inicialización del demonio tarda unos 3,44 s y requiere cargar en memoria las dos variantes de cuantización, los embeddings FP16 y la arena KV de 476 MiB; no es adecuado para arranques frecuentes de proceso por petición.
- El modelo es un transductor de voz a texto: no se han documentado capacidades de razonamiento, tool calling, diálogo o visión, y no debe asumirse que las herede del decodificador Qwen3.
- Existen sesgos potenciales en la transcripción derivados del modelo base Qwen3-ASR-1.7B; no se ha publicado ninguna evaluación de sesgo ni de robustez frente a acentos, ruido o habla solapada.
- El repositorio presenta cero descargas y cero "likes" en el momento de la consulta, y carece de evaluación por parte de terceros.
- Los archivos descargados desde Hugging Face pueden no tener permisos de ejecución; las instrucciones recomiendan invocar los scripts con `sh`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenExplorer/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia: https://huggingface.co/OpenExplorer/Qwen3-ASR-1.7B/blob/main/LICENSE
