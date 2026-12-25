# unamedai/Kate-tokenizer

## Resumen

Kate-tokenizer (KateSRCodec-44k) es un tokenizador neuronal de audio full-band a 44,1 kHz desarrollado por unamedai. Codifica audio mono en un flujo discreto de tokens (14 bits por token, codebook de 16.384 entradas) y reconstruye el espectrograma log-mel de 128 bandas que consume un vocoder BigVGAN-v2 de NVIDIA cargado en congelado en tiempo de inferencia.

El modelo resuelve la compresion de audio a muy bajo bitrate (1,754 kbps, unas 402 veces menos que PCM mono de 16 bits a 44,1 kHz) manteniendo una fidelidad espectral competitiva: obtiene el menor error de reconstruccion log-mel de su comparativa a su punto de operacion nativo. Es relevante porque combina un tokenizador compacto (32,07M parametros entrenables) con un vocoder externo congelado, lo que abarata el entrenamiento y permite reutilizar un sintetizador de alta calidad ya publicado.

La arquitectura es un encoder/decoder convolucional 2D de 4 etapas sobre log-mel con bloques ConvNeXt y atencion axial, seguido de un cuantizador vectorial esferico de codebook unico con actualizaciones EMA. Se entreno sobre mezcla de voz, musica y audio ambiental (ESC-50, VCTK, FMA-medium) durante 120.000 pasos; el checkpoint publicado es el mejor (paso 115.000). Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder/decoder convolucional 2D de 4 etapas sobre log-mel con bloques ConvNeXt y atencion axial; cuantizador VQ esferico de codebook unico con EMA y revivificacion de codigos muertos |
| Parametros totales | 32,07M entrenables (32.630.081 segun metadatos del Hub); el vocoder BigVGAN-v2 de 122M no esta incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | No disponible (no se documentan variantes cuantizadas de los pesos) |
| Idiomas soportados | No disponibles (audio independiente del idioma; entrenado con voz, musica y sonidos ambientales) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`); tokens en contenedor `.kcd` (cabecera de 21 bytes + tokens empaquetados) |

## Arquitectura y entrenamiento

El tokenizador opera sobre un front-end mel de 128 bandas con `n_fft=2048`, `win_length=2048` y `hop_length=512`. El encoder y el decoder son convolucionales 2D de 4 etapas con bloques ConvNeXt y atencion axial. La rejilla latente tiene 16 celdas de frecuencia por frame (128/8) y un stride temporal de 11, lo que da una tasa de 7,8303 frames/s y 125,2841 tokens/s. Con 14 bits por token, el bitrate resultante es de 1754,0 bit/s (1,754 kbps). El cuantizador es un VQ esferico de codebook unico con 16.384 codigos, actualizaciones EMA y revivificacion de codigos muertos.

El entrenamiento duro 120.000 pasos con objetivo de reconstruccion: L1 sobre log-mel por subbandas, perdida de detalle espectrotemporal, perdida de energia de amplitud, un objetivo compuesto de calidad mel (convergencia espectral, envolvente multiescala y forma espectral) y un discriminador mel 2D con normalizacion espectral, perdidas hinge y feature-matching. Los datos son `ashraq/esc50`, `CSTR-Edinburgh/vctk` y `philgzl/fma-medium`. No se documentan fases de RLHF ni DPO (no aplica a un codec). El checkpoint subido corresponde al paso 115.000 con codebook de 16.384 codigos.

## Capacidades

- Codificacion de audio mono full-band a 44,1 kHz (0-22,05 kHz) en tokens discretos de 14 bits.
- Reconstruccion del espectrograma log-mel de 128 bandas a partir de los tokens.
- Reconstruccion de waveform mediante el vocoder congelado `nvidia/BigVGAN_v2_44khz_128band_512x` (122M parametros), con opcion fp16 (`--vocoder-half`).
- Compresion de aproximadamente 402x frente a PCM mono de 16 bits a 44,1 kHz.
- Flujo de ida y vuelta (`--roundtrip`) con calculo de metricas de reconstruccion.
- Contenedor propio `.kcd` (cabecera de 21 bytes + tokens empaquetados).
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling ni agentes.

## Casos de uso

- Archivo y transmision de audio a muy bajo bitrate: a 1,754 kbps un minuto de audio ocupa unos 13,2 KB de tokens, lo que permite almacenar o enviar grandes volumenes de voz, musica y audio ambiental con reconstruccion espectral de calidad conocida.
- Preprocesado para modelos generativos de audio: sustituir el audio continuo por una secuencia discreta de tokens (125,3 tokens/s) como representacion intermedia para entrenar modelos de lenguaje sobre audio o sistemas de generacion condicionada.
- Evaluacion de codecs y pipelines de compresion: el checkpoint y el script `encode_audio.py` permiten reproducir las metricas de la comparativa (mel L1 en waveform, PESQ-WB, STOI, MR-STFT) frente a otros codecs neuronales.
- Prototipado de voz sintetica en pipelines de TTS: los tokens reconstruyen el log-mel de 128 bandas que espera BigVGAN-v2, de modo que se puede integrar como cuantizador en un pipeline de sintesis full-band a 44,1 kHz.
- Analisis y clasificacion de audio sobre representacion discreta: la tasa de 125,3 tokens/s y el vocabulario de 16.384 codigos permiten alimentar modelos de secuencia para tareas de audio ambiental o musica.
- Investigacion en cuantizacion vectorial: el codebook unico con EMA y revivificacion de codigos muertos es un punto de partida reproducible para estudiar dilatacion de codebooks, colapso de codigos y estrategias de entrenamiento de VQ.
- Despliegue en hardware modesto para inferencia de audio: el tokenizador es de 32,07M parametros y la comparativa reporta RTF de 0,078 (encode + decode, incluyendo BigVGAN-v2 en fp16, batch 1 en RTX 4060), lo que permite procesar mas rapido que tiempo real en una GPU de consumo.

## Benchmarks y rendimiento

Comparativa sobre 125 clips held-out de 4 segundos (64 VCTK de voz, 32 FMA-medium de musica, 29 ESC-50 de audio ambiental); PESQ-WB y STOI calculados a 16 kHz solo en los clips de voz:

| Modelo (punto de operacion) | Bitrate (kbps) | Tok/s | Parametros (M) | RTF | Mel L1 waveform | Mel L1 codec | Perf / 1M params·kbps | PESQ-WB | STOI | MR-STFT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| KateSRCodec-44k (ours) | 1,75 | 125 | 32,07 | 0,078 | 0,385 | 0,339 | 46,20 | 2,343 | 0,902 | 1,413 |
| Mimi (16 codebooks) | 2,20 | 200 | 79,31 | 0,011 | 0,926 | 0,926 | 6,19 | 2,805 | 0,907 | 2,888 |
| EnCodec 24 kHz | 3,00 | 300 | 14,85 | 0,013 | 0,942 | 0,942 | 23,83 | 2,265 | 0,877 | 2,916 |
| DAC 24 kHz (4 codebooks) | 3,00 | 300 | 74,71 | 0,019 | 0,814 | 0,814 | 5,48 | 2,480 | 0,902 | 2,746 |
| DAC 44 kHz (4 de 9 codebooks) | 3,45 | 345 | 76,65 | 0,031 | 0,423 | 0,423 | 8,95 | 2,946 | 0,921 | 1,195 |

Notas de la comparativa publicadas por el autor: los parametros excluyen el vocoder BigVGAN-v2 congelado para Kate; el RTF es tiempo de encode + decode dividido por la duracion del audio (batch 1 en RTX 4060, tras calentamiento) e incluye BigVGAN-v2 en fp16 para Kate; "Perf / 1M params·kbps" es `1.000 / (mel L1 waveform × parametros del tokenizador en M × bitrate en kbps)`, mayor es mejor. El mel L1 codec de Kate es el mel decodificado antes del vocoder; para el resto de codecs es el mel extraido de su waveform decodificada. El error de Kate desglosado por dominio es 0,364 en voz, 0,414 en musica y 0,397 en audio ambiental. DAC 44 kHz supera a Kate en mel L1 a 7,75 kbps (0,323). Las metricas compartidas a 44,1 kHz incluyen la banda 12-22 kHz que los codecs a 24 kHz no pueden representar, lo que favorece a los codecs full-band.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 32,07M parametros del tokenizador mas 122M del vocoder BigVGAN-v2, el peso total en fp16 ronda el orden de cientos de MB, aunque el autor no publica cifras de memoria.
- GPU recomendadas: el autor reporta mediciones en una RTX 4060 (batch 1, RTF 0,078 con `--vocoder-half`). No se publican datos para A100, H100 ni otras GPU.
- GPU de consumo: si, cabe en GPU de consumo; la unica medicion publicada es en RTX 4060.
- Opciones de despliegue: no se usa una clase estandar de `transformers`; la inferencia se realiza con el codigo propio `katesrcodec.py` / `encode_audio.py` del proyecto del tokenizador, descargando `model.safetensors` y `config.json` con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un codec de audio).
- Latencia y throughput: RTF 0,078 (encode + decode, batch 1 en RTX 4060 tras calentamiento, incluyendo BigVGAN-v2 en fp16). No se publican cifras absolutas de latencia en milisegundos ni throughput en audio por segundo.

## Comparativa con modelos similares

| Modelo | Bitrate (kbps) | Parametros tokenizador (M) | Mel L1 waveform | PESQ-WB | STOI | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| KateSRCodec-44k | 1,75 | 32,07 | 0,385 | 2,343 | 0,902 | MIT | Hugging Face (unamedai/Kate-tokenizer) |
| Mimi (16 codebooks) | 2,20 | 79,31 | 0,926 | 2,805 | 0,907 | No disponible en la informacion | Referenciado en la comparativa del autor |
| EnCodec 24 kHz | 3,00 | 14,85 | 0,942 | 2,265 | 0,877 | No disponible en la informacion | Referenciado en la comparativa del autor |
| DAC 24 kHz (4 codebooks) | 3,00 | 74,71 | 0,814 | 2,480 | 0,902 | No disponible en la informacion | Referenciado en la comparativa del autor |
| DAC 44 kHz (4 de 9 codebooks) | 3,45 | 76,65 | 0,423 | 2,946 | 0,921 | No disponible en la informacion | Referenciado en la comparativa del autor |

KateSRCodec-44k es el mas compacto en parametros entrenables salvo EnCodec 24 kHz (14,85M), opera al bitrate mas bajo de la tabla (1,75 kbps) y obtiene el mejor mel L1 de waveform a ese punto de operacion, ademas de la mejor eficiencia por parametro y kbps (46,20 frente a 23,83 de EnCodec, 8,95 de DAC 44 kHz y 6,19 de Mimi). En cambio, PESQ-WB y STOI de Kate son inferiores a los de DAC 44 kHz (2,946 y 0,921) y Mimi (0,907 de STOI), y su RTF es peor que el de Mimi (0,011), EnCodec (0,013) y DAC (0,019-0,031) porque incluye la pasada del vocoder BigVGAN-v2.

## Limitaciones y advertencias

- El vocoder BigVGAN-v2 no esta incluido en el repositorio: hay que cargarlo congelado desde `nvidia/BigVGAN_v2_44khz_128band_512x` en tiempo de inferencia, lo que anade una dependencia externa y su propio coste de computo.
- El modelo no se usa con una clase estandar de `transformers`; requiere el codigo propio del proyecto (`katesrcodec.py`, `encode_audio.py`), lo que complica su integracion en stacks de produccion.
- Es un codec de audio, no un modelo de lenguaje: no tiene contexto de texto, no soporta tool calling ni razonamiento multi-paso.
- El entrenamiento se hizo con tres datasets publicos concretos (ESC-50, VCTK, FMA-medium); no se documenta cobertura de otros idiomas, dominios de audio ni condiciones de ruido, por lo que el comportamiento fuera de esos dominios es desconocido.
- Las metricas de voz (PESQ-WB, STOI) se calculan a 16 kHz solo sobre los clips de VCTK; la comparativa con codecs a 24 kHz usa metricas a 44,1 kHz que incluyen la banda de 12-22 kHz y favorecen a los codecs full-band, por lo que las cifras no son directamente intercambiables con benchmarks publicados de otros codecs.
- El RTF publicado (0,078) se midio en una unica GPU (RTX 4060) y con batch 1; no hay datos de latencia ni throughput en otros entornos.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta, y el codigo de referencia se menciona pero no se enlaza en la informacion disponible; el soporte y mantenimiento del proyecto no estan garantizados.
- La licencia MIT cubre el tokenizador, pero el vocoder BigVGAN-v2 se distribuye bajo su propia licencia en el repositorio de NVIDIA; conviene revisarla antes de uso comercial.
- Riesgo de artefactos en la reconstruccion limitado a los datos de la comparativa (mel L1 de 0,385 en waveform a 1,754 kbps); no hay documentacion sobre alucinacion o artefactos especificos por tipo de audio.

## Enlaces

- Hugging Face: https://huggingface.co/unamedai/Kate-tokenizer
- Vocoder BigVGAN-v2: https://huggingface.co/nvidia/BigVGAN_v2_44khz_128band_512x
- Dataset ESC-50: https://huggingface.co/datasets/ashraq/esc50
- Dataset VCTK: https://huggingface.co/datasets/CSTR-Edinburgh/vctk
- Dataset FMA-medium: https://huggingface.co/datasets/philgzl/fma-medium
- Benchmark en imagen (en el repositorio): `tokenizer_benchmark.png`
