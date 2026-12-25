# quickasr/Qwen3-ASR-0.6B-GGUF

## Resumen

Qwen3-ASR-0.6B-GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, publicada por el usuario quickasr. Se trata de un modelo de 596.049.920 parámetros (~0,6B) orientado a transcripción de voz, con soporte tanto para procesamiento offline de ficheros de audio como para transcripción en streaming con baja latencia.

La cuantización reduce las matrices de pesos del decodificador a Q8_0 (enteros de 8 bits con una escala por cada 32 pesos), mantiene las embeddings de tokens en BF16 y conserva el codificador de audio en BF16 en un fichero `mmproj` separado. Según el autor, la precisión de transcripción es equivalente a la de los pesos originales, con un uso de memoria de 1,5 GB en CPU frente a 2,2 GB del modelo BF16, y una mejora de velocidad del 4-15%.

Es relevante porque permite ejecutar un modelo ASR moderno en hardware de consumo (CPU o GPU, incluido Metal en macOS) mediante quickasr o llama.cpp, con latencia de streaming en torno a 1-1,5 segundos, lo que habilita casos como subtitulado en directo o transcripción en tiempo real sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer + codificador de audio multimodal (formato GGUF compatible con llama.cpp/mmproj) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 para matrices del decodificador; BF16 para embeddings de tokens y codificador de audio |
| Idiomas soportados | No disponible en metadatos; la model card reporta evaluación en chino, ingles, japones, coreano, aleman, espanol y frances |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-ASR-0.6B-Q8_0.gguf` y `mmproj-Qwen3-ASR-0.6B-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-ASR-0.6B, un sistema de reconocimiento de voz de ~0,6B parámetros de la familia Qwen3. La cuantización publicada mantiene dos componentes: un decodificador de pesos Q8_0 (785 MB) y un codificador de audio en BF16 (379 MB) expuesto como fichero `mmproj`, ambos necesarios para la inferencia. Las embeddings de tokens permanecen en BF16 porque también actúan como capa de salida; el `lm_head` duplicado del fichero original se omite y se reutilizan las embeddings en su lugar para evitar el deterioro de la distribución de probabilidades en tokens casi empatados.

No se dispone de detalles sobre la composición del dataset de entrenamiento, el número de tokens ni el uso de técnicas de alineación como RLHF o DPO en la información proporcionada. La model card indica que el modelo escribe primero el idioma detectado (formato `language English<asr_text>`) y después la transcripción, lo que sugiere soporte nativo de identificación de idioma.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo offline sobre ficheros de audio.
- Transcripción en streaming con chunks de 2 segundos y salida en líneas JSON con texto confirmado y provisional.
- Identificación y etiquetado del idioma antes de la transcripción.
- Soporte multilingüe: la model card reporta evaluación en chino, inglés, japonés, coreano, alemán, español y francés.
- Entrada de audio a 16 kHz mono (s16le o WAV por stdin en modo live).
- Compatible con llama.cpp mediante `llama-mtmd-cli` con fichero `mmproj`.
- Ejecución en CPU y GPU (Metal en macOS, Vulkan en otras plataformas).
- No se mencionan capacidades de tool calling ni de agentes.

## Casos de uso

- Subtitulado en directo de livestreams, vídeos y llamadas: el modo `--stream` con `--stream-json` produce texto provisional y confirmado con latencia mediana de 1,1-1,5 s, adecuado para captions en tiempo real (el autor lo usa en livesub).
- Transcripción offline de grabaciones: procesa audio a 17,9x (CPU) y 27,0x (GPU) en tiempo real sobre un Apple M1 Pro, permitiendo transcribir una hora de audio en unos pocos minutos.
- Aplicaciones de escritorio con hardware de consumo: al necesitar 1,3-1,5 GB de memoria, cabe en portátiles sin GPU dedicada mediante quickasr o llama.cpp.
- Pipelines de transcripción por lotes en servidor: la ejecución en CPU con 17,9x de velocidad permite procesar volúmenes moderados sin GPU.
- Reconocimiento multilingüe con detección de idioma: la etiqueta `language X` permite enrutar o clasificar contenido en varios idiomas en una sola pasada.
- Integración en flujos de accesibilidad (subtítulos para vídeos o reuniones): el formato JSON con texto provisional facilita la actualización incremental de subtítulos en interfaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta tasas de error específicas de ASR en streaming (GPU, chunks de 2 s, idioma fijado):

| Idioma / Dataset | Original (BF16) | Q8_0 |
|---|---|---|
| Inglés, LibriSpeech (WER) | 3,2% | 3,2% |
| Chino, AISHELL-1 (CER) | 1,9% | 1,9% |
| Japonés conversacional, 93 min (CER) | 14,3% | 14,3% |
| Alemán, FLEURS (WER) | 6,8% | 5,9% |
| Español, FLEURS (WER) | 6,1% | 6,1% |
| Francés, FLEURS (WER) | 10,0% | 9,9% |
| Japonés, FLEURS (CER) | 9,5% | 9,5% |
| Coreano, FLEURS (CER) | 4,9% | 5,3% |
| Chino, FLEURS (CER) | 10,1% | 10,1% |

Rendimiento de inferencia en Apple M1 Pro (16 GB, quickasr) sobre un audio de 119 s:

| | Offline | `--stream` | Latencia en vivo (CN/EN) | Memoria |
|---|---|---|---|---|
| Q8_0, CPU | 17,9x | 4,5x | 1,29 / 1,53 s | 1,5 GB |
| Q8_0, GPU | 27,0x | 9,4x | 1,09 / 1,31 s | 1,3 GB |

Los pesos originales BF16 requieren 2,2 GB en CPU y 1,6 GB en GPU.

## Requisitos de hardware

- VRAM/memoria: ~1,3 GB en GPU y ~1,5 GB en CPU para Q8_0 en streaming, modelo incluido; los pesos originales BF16 requieren 2,2 GB en CPU y 1,6 GB en GPU.
- Compatible con GPUs de consumo: los requisitos de memoria son lo bastante bajos para cualquier GPU con 2 GB de VRAM o superior, aunque la model card no enumera modelos concretos.
- Ejecución en Apple Silicon mediante Metal (medido en Apple M1 Pro de 16 GB).
- Despliegue con quickasr 0.8.0+ (`npm install -g quickasr` o compilación desde fuente) y con llama.cpp (`llama-mtmd-cli`, probado en el commit `868803e`).
- En quickasr, `--device gpu` activa Metal en macOS y Vulkan en otras plataformas.
- Latencia y throughput: 17,9x/27,0x en offline y 4,5x/9,4x en streaming (CPU/GPU) sobre M1 Pro; latencia mediana en vivo de 1,09-1,53 s según dispositivo e idioma.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| quickasr/Qwen3-ASR-0.6B-GGUF (Q8_0) | 596 M | GGUF (Q8_0 + mmproj BF16) | Apache-2.0 | 1,3-1,5 GB de memoria, streaming nativo con quickasr |
| Qwen/Qwen3-ASR-0.6B (original) | 596 M | BF16 | Apache-2.0 | 1,6-2,2 GB de memoria, 4-15% más lento según el autor |
| Otros modelos ASR de tamano similar | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Los metadatos de Hugging Face no declaran idiomas soportados; los idiomas reportados provienen de las evaluaciones de la model card y podrían no cubrir todos los casos.
- Las tasas de error en japonés conversacional (CER 14,3%) y en FLEURS de francés (WER ~10%) y chino (CER ~10,1%) son notablemente superiores a las de inglés y chino AISHELL, por lo que la precisión varía mucho según idioma y dominio.
- En streaming se observan ligeras diferencias de cuantización en coreano (CER 4,9% original frente a 5,3% Q8_0) y mejoras en alemán (6,8% frente a 5,9%).
- La latencia en vivo depende del hardware (1,09-1,53 s en M1 Pro) y de los chunks de 2 s; no hay datos de latencia en GPUs de servidor.
- El modelo requiere ambos ficheros (`Qwen3-ASR-0.6B-Q8_0.gguf` y `mmproj-Qwen3-ASR-0.6B-BF16.gguf`); usar solo uno no funciona.
- La cuantización modifica los pesos originales; aunque el autor reporta paridad de precisión en sus pruebas, conviene validar en el dominio propio.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/quickasr/Qwen3-ASR-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio quickasr: https://github.com/nexustar/quickasr
- Repositorio livesub: https://github.com/nexustar/livesub
- Documentación de rendimiento: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
