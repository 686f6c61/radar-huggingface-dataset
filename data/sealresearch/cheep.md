# Sealresearch/cheep

## Resumen

cheep es un modelo de reconocimiento automático del habla (ASR) de 151 MB desarrollado por Sealresearch, que consiste en una versión reempaquetada del modelo ternario parakeet-redux de Moondream, a su vez una cuantización de 1,58 bits del parakeet-tdt-0.6b-v3 de NVIDIA. La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), con aproximadamente 149 millones de parámetros de pesos completos según los metadatos del Hub.

El modelo no introduce cambios en la arquitectura, el tokenizador ni los códigos ternarios del modelo base: se limita a recomprimir las escalas y matrices densas en formatos de 8 bits y a reorganizar los tensores por capa, reduciendo el tamaño del fichero de 177,8 MB a 151,0 MB sin reentrenamiento. Su relevancia radica en que permite transcripción en tiempo real en dispositivos de recursos limitados (CPU x86-64, GPU NVIDIA, teléfonos ARM64 con GPU Adreno) mediante el runtime en Rust shearwater, con un rendimiento en tiempo real de hasta 183x en CPU de escritorio y 45x en teléfono.

La licencia es CC-BY-4.0 y hereda el soporte de 25 idiomas europeos del modelo base, aunque solo el inglés ha sido medido en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 149.190.327 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1,6 bits por peso) en códigos; escalas en 8 bits con ancla por fila; matrices densas en int8 con escala f32 por fila |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (formato específico para el runtime shearwater) |

## Arquitectura y entrenamiento

cheep es una cuantización del parakeet-redux de Moondream, que a su vez es una versión ternaria de 1,58 bits del parakeet-tdt-0.6b-v3 de NVIDIA. La arquitectura FastConformer con decodificador TDT no ha sido modificada respecto al modelo base; tampoco el tokenizador ni los códigos ternarios (120,8 MB, idénticos al original). Los cambios introducidos por Sealresearch afectan únicamente a la representación de los pesos: las escalas (una por fila y 128 columnas) pasan de fp16 a un código de 8 bits por grupo bajo un ancla de 8 bits por fila, con una desviación inferior al 1,1% en todos los grupos salvo el 0,003%; las matrices densas (subsampling output, ambas proyecciones, embedding, LSTM y joint) pasan de fp16 a filas int8 con una escala f32 por fila; y los tensores se almacenan agrupados por capa en lugar de por tipo de dato, lo que permite al runtime liberar páginas de una capa con precisión.

No hubo reentrenamiento: el conversor `shearwater compact` ejecuta la transformación en aproximadamente un segundo. La cabeza VAD se elimina porque ningún componente la lee. El resultado es un fichero de 151,0 MB (27 MB menos que el original) que solo puede ser leído por el runtime shearwater, escrito en Rust específicamente para este checkpoint, y que no es compatible con Photon, NeMo ni Transformers.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, con decodificación TDT.
- Transcripción en tiempo real en CPU x86-64, GPU NVIDIA y teléfonos ARM64 (CPU o GPU Adreno).
- Ejecución en dispositivo (on-device) con huella de memoria reducida: 45 MB de memoria residente pico en teléfono para una locución de 10,4 s por la ruta GPU.
- Integración mediante el runtime shearwater en Rust, con soporte para Android.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente ASR).
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio generativo.
- No produce etiquetas de hablante (speaker labels).

## Casos de uso

- Transcripción en tiempo real en teléfonos Android: el modelo se ejecuta en la ruta GPU Adreno a 45x tiempo real con 45 MB de memoria pico, lo que permite dictado y subtitulado en directo en dispositivos de gama media sin conexión a la nube.
- Subtitulado de vídeo y audio en directo en escritorio: con 170-183x tiempo real en un Ryzen 7 7800X3D de 16 hilos y latencias p50/p90 de 32-35/77-85 ms, es adecuado para pipelines de subtitulado casi instantáneo.
- Transcripción offline en servidores sin GPU: la ruta CPU x86-64 mantiene el mismo WER que la ruta CUDA (2,60-2,62% en test-clean, 5,07-5,11% en test-other), por lo que puede desplegarse en infraestructura solo-CPU.
- Aplicaciones de accesibilidad en dispositivo: la huella de 45 MB y el soporte de 25 idiomas permiten integrar dictado y lectura de voz en aplicaciones móviles con requisitos estrictos de privacidad y sin llamadas a API externas.
- Procesamiento por lotes de archivos de audio en Rust: el runtime shearwater permite embeber el modelo en servicios escritos en Rust para transcripción masiva de grabaciones con bajo consumo de memoria.
- Integración en dispositivos embebidos ARM64: la ruta CPU-only en teléfono rinde 28,3-28,6x tiempo real, suficiente para transcripción diferida en dispositivos sin GPU utilizable.
- Evaluación e investigación en cuantización extrema: el modelo sirve como referencia reproducible para estudiar el impacto de la cuantización ternaria e int8 en ASR, con WER medido frente al original en los mismos backends.

## Benchmarks y rendimiento

Los datos de precisión proceden de la model card y comparan cheep con el fichero original parakeet-redux en el mismo backend, con un normalizador ligero (minúsculas y eliminación de puntuación), por lo que no son cifras del Open ASR Leaderboard.

| Backend | test-clean WER (%) | test-other WER (%) |
|---|---|---|
| CUDA (original / cheep) | 2,62 / 2,62 | 5,10 / 5,10 |
| CPU x86-64 (original / cheep) | 2,60 / 2,62 | 5,07 / 5,11 |
| Teléfono, GPU (cheep) | 2,12 | no disponible |
| Teléfono, CPU only (cheep) | 2,13 | no disponible |
| Teléfono, caché empaquetada (cheep) | 2,17 | no disponible |

En teléfono, el fichero original obtiene 2,13% (GPU), 2,17% (CPU only) y 2,13% (caché empaquetada) sobre 245 locuciones de test-clean; las diferencias equivalen a dos palabras en cualquier dirección. El +0,04 de la CPU x86 en test-other está dentro de la dispersión del backend.

Rendimiento en tiempo real (segundos de audio por segundo de reloj, una locución a la vez, LibriSpeech test-clean):

| Plataforma | cheep | parakeet-redux |
|---|---|---|
| CPU escritorio, 16 hilos (dos ejecuciones) | 169,8x, 183,3x | 166,0x, 185,8x |
| Teléfono, GPU Adreno (dos ejecuciones) | 45,2x, 44,0x | 42,0x, 42,2x |
| Teléfono, CPU only | 28,6x, 28,3x | 26,6x, 25,0x |
| Teléfono, pesos en GPU | 41,6x, 42,0x | no disponible |

Latencias p50/p90 en CPU de escritorio: 35/85 ms y 32/77 ms para cheep; 35/86 ms y 31/76 ms para el original. En teléfono por GPU: 149/358 ms. Como referencia del README de shearwater, el original mide 184x en CPU (211x con `--high-priority`) y 900x en CUDA (RTX 5070); la ruta CUDA no se volvió a cronometrar con cheep.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero pesa 151,0 MB; la memoria residente pico medida en teléfono es de 45 MB para una locución de 10,4 s por la ruta GPU (54 MB para el original).
- GPU recomendadas: NVIDIA con backend CUDA (el runtime reporta 900x tiempo real en una RTX 5070 con el fichero original); en móvil, GPU Adreno (probado en Snapdragon 8+ Gen 1).
- Cabe en GPU de consumo: sí, el tamaño de 151 MB permite ejecutarlo en cualquier GPU NVIDIA moderna; no se han publicado mediciones específicas en RTX 4090.
- CPU: x86-64 con backend CPU (medido en Ryzen 7 7800X3D, 16 hilos, a 170-183x tiempo real); ARM64 en teléfono a 28x tiempo real solo con CPU.
- Opciones de despliegue: exclusivamente el runtime shearwater (Rust), con soporte para x86-64, NVIDIA CUDA y ARM64/Android. No es compatible con vLLM, llama.cpp, Ollama, TGI, NeMo, Photon ni Transformers.
- Latencia y throughput: p50/p90 de 32-35/77-85 ms en CPU de escritorio; 149/358 ms en teléfono por GPU. Los teléfonos se calientan: tras unos 30 minutos de transcripción continua la ruta CPU cae aproximadamente un tercio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean / test-other | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cheep | 149,19 M (metadatos) | no disponible | 2,62% / 5,10% (CUDA) | CC-BY-4.0 | Hugging Face, solo runtime shearwater |
| parakeet-redux | no disponible | no disponible | 2,62% / 5,10% (CUDA) | no disponible en esta ficha | Hugging Face, runtime shearwater |
| parakeet-tdt-0.6b-v3 | 0,6 B (según nombre) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (NVIDIA) |

cheep y parakeet-redux comparten exactamente la misma precisión y velocidad en los backends medidos; la diferencia es el tamaño del fichero (151,0 MB frente a 177,8 MB) y el formato de almacenamiento. Frente a parakeet-tdt-0.6b-v3 en precisión completa, la model card remite a las mediciones de Moondream en su propia tarjeta y no vuelve a medir la brecha; en 9 condiciones de ruido MUSAN, el modelo ternario obtiene 9,04% frente al 6,72% del modelo de precisión completa.

## Limitaciones y advertencias

- Solo se ha medido inglés; el comportamiento en los otros 24 idiomas se hereda del modelo base y no está verificado en esta ficha.
- En audio con ruido, el modelo ternario es más débil que el de precisión completa: 9,04% frente a 6,72% en 9 condiciones MUSAN según la tarjeta de Moondream.
- No produce etiquetas de hablante y puede omitir o inventar nombres poco frecuentes.
- El formato de pesos es específico del runtime shearwater: no es un fichero intercambiable con Photon, NeMo ni Transformers. Para el formato original debe usarse parakeet-redux.
- La licencia CC-BY-4.0 exige atribución y listar los cambios; el uso comercial está permitido con esas condiciones.
- En teléfonos, el rendimiento sostenido cae aproximadamente un tercio tras unos 30 minutos de transcripción continua por calentamiento.
- La cabeza VAD se ha eliminado del fichero; ningún componente la lee, pero implica que el modelo no incluye detección de actividad de voz propia.
- No se han publicado mediciones de la ruta CUDA con cheep; las cifras de 900x corresponden al fichero original.

## Enlaces

- Hugging Face: https://huggingface.co/Sealresearch/cheep
- Modelo base parakeet-redux: https://huggingface.co/moondream/parakeet-redux
- Modelo original NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime shearwater: https://github.com/Sealresearch/shearwater
