# quickasr/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B-GGUF es una cuantizacion en formato GGUF (Q8_0) del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Alibaba Qwen, publicada por el usuario quickasr el 25 de diciembre de 2026. El modelo resuelve transcripcion de audio a texto en 1.720.574.976 parametros (aproximadamente 1,72 mil millones), con soporte de streaming en tiempo real y transcripcion por lotes.

La publicacion resulta relevante porque reduce el requisito de memoria de 5,8 GB en CPU y 4,1 GB en GPU (pesos BF16 originales) a 3,2 GB y 2,8 GB respectivamente, y mejora la velocidad entre un 9 % y un 30 % respecto al original. Los ficheros siguen el formato de llama.cpp, por lo que funcionan tanto con el runtime quickasr como con llama.cpp, y permiten ejecutar ASR de calidad sobre hardware de consumo (por ejemplo, un Apple M1 Pro de 16 GB).

El modelo tiene licencia Apache-2.0, heredada del modelo base, y se distribuye en dos ficheros que deben usarse conjuntamente: un decodificador cuantizado a Q8_0 (2,1 GB) y un codificador de audio en BF16 (642 MB, fichero `mmproj`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal ASR (decodificador de texto + codificador de audio) con formato de pesos GGUF en disposicion llama.cpp |
| Parametros totales | 1.720.574.976 (aprox. 1,72 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (matrices del decodificador: enteros de 8 bits, una escala por cada 32 pesos); embeddings de tokens y capa de salida en BF16; codificador de audio en BF16 |
| Idiomas soportados | No listado oficialmente en metadatos; la model card cita evaluacion en japones, chino (mandarin y cantonés), ingles, aleman, espanol, frances y coreano. El modelo escribe primero el idioma detectado en la salida |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: decodificador `Qwen3-ASR-1.7B-Q8_0.gguf` de 2,1 GB y `mmproj-Qwen3-ASR-1.7B-BF16.gguf` de 642 MB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-ASR-1.7B (revision `7278e1e70fe206f11671096ffdd38061171dd6e5`), un transformer de reconocimiento automatico del habla con un codificador de audio y un decodificador de texto. La cuantizacion de quickasr aplica Q8_0 (enteros de 8 bits con una escala por cada 32 pesos) unicamente a las matrices de pesos del decodificador. Los embeddings de tokens permanecen en BF16 porque funcionan tambien como capa de salida: una capa de salida a 8 bits invierte tokens casi empatados; el fichero fuente almacena la capa de salida dos veces (`lm_head`, los mismos bytes) y en esta version se omite, usando quickasr y llama.cpp los embeddings de tokens en su lugar. El codificador de audio (fichero `mmproj`) permanece en BF16.

El modelo base procede de Alibaba Qwen; el material disponible en esta ficha no detalla datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF, DPO u otras etapas). La unica innovacion tecnica documentada en esta publicacion es la cuantizacion selectiva descrita arriba, que reduce la memoria de 5,8 GB a 3,2 GB en CPU y de 4,1 GB a 2,8 GB en GPU, y mejora la velocidad entre un 9 % y un 30 %. La base heredada del modelo incluye la capacidad de pasar una pista de audio y transcripcion por streaming en chunks de 2 segundos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en modo offline sobre un fichero de audio (m4a, WAV, etc.).
- Transparencia en streaming: entrada de audio por stdin (16 kHz mono s16le o WAV) y salida JSON lines con texto confirmado (`committed`) y provisional.
- Deteccion de idioma en la propia salida: el modelo escribe el idioma antes de la transcripcion (`language English<asr_text>...`).
- Transcripcion multilingue: evaluado en japones, chino mandarin, cantonés, ingles, aleman, espanol, frances y coreano.
- Soporte de audio de 16 kHz mono en flujo continuo.
- Ejecucion en CPU y en GPU (Metal en macOS, Vulkan en el resto mediante `--device gpu` en quickasr).
- Compatibilidad con llama.cpp via `llama-mtmd-cli` con `--mmproj`, `--audio` y `--temp 0 --jinja`.
- No se documentan capacidades de tool calling, agentes, vision general, matemáticas ni razonamiento puro en la informacion disponible.
- No se documenta soporte de diarizacion de hablantes ni marcas de tiempo a nivel de palabra temporizada.

## Casos de uso

- Subtitulado en directo de retransmisiones y videollamadas: la combinacion quickasr + livesub usa el modelo en modo `--stream` con chunks de 2 s para emitir texto provisional y confirmado en tiempo real; la latencia mediana medida es de 1,23 s (chino) y 1,43 s (ingles) en GPU en Apple M1 Pro, y de 1,77 s / 2,02 s en CPU.
- Generacion de subtitulos bilingues para videos pregrabados: la ejecucion offline sobre un archivo m4a o WAV con `--temp 0` y el idioma explicito da throughput de 9,5x (CPU) y 16,0x (GPU) segundos de audio por segundo sobre una grabacion de 119 s, suficiente para procesar horas de material en minutos en portatil.
- Transcripcion de reuniones y llamadas con alta precision en ingles: con WER de 2,9 % en LibriSpeech (GPU, streaming en chunks de 2 s, idioma fijado) y 3,9 % en aleman, 4,9 % en espanol y 9,4 % en frances en FLEURS, es adecuado para actas y notas de reunion bilingues.
- Procesado de corpus en chino mandarin y cantonés: CER de 1,2 % en AISHELL-1 (mandarin) y 5,5 % en FLEURS (cantonés) en GPU con streaming, util para transcripcion masiva de audios de atencion al cliente o podcasts.
- Transcripcion de conversaciones en japones a nivel de investigacion o producto: CER de 10,8 % en 93 minutos de conversaciones en japones (GPU, streaming, idioma fijado); suficiente para analisis de contenido y no para transcripcion legal literal.
- Despliegue local en CPU sin GPU: con 3,2 GB de memoria pico y 2,1 veces tiempo real en streaming en un Apple M1 Pro, se puede integrar en herramientas de escritorio CLI o en servidores sin acelerador para procesar audio de forma privada, sin salida a la nube.
- Integracion en pipelines de llama.cpp/CLI: el uso de `llama-mtmd-cli` con `--mmproj mmproj-Qwen3-ASR-1.7B-BF16.gguf --audio audio.wav -p "<__media__>" --temp 0 --jinja` permite encajar el modelo en scripts batch ya existentes de procesado de medios.
- Transcripcion de audio para evaluacion automatica de idiomas (ingles coreano): CER de 3,7 % en coreano en FLEURS (chunk de 2 s, GPU, idioma fijado), util para sistemas de correccion de pronunciacion o de subtitulado asistido por maestros.

## Benchmarks y rendimiento

Resultados de error (GPU, streaming, chunks de 2 s, idioma fijado):

| Dataset | Metrica | Q8_0 |
|---|---|---|
| Japones (conversaciones, 93 min) | CER | 10,8 % |
| Chino AISHELL-1 | CER | 1,2 % |
| Ingles LibriSpeech | WER | 2,9 % |
| Aleman FLEURS | WER | 3,9 % |
| Espanol FLEURS | WER | 4,9 % |
| Frances FLEURS | WER | 9,4 % |
| Japones FLEURS | CER | 6,3 % |
| Coreano FLEURS | CER | 3,7 % |
| Chino FLEURS | CER | 9,4 % |
| Cantonés FLEURS | CER | 5,5 % |

Resultados de velocidad y memoria en Apple M1 Pro (16 GB) con quickasr, sobre una grabacion de 119 s:

| Variante | Offline | `--stream` | Latencia en directo (CN/EN) | Memoria |
|---|---|---|---|---|
| Q8_0, CPU | 9,5x | 2,1x | 1,77 / 2,02 s | 3,2 GB |
| Q8_0, GPU | 16,0x | 5,1x | 1,23 / 1,43 s | 2,8 GB |
| Original BF16 (referencia) | — | — | — | 5,8 GB CPU / 4,1 GB GPU |

Notas de comparacion: los pesos originales BF16 con la misma build no se ejecutaron completos; en una build anterior mostraron 11,1 % en las conversaciones en japones y los mismos resultados en AISHELL-1 y LibriSpeech. El modelo 0.6B cuantizado del mismo modo se ejecuto en ambas variantes y puntua como su original. Los numeros y la metodologia estan en `docs/performance.md` del repositorio quickasr.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,2 GB en CPU y 2,8 GB en GPU en modo streaming con Q8_0 (incluyendo el modelo). Los pesos BF16 originales necesitan 5,8 GB en CPU y 4,1 GB en GPU.
- GPU recomendadas: Apple M1 Pro con 16 GB (medicion oficial). No se han publicado mediciones en A100, H100, RTX 4090 ni otras GPU consumer; el codigo soporta Metal en macOS y Vulkan en el resto, por lo que se espera funcionar en cualquier GPU con drivers Metal o Vulkan y memoria disponible superior a ~3 GB, pero no hay cifras verificadas.
- Cabe en GPU de consumo: si, en GPU con al menos ~3 GB disponibles y soporte Metal/Vulkan. El M1 Pro de 16 GB es el unico caso medido.
- Opciones de despliegue: quickasr (0.8.0 o superior, via `npm install -g quickasr` o compilado desde fuente) y llama.cpp (probado en commit `868803e` con `llama-mtmd-cli`).
- Latencia y throughput: en M1 Pro, 9,5x offline y 2,1x en streaming en CPU; 16,0x offline y 5,1x en streaming en GPU. Latencia mediana palabra-a-texto en streaming: 1,77 s / 2,02 s (CPU, chino/ingles) y 1,23 s / 1,43 s (GPU, chino/ingles).
- El codificador de audio y los embeddings permanecen en BF16, por lo que no se pueden reducir mas esos dos componentes sin recompilar nuevo GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Memoria aprox. | Datos de error publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quickasr/Qwen3-ASR-1.7B-GGUF (Q8_0) | 1,72 mil millones | GGUF (decoder Q8_0, audio BF16) | 3,2 GB CPU / 2,8 GB GPU | CER 1,2 % AISHELL-1; WER 2,9 % LibriSpeech | Apache-2.0 | Hugging Face |
| quickasr/Qwen3-ASR-0.6B-GGUF | no disponible en esta ficha | GGUF | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-ASR-1.7B (original BF16) | 1,72 mil millones | safetensors (formato original) | 5,8 GB CPU / 4,1 GB GPU | 11,1 % conversaciones en japones (build anterior); AISHELL-1 y LibriSpeech iguales | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos frente a otras familias ASR (Whisper, Parakeet, etc.) en la informacion proporcionada, ni de especificaciones del modelo 0.6B mas alla de que su cuantizacion puntua igual que su original.

## Limitaciones y advertencias

- Riesgo de alucinacion: los modelos ASR suelen inventar texto en silencios, ruido o musica; no se documenta ninguna mitigacion especifica en esta publicacion.
- Los pesos han sido modificados (cuantizacion): la precision puede diferir ligeramente respecto al original BF16; solo se han publicado resultados para Q8_0.
- La capa de salida (`lm_head`) se ha eliminado porque duplicaba los embeddings de tokens; las herramientas que esperen explicitamente `lm_head` en el GGUF pueden fallar.
- Los ficheros son dos y ambos son obligatorios: sin el `mmproj` en BF16 el modelo no puede procesar audio.
- La model card no indica la longitud de contexto del modelo ni la lista oficial de idiomas soportados en los metadatos; la lista de idiomas es la observada en las evaluaciones.
- Los datos de latencia y throughput se han medido solo en Apple M1 Pro con 16 GB; no hay mediciones en GPU x86 ni en servidor.
- El bloqueo de idioma (`language ...`) altera el comportamiento: la evaluacion se realizo con idioma fijado. En streaming con chunks de 2 s el error es mayor que offline en algunos idiomas (p. ej. frances 9,4 %, japones conversacional 10,8 %); para uso de transcripcion literal en esos idiomas puede haberse de considerar ejecucion offline.
- Licencia Apache-2.0: uso comercial permitido segun la licencia del modelo base, sin restricciones adicionales indicadas por quickasr. Se recomienda revisar los terminos del modelo base Qwen/Qwen3-ASR-1.7B para detalles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; la version 0.8.0 de quickasr y el commit `868803e` de llama.cpp son los unicos entornos probados.
- La model card menciona etiquetas think de forma indirecta en la salida con `--temp 0 --jinja`; su efecto exacto en la salida del modelo no se describe con detalle.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/quickasr/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Runtime quickasr: https://github.com/nexustar/quickasr
- Aplicacion livesub: https://github.com/nexustar/livesub
- Resultados y metodologia de rendimiento: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
- Comparativa de cuantizacion del modelo 0.6B: https://huggingface.co/quickasr/Qwen3-ASR-0.6B-GGUF
