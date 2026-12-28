# unamedai/Kate-tokenizer

## Resumen

KateSRCodec-44k es un tokenizador de audio neural de banda completa a 44,1 kHz que codifica audio en una secuencia de tokens discretos y lo reconstruye a 1754 bits por segundo. Lo desarrolla el autor unamedai y se publica en Hugging Face bajo el ID unamedai/Kate-tokenizer, con licencia MIT. Resuelve el problema de comprimir audio (voz, música y sonido ambiental) a una tasa extremadamente baja preservando la calidad espectral necesaria para un vocodificador de alta fidelidad: decodifica a un espectrograma log-mel de 128 bandas que pasa por el vocodificador congelado NVIDIA BigVGAN-v2 de 122M de parámetros para sintetizar la forma de onda.

El componente entrenable tiene 32,07M de parámetros y el repositorio ocupa 0,4 GB. Su innovación principal es conseguir alrededor de 402 veces de compresión frente a PCM mono a 16 bits y 44,1 kHz, con un error de reconstrucción espectral inferior al de códecs neurales como EnCodec, Mimi o SNAC en puntos de operación comparables, todo con una sola codebook de 16384 códigos (14 bits por token) y una arquitectura convolucional con bloques ConvNeXt y atención axial.

Es relevante porque demuestra que un modelo de decenas de millones de parámetros puede ser competitivo en la frontera tasa-calidad, lo que abre la puerta a despliegue real de códecs neurales en hardware de consumo, tareas de generación de audio basadas en tokens y pipelines de compresión de audio de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador/decodificador 2D convolucional de 4 etapas sobre log-mel con bloques ConvNeXt y atención axial; cuantizador VQ esférico de codebook único con actualizaciones EMA y revival de códigos muertos |
| Parametros totales | 32.630.081 (32,07M) en el tokenizador; el vocodificador BigVGAN-v2 de 122M va congelado y fuera del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto). Rejilla latente: 16 celdas de frecuencia por fotograma, paso temporal 11; 7,8303 fotogramas/s; 125,2841 tokens/s |
| Tipos de cuantizacion | Cuantizador VQ de 16384 códigos, 14 bits por token; inferencia del vocodificador en fp16 opcional (--vocoder-half). No disponible la lista de formatos de cuantización de pesos |
| Idiomas soportados | No disponible (modelo de audio independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, mejor checkpoint en el paso 115000), config.json y contenedor de tokens .kcd con cabecera de 21 bytes |

Otros datos técnicos: frecuencia de muestreo 44,1 kHz mono de banda completa (0-22,05 kHz); front-end mel de 128 bandas con n_fft=2048, win_length=2048 y hop_length=512; tasa de bits de 1754,0 bit/s (1,754 kbps); compresión aproximada de 402 veces frente a PCM mono a 16 bits y 44,1 kHz.

## Arquitectura y entrenamiento

El codificador y el decodificador son redes convolucionales 2D de cuatro etapas que operan sobre el espectrograma log-mel de 128 bandas, combinando bloques ConvNeXt con mecanismos de atención axial. La rejilla latente resultante tiene 16 celdas de frecuencia por fotograma (128/8) con un paso temporal de 11, lo que da 7,8303 fotogramas por segundo y 125,2841 tokens por segundo. La cuantización emplea un VQ esférico de codebook único de 16384 códigos con actualizaciones por media móvil exponencial y mecanismo de revival de códigos muertos. El decodificador produce el espectrograma mel esperado por el vocodificador congelado nvidia/BigVGAN_v2_44khz_128band_512x, que sintetiza la forma de onda.

El entrenamiento se realizó durante 120.000 pasos con un objetivo de reconstrucción compuesto por pérdida L1 de log-mel por sub-bandas, pérdida de detalle espectrotemporal, pérdida de energía de amplitud, un objetivo compuesto de calidad mel (convergencia espectral, envolvente multiescala y forma espectral) y un discriminador mel 2D con normalización espectral, pérdidas hinge y feature-matching. Los datos mezclan voz, música y audio ambiental de tres conjuntos: ashraq/esc50 (ESC-50), CSTR-Edinburgh/vctk (VCTK) y philgzl/fma-medium (FMA-medium). El checkpoint publicado corresponde al mejor punto de la ejecución, en el paso 115.000, con la codebook final de 16384 códigos. No se menciona entrenamiento por RLHF ni DPO, propio de modelos de texto, ni decodificación especulativa.

## Capacidades

- Codificación de audio general a 44,1 kHz en tokens discretos a 125,28 tokens/s y 1,754 kbps.
- Reconstrucción de espectrograma log-mel de 128 bandas para el vocodificador BigVGAN-v2.
- Funcionamiento con voz (VCTK), música (FMA-medium) y sonido ambiental (ESC-50).
- Modo de ida y vuelta (--roundtrip) que codifica a un fichero .kcd, decodifica y devuelve métricas de reconstrucción.
- Cuantización de una sola codebook de 16384 códigos, adecuada para modelado generativo sobre tokens.
- Inferencia del vocodificador en fp16 en CUDA mediante --vocoder-half.
- No tiene capacidades de texto, razonamiento, código, tool calling, visión ni agentes.

## Casos de uso

- Compresión de voz para almacenamiento y transmisión: codificar grabaciones de voz a 1,754 kbps reduce el tamaño unas 402 veces frente a PCM, útil en archivos históricos, transcripciones con audio asociado o comunicaciones de bajo ancho de banda.
- Generación musical condicionada por tokens: al tokenizar música de FMA-medium en una secuencia discreta de una codebook, el modelo sirve como front-end para entrenar modelos autorregresivos o transformers sobre tokens de audio.
- Investigación en modelado de audio: la tasa de 125,28 tokens/s y una codebook única simplifican el diseño de modelos generativos frente a códecs multicodebook como Mimi o DAC.
- Etiquetado y análisis de audio ambiental: representaciones tokenizadas de clip de ESC-50 permiten pipelines de clasificación o detección de eventos sobre tokens discretos.
- Reconstrucción de alta fidelidad para vocodificadores: el modelo sirve como etapa de decodificación de un sistema de síntesis que ya use BigVGAN-v2 a 44 kHz y quiera reducir su tasa de bits.
- Prototipado en hardware de consumo: con 32,07M de parámetros y RTF de 0,075 en una RTX 4060 (incluyendo el vocodificador en fp16), cabe en GPU de gama media para experimentos de codificación de audio en tiempo casi real.
- Evaluación comparativa de códecs: reproduce los benchmarks de la model card sobre clips de 4 segundos con PESQ-WB, STOI y MR-STFT para comparar alternativas en el mismo punto de operación.

## Benchmarks y rendimiento

Resultados sobre 125 clips de 4 segundos fuera de entrenamiento (64 de voz VCTK, 32 de música FMA-medium y 29 ambientales de ESC-50), a 44,1 kHz; PESQ-WB y STOI se calculan a 16 kHz solo en los clips de voz. RTF es tiempo de codificación más decodificación dividido por la duración del audio, batch 1 en una RTX 4060 tras el arranque en caliente, e incluye el vocodificador BigVGAN-v2 en fp16 para Kate.

| Modelo (punto de operacion) | Bitrate (kbps) | Tok/s | Params (M) | RTF ↓ | Mel L1 onda ↓ | Mel L1 codec ↓ | Perf / 1M params·kbps ↑ | PESQ-WB ↑ | STOI ↑ | MR-STFT ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| KateSRCodec-44k (ours) | 1,75 | 125 | 32,07 | 0,075 | 0,374 | 0,340 | 47,50 | 2,448 | 0,903 | 1,396 |
| Mimi (16 codebooks) | 2,20 | 200 | 79,31 | 0,022 | 0,926 | 0,926 | 6,19 | 2,795 | 0,908 | 2,883 |
| EnCodec 24 kHz | 3,00 | 300 | 14,85 | 0,012 | 0,942 | 0,942 | 23,83 | 2,265 | 0,877 | 2,916 |
| DAC 24 kHz (4 codebooks) | 3,00 | 300 | 74,71 | 0,018 | 0,814 | 0,814 | 5,48 | 2,483 | 0,902 | 2,746 |
| DAC 44 kHz (4 de 9 codebooks) | 3,45 | 345 | 76,65 | 0,030 | 0,423 | 0,423 | 8,95 | 2,946 | 0,921 | 1,194 |
| SNAC 32 kHz | 1,88 | 156 | 54,55 | 0,019 | 0,558 | 0,558 | 17,52 | 2,561 | 0,905 | 1,882 |
| WavTokenizer 75 tok/s | 0,90 | 75 | 71,75 | 0,012 | 0,796 | 0,796 | 19,44 | 2,367 | 0,898 | 2,811 |

Notas de la model card: los parámetros de Kate excluyen el vocodificador BigVGAN-v2 congelado. La métrica Perf / 1M params·kbps es 1000 / (Mel L1 onda × parámetros del tokenizador en M × bitrate en kbps), mayor es mejor. El texto que acompaña a la tabla cita un Mel L1 de 0,385 (0,364 voz, 0,414 música, 0,397 ambiente) y una eficiencia de 46,20, mientras que la tabla numera 0,374 y 47,50; la discrepancia figura en la propia model card. DAC 44 kHz supera a Kate en 7,75 kbps (0,323) y logra mejor PESQ-WB, STOI y MR-STFT, pero a casi el doble de bitrate.

## Requisitos de hardware

- Parámetros: 32,07M entrenables más 122M del vocodificador BigVGAN-v2 congelado.
- VRAM estimada: no disponible de forma explícita; con 154M de parámetros totales, la inferencia en fp32 ocuparía aproximadamente 0,6 GB solo de pesos, y en fp16 del vocodificador, menos. Se recomienda al menos 4 GB de VRAM para trabajar con holgura.
- GPU recomendadas: el fabricante reporta RTF de 0,075 en una RTX 4060 (batch 1, tras calentar, con vocodificador en fp16), lo que indica que corre cómodamente en GPU de consumidor reciente. No hay datos publicados para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumidor: sí, al menos en RTX 4060 según el RTF observado; el modelo también puede ejecutarse en CPU, aunque no se dan cifras.
- Opciones de despliegue: no se usa una clase estándar de transformers; se emplea code personalizado (katesrcodec.py, encode_audio.py) con el checkpoint model.safetensors y el vocodificador de nvidia/BigVGAN_v2_44khz_128band_512x. No hay soporte documentado para vLLM, llama.cpp u Ollama, propios de texto.
- Latencia y throughput: RTF de 0,075 en RTX 4060 con vocodificador fp16 incluido; throughput de 125,28 tokens/s por definición del modelo.

## Comparativa con modelos similares

| Modelo | Params (M) | Bitrate (kbps) | Tok/s | Mel L1 onda ↓ | PESQ-WB ↑ | Licencia |
|---|---:|---:|---:|---:|---:|---|
| KateSRCodec-44k | 32,07 | 1,75 | 125 | 0,374 | 2,448 | MIT |
| Mimi (16 codebooks) | 79,31 | 2,20 | 200 | 0,926 | 2,795 | no disponible en la informacion proporcionada |
| EnCodec 24 kHz | 14,85 | 3,00 | 300 | 0,942 | 2,265 | no disponible en la informacion proporcionada |
| DAC 44 kHz (4 de 9) | 76,65 | 3,45 | 345 | 0,423 | 2,946 | no disponible en la informacion proporcionada |
| SNAC 32 kHz | 54,55 | 1,88 | 156 | 0,558 | 2,561 | no disponible en la informacion proporcionada |
| WavTokenizer 75 tok/s | 71,75 | 0,90 | 75 | 0,796 | 2,367 | no disponible en la informacion proporcionada |

La licencia de los competidores no está detallada en la información disponible. En la comparativa, Kate destaca en error espectral a bajo bitrate y en eficiencia por parámetro y bitrate; DAC 44 kHz tiene mejores métricas perceptuales de voz (PESQ-WB 2,946 y STOI 0,921) pero a casi el doble de bitrate y más del doble de parámetros; EnCodec 24 kHz tiene menos parámetros pero peor error espectral y menor calidad de voz.

## Limitaciones y advertencias

- El vocodificador BigVGAN-v2 no está incluido en el repositorio: sin descargar nvidia/BigVGAN_v2_44khz_128band_512x congelado no hay síntesis de forma de onda.
- No se integra con la API estándar de transformers; requiere el código personalizado del proyecto (katesrcodec.py y encode_audio.py), lo que complica el despliegue en producción.
- El README menciona un comando de descarga con el ID unamedai/Kate-tokenizer-preview, distinto del ID del repositorio (unamedai/Kate-tokenizer): hay que verificar la referencia antes de automatizar descargas.
- La model card tiene una inconsistencia numérica: el texto cita Mel L1 0,385 y eficiencia 46,20, mientras la tabla muestra 0,374 y 47,50.
- La calidad perceptual de voz es inferior a la de DAC 44 kHz (PESQ-WB 2,448 frente a 2,946; STOI 0,903 frente a 0,921), por lo que en aplicaciones centradas en inteligibilidad puede no ser la mejor elección.
- No se documentan sesgos por acento, idioma o tipo de hablante, ni evaluación específica fuera de los tres conjuntos de entrenamiento; la generalización a audio de dominio distinto está sin verificar.
- No hay datos sobre licencias de los conjuntos de entrenamiento (ESC-50, VCTK, FMA-medium) ni sobre restricciones derivadas de ellos; la licencia del modelo es MIT, pero conviene revisar las condiciones de uso comercial de los datos fuente.
- No se reportan resultados en GPU de datacenter ni en CPU, ni métricas de consumo de memoria.
- El modelo no genera audio desde texto: solo tokeniza y reconstruye audio existente.
- Al ser un modelo reciente con 94 descargas y 0 likes, la comunidad y la documentación de terceros son mínimas, por lo que el soporte es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unamedai/Kate-tokenizer
- Vocodificador requerido: https://huggingface.co/nvidia/BigVGAN_v2_44khz_128band_512x
- Dataset ESC-50: https://huggingface.co/datasets/ashraq/esc50
- Dataset VCTK: https://huggingface.co/datasets/CSTR-Edinburgh/vctk
- Dataset FMA-medium: https://huggingface.co/datasets/philgzl/fma-medium
- Git del proyecto, paper o demo independiente: no disponible en la información proporcionada
