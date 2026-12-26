# unamedai/Kate-tokenizer-preview

## Resumen

KateSRCodec-44k es un tokenizador de audio neuronal desarrollado por unamedai, publicado en Hugging Face bajo la referencia `unamedai/Kate-tokenizer-preview`. Codifica audio mono a 44,1 kHz en un flujo discreto de tokens y reconstruye el espectrograma log-mel de 128 bandas que consume un vocoder NVIDIA BigVGAN-v2 congelado, encargado de sintetizar la forma de onda final. El objetivo es representar audio de banda completa con un bitrate muy reducido y un coste computacional bajo.

El modelo tiene 32,07 millones de parametros entrenables (32.630.081 segun los metadatos del Hub) y un codebook de 16.384 codigos (14 bits por token), lo que produce un bitrate de 1,754 kbps a 125,28 tokens por segundo. Frente a PCM mono de 16 bits a 44,1 kHz, supone una compresion aproximada de 402x.

Su relevancia radica en que integra tres dominios de audio (voz, musica y sonido ambiental) en un unico tokenizador de un solo codebook, con una tasa de error espectral log-mel inferior a la de codecs neuronales establecidos en puntos de bitrate comparables, segun el benchmark publicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder/decoder convolucional 2D de 4 etapas sobre log-mel, con bloques ConvNeXt y axial-attention; cuantizador VQ esferico de codebook unico con actualizaciones EMA y revitalizacion de codigos muertos |
| Parametros totales | 32,07 M parametros entrenables (32.630.081 en metadatos del Hub); excluye el vocoder BigVGAN-v2 congelado de 122 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de codificacion de audio, no de texto) |
| Tipos de cuantizacion | VQ discreto de 16.384 codigos, 14 bits por token; inferencia del vocoder en fp16 disponible con `--vocoder-half` |
| Idiomas soportados | No disponible (el autor no declara idiomas; el entrenamiento incluye voz en ingles, musica y audio ambiental) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`); codificacion nativa en contenedor `.kcd` (cabecera de 21 bytes + tokens empaquetados) |

Detalles adicionales de la arquitectura y del flujo de audio:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 44,1 kHz mono, banda completa (0-22,05 kHz) |
| Front-end mel | 128 bandas, `n_fft=2048`, `win_length=2048`, `hop_length=512` |
| Rejilla latente | 16 celdas de frecuencia por frame, stride temporal 11 |
| Tasa de frames latentes | 7,8303 frames/s |
| Tasa de tokens | 125,2841 tokens/s |
| Bitrate | 1,754 kbps |
| Vocoder | `nvidia/BigVGAN_v2_44khz_128band_512x` (122 M parametros, congelado, no incluido) |
| Checkpoint | Paso de entrenamiento 115.000 (mejor checkpoint de 120.000 pasos) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El tokenizador opera sobre el espectrograma log-mel de 128 bandas y aplica un encoder/decoder convolucional 2D de cuatro etapas con bloques ConvNeXt y axial-attention. La rejilla latente queda comprimida a 16 celdas por frame y un stride temporal de 11, lo que da lugar a 7,83 frames por segundo y 125,28 tokens por segundo tras multiplicar por las 16 celdas de frecuencia. La cuantizacion se realiza con un unico codebook de VQ esferico de 16.384 entradas, con actualizaciones EMA y mecanismo de revitalizacion de codigos muertos. El decoder no genera directamente la forma de onda: predice el espectrograma log-mel que reconstruye el BigVGAN-v2 congelado.

El entrenamiento se llevo a cabo en tres datasets de audio: `ashraq/esc50` (sonido ambiental), `CSTR-Edinburgh/vctk` (voz) y `philgzl/fma-medium` (musica). La ejecucion duró 120.000 pasos con un objetivo de reconstruccion compuesto por: L1 sobre log-mel de subbanda, perdida de detalle espectrotemporal, perdida de energia de amplitud, un objetivo compuesto de calidad mel (convergencia espectral, envolvente multiescala y forma espectral) y un discriminador mel 2D con normalizacion espectral y perdidas hinge y feature-matching. No se mencionan RLHF ni DPO.

## Capacidades

- Codificacion de audio a tokens discretos: convierte audio mono a 44,1 kHz en un flujo de tokens a 125,28 tokens/s, empaquetado en contenedor `.kcd`.
- Reconstruccion de audio: decodifica los tokens de vuelta a espectrograma log-mel de 128 bandas y reconstruye la forma de onda mediante el vocoder BigVGAN-v2.
- Banda completa: cubre el rango 0-22,05 kHz con bitrate de 1,754 kbps.
- Cobertura multidominio: entrenado con voz, musica y audio ambiental, segun los datasets declarados.
- Modo roundtrip: la herramienta `encode_audio.py` soporta `--roundtrip` para codificar, decodificar y reportar metricas de reconstruccion.
- Inferencia en fp16 del vocoder en CUDA mediante `--vocoder-half`.
- No hay soporte declarado de tool calling, agentes, generacion de texto ni capacidades multimodales fuera del audio.

## Casos de uso

- Archivado y transmision de audio con ancho de banda minimo: el bitrate de 1,754 kbps permite almacenar o transmitir horas de audio a 44,1 kHz con un consumo de espacio aproximadamente 402 veces menor que PCM de 16 bits, adecuado en escenarios de red restringida.
- Preprocesado para modelos generativos de audio: los tokens discretos de un solo codebook con 14 bits por token son una entrada compacta para modelos autorregresivos o de difusion sobre tokens de audio.
- Reconstruccion de espectrogramas para pipelines de analisis: el decoder entrega un log-mel de 128 bandas, aprovechable por sistemas de clasificacion, deteccion de eventos o reconocimiento de audio sin pasar por la forma de onda.
- Investigacion en compresion neuronal: el modelo esta disenado como referencia reproducible, con benchmark publicado y metricas (waveform mel L1, codec mel L1, MR-STFT, PESQ-WB, STOI, RTF) que facilitan la comparacion con otros codecs.
- Prototipado rapido en GPU de consumo: el checkpoint ocupa 0,4 GB con vocoder en fp16, por lo que cabe en tarjetas como una RTX 4060, segun el propio benchmark del autor.
- Evaluacion de la calidad de reconstruccion: el script `encode_audio.py` con `--roundtrip` permite medir error espectral sobre clips propios antes de integrar el tokenizador en un sistema mayor.

## Benchmarks y rendimiento

Los resultados publicados corresponden a 125 clips de 4 segundos en held-out (64 de voz VCTK, 32 de musica FMA-medium y 29 de audio ambiental ESC-50), todos a 44,1 kHz. PESQ-WB y STOI se calculan a 16 kHz solo sobre los clips de voz. El RTF incluye encode y decode en batch 1 sobre una RTX 4060 tras el warm-up, e incluye el vocoder BigVGAN-v2 en fp16 para Kate.

| Modelo (punto de operacion) | Bitrate (kbps) | Tok/s | Parametros (M) | RTF | Waveform mel L1 | Codec mel L1 | Perf / 1M params · kbps | PESQ-WB | STOI | MR-STFT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| KateSRCodec-44k | 1,75 | 125 | 32,07 | 0,075 | 0,374 | 0,340 | 47,50 | 2,448 | 0,903 | 1,396 |
| Mimi (16 codebooks) | 2,20 | 200 | 79,31 | 0,022 | 0,926 | 0,926 | 6,19 | 2,795 | 0,908 | 2,883 |
| EnCodec 24 kHz | 3,00 | 300 | 14,85 | 0,012 | 0,942 | 0,942 | 23,83 | 2,265 | 0,877 | 2,916 |
| DAC 24 kHz (4 codebooks) | 3,00 | 300 | 74,71 | 0,018 | 0,814 | 0,814 | 5,48 | 2,483 | 0,902 | 2,746 |
| DAC 44 kHz (4 de 9 codebooks) | 3,45 | 345 | 76,65 | 0,030 | 0,423 | 0,423 | 8,95 | 2,946 | 0,921 | 1,194 |
| SNAC 32 kHz | 1,88 | 156 | 54,55 | 0,019 | 0,558 | 0,558 | 17,52 | 2,561 | 0,905 | 1,882 |
| WavTokenizer 75 tok/s | 0,90 | 75 | 71,75 | 0,012 | 0,796 | 0,796 | 19,44 | 2,367 | 0,898 | 2,811 |

Notas del autor sobre la tabla: los parametros excluyen el vocoder BigVGAN-v2 congelado en el caso de Kate; la metrica Perf / 1M params · kbps se define como `1.000 / (waveform mel L1 global × parametros en M × bitrate en kbps)` y es mejor cuanto mayor. El texto del autor indica un error log-mel global de 0,385 para Kate (0,364 en voz, 0,414 en musica, 0,397 en ambiental), cifra que difiere ligeramente del 0,374 de la tabla; se reproducen ambos valores tal como aparecen en la model card. DAC 44 kHz supera a Kate a partir de 7,75 kbps (0,323).

## Requisitos de hardware

- VRAM estimada: el tokenizador tiene 32,07 M parametros (0,4 GB de repositorio). En fp32 ocupa aproximadamente 130 MB de pesos; el vocoder BigVGAN-v2 anade 122 M parametros adicionales, que en fp16 rondan 250 MB. En la practica, el uso total de VRAM con `--vocoder-half` se situa por debajo de 1 GB, descontando buffers de activaciones.
- GPU de referencia: el autor reporta un RTF de 0,075 (encode + decode con vocoder fp16) en una RTX 4060 en batch 1, lo que indica que el modelo ejecuta por encima de tiempo real en una GPU de gama media de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA suficiente para cargar el vocoder en fp16; el modelo no requiere A100 ni H100 para inferencia interactiva. La ejecucion en CPU no se documenta.
- GPU de consumo: si, cabe en GPU de consumo como la RTX 4060, dado que el conjunto de pesos del tokenizador y del vocoder en fp16 es inferior a 1 GB.
- Opciones de despliegue: no se soporta mediante clases estandar de `transformers`, vLLM, llama.cpp u Ollama. La unica ruta documentada es el codigo propio `katesrcodec.py` / `encode_audio.py` del proyecto del tokenizador, tras descargar `model.safetensors` y `config.json` con `hf download`.
- Latencia y throughput: RTF de 0,075 en RTX 4060 (batch 1, tras warm-up), equivalente a unas 13,3 veces la duracion del audio procesado. Tasa de tokens de 125,28 tokens/s.

## Comparativa con modelos similares

| Aspecto | KateSRCodec-44k | EnCodec 24 kHz | DAC 44 kHz (4 de 9 codebooks) | Mimi (16 codebooks) |
|---|---|---|---|---|
| Parametros del tokenizador | 32,07 M | 14,85 M | 76,65 M | 79,31 M |
| Sample rate | 44,1 kHz mono | 24 kHz | 44 kHz | No indicado en la tabla; Mimi opera de forma estandar a 24 kHz |
| Bitrate evaluado | 1,75 kbps | 3,00 kbps | 3,45 kbps | 2,20 kbps |
| Tokens/s | 125 | 300 | 345 | 200 |
| Waveform mel L1 | 0,374 | 0,942 | 0,423 | 0,926 |
| PESQ-WB (voz) | 2,448 | 2,265 | 2,946 | 2,795 |
| STOI (voz) | 0,903 | 0,877 | 0,921 | 0,908 |
| RTF (RTX 4060, batch 1) | 0,075 | 0,012 | 0,030 | 0,022 |
| Licencia | MIT | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

En la comparativa del autor, KateSRCodec-44k ofrece el menor error espectral global en su punto de operacion (1,75 kbps) y la mejor eficiencia espectral por millon de parametros y por kbps (47,50 frente a 23,83 de EnCodec 24 kHz, aproximadamente 1,9x). DAC 44 kHz obtiene mejores metricas perceptuales en voz (PESQ-WB 2,946 y STOI 0,921) y menor MR-STFT (1,194), pero a un bitrate casi el doble y con mas del doble de parametros. En RTF, Kate es el mas lento del grupo (0,075), aunque sigue siendo mas rapido que el tiempo real.

## Limitaciones y advertencias

- No es un modelo de `transformers`: requiere el codigo personalizado `katesrcodec.py` / `encode_audio.py` del proyecto del tokenizador; cargarlo con clases estandar de la libreria no esta soportado.
- El vocoder BigVGAN-v2 no esta incluido en el repositorio y debe descargarse por separado desde `nvidia/BigVGAN_v2_44khz_128band_512x`; sin el, no hay reconstruccion de forma de onda.
- La evaluacion perceptual en voz es inferior a la de DAC 44 kHz (PESQ-WB 2,448 frente a 2,946; STOI 0,903 frente a 0,921), por lo que en aplicaciones de voz de alta fidelidad puede no ser la mejor opcion.
- El benchmark se realizo sobre 125 clips de 4 segundos en held-out y en su mayoria con datos de los mismos dominios de entrenamiento; no hay validacion publicada en idiomas distintos del ingles ni en condiciones de ruido fuera de ESC-50.
- El RTF es el mas alto de la tabla comparativa (0,075), lo que penaliza el despliegue de baja latencia en streaming comparado con EnCodec (0,012) o DAC (0,018-0,030).
- No hay informacion declarada sobre sesgos, idiomas soportados mas alla de los datasets de entrenamiento, ni comportamiento con audio estereo o muestras distintas de 44,1 kHz.
- La model card indica de forma ambigua "AVISO" sobre el contenido; el uso en produccion debe acompanarse de pruebas propias de calidad y de una evaluacion de la licencia MIT del vocoder y de los datasets empleados.
- La ficha no hereda ninguna garantia: el repositorio es una "preview" con 83 descargas y ninguna valoracion en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/unamedai/Kate-tokenizer-preview
- Vocoder requerido: https://huggingface.co/nvidia/BigVGAN_v2_44khz_128band_512x
- Datasets de entrenamiento: https://huggingface.co/datasets/ashraq/esc50, https://huggingface.co/datasets/CSTR-Edinburgh/vctk, https://huggingface.co/datasets/philgzl/fma-medium
- Benchmark en imagen: https://huggingface.co/unamedai/Kate-tokenizer-preview/blob/main/tokenizer_benchmark.png
