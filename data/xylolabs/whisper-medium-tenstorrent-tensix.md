# Xylolabs/whisper-medium-Tenstorrent-Tensix

## Resumen
`Xylolabs/whisper-medium-Tenstorrent-Tensix` es una version cuantizada de `openai/whisper-medium` (769 M de parametros) empaquetada en tiles Tensix para NPUs de Tenstorrent (arquitectura Blackhole) mediante la pila `tt-metal`/`ttnn`. El modelo original es un transformer encoder-decoder de OpenAI para reconocimiento automatico del habla (ASR) y traduccion de voz, entrenado con 680 000 horas de audio etiquetado mediante supervision debil.

La relevancia de esta variante reside en que traslada el checkpoint a formatos propietarios de la NPU: proyecciones lineales del encoder y decoder en `bfloat8_b` (block floating point) y embeddings, convoluciones y normalizaciones en `bf16`. El repositorio pesa 0,9 GB y se ejecuta con `tensix-runner`, el runner publicado por el propio autor.

Es una conversioon comunitaria, no oficial de Tenstorrent ni de OpenAI, creada por Xylolabs (Jiyong Youn) el 16 de diciembre de 2026 y actualizada ocho dias despues. Su interes practico es el despliegue de ASR de calidad media-alta sobre una unica chip Blackhole p300c con un consumo medido de 44 W y un WER de 1,80 % en LibriSpeech test-clean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 769 M (heredados de `openai/whisper-medium`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (block floating point) en lineales de encoder/decoder; `bf16` en embeddings, convoluciones y normalizaciones |
| Idiomas soportados | No disponible en la model card; el modelo base Whisper medium es multilingue (el ejemplo de la card usa `--language en`) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`), no safetensors estandar; 831,5 MB empaquetados |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Whisper: un encoder-decoder transformer que consume mel-espectrogramas de audio de 30 s y produce tokens de texto. El checkpoint base `openai/whisper-medium` fue entrenado por OpenAI con 680 000 horas de audio etiquetado mediante supervision debil, combinando tareas de transcripcion (mismo idioma) y traduccion de voz (idioma distinto). La model card heredada indica que los modelos Whisper generalizan a dominios y datasets nuevos sin ajuste fino.

La variante de Xylolabs no reentrena el modelo: aplica cuantizacion en bloque `bfloat8_b` (identificador `bfp8`) a las proyecciones lineales del encoder y del decoder, manteniendo en `bf16` los embeddings de tokens (con pesos atados), las convoluciones y las normalizaciones. Los pesos se reempaquetan como tiles Tensix para su ejecucion nativa en TT-NN 0.83.0. El autor ha validado la exactitud del trazado (`--trace` con `--kernels`), reportando coincidencia exacta de tokens entre la ejecucion eager y la trazada en una ventana caliente de 30 s con 94 tokens generados.

## Capacidades
- Reconocimiento automatico del habla en un idioma fijado explicitamente con `--language` (el ejemplo de la card emplea ingles).
- Transcripcion de audio con decodificacion voraz (`greedy`) por defecto en los ejemplos aportados.
- Traduccion de voz a texto en el modelo base Whisper medium; la model card de esta variante no documenta pruebas propias de traduccion.
- Entrada de audio en tramos de 30 s con procesado al estilo WhisperProcessor del modelo base.
- Ejecucion nativa sobre NPU Tenstorrent Blackhole (TT-QuietBox 2) con un unico chip.
- Trazado (`--trace`) con kernels suministrados externamente (`tensix-kernels`) para reducir latencia.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso
- Transcripcion de reuniones y reuniones tecnicas: el modelo procesa audio de 30 s con decodificacion voraz y un RTF de 0,0707 medido en 40 clips de LibriSpeech; con un RTF inferior a 0,1 significa que transcribe 362 s de audio en 25,59 s, adecuado para pipelines de post-procesado de grabaciones almacenadas.
- Subtitulado y generacion de actas en entornos con restricciones de conectividad y consumo: al ejecutarse en una NPU Blackhole p300c con 44 W de consumo medido, es viable en despliegues edge o en nodos sin GPU.
- Pipelines de voz a texto en produccion sobre hardware Tenstorrent: la integracion con `tensix-runner` permite invocar la transcripcion desde linea de comandos (`tensix-runner transcribe ... input.wav`), encajable en scripts de procesado por lotes.
- Evaluacion de hardware NPU para ASR: los datos publicados (RTF caliente 0,0468, RTF en 40 clips 0,0707, WER 1,80 %) sirven para comparar el rendimiento de TT-NN frente a GPU antes de decidir una migracion.
- Transcripcion de audio corto en call centers: con un WER de 1,80 % en LibriSpeech test-clean y latencia sub-real-time, es util para volcado de llamadas en un nodo dedicado por instancia.
- Prototipado de aplicaciones ASR en investigacion con licencia MIT: permite reproducir resultados con `openai/whisper-medium` en hardware alternativo sin cambiar el modelo matematico, facilitando comparativas controladas entre backends.
- Analisis de corpus de audio ya grabado: los 40 clips de LibriSpeech (362 s, 945 palabras) se procesan en 25,59 s, lo que permite transcribir horas de audio sin saturar el chip.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WER en LibriSpeech test-clean (40 clips, greedy, ingles) | 1,80 % | 40 clips, 362,0 s, 945 palabras |
| RTF en ventana caliente de 30 s | 0,0468 | 1,403 s, 94 tokens, coincidencia exacta entre eager y trazed |
| RTF en 40 clips de LibriSpeech | 0,0707 | 25,59 s de tiempo total de pared para 362,0 s de audio |
| Consumo del chip | 44,0 W | Blackhole p300c, limite de placa 180 W |
| Chips usados | 1 | TT-QuietBox 2 |
| Entorno | TT-NN 0.83.0, tensix-runner del 2026-12-16, tensix-kernels del 2026-12-14 | Trazado con `--kernels` |

No se han publicado resultados de benchmarks del modelo base dentro de la informacion disponible, ni comparativas con otras GPU o backends. Los valores anteriores son las unicas mediciones reportadas por el autor.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se ejecuta en memoria de la NPU Tensix. El tamano empaquetado de los pesos es de 831,5 MB (directorio `bfp8-packed/`).
- GPU recomendadas: ninguna; el checkpoint esta empaquetado en tiles Tensix y no es directamente ejecutable en CUDA. Para el modelo base sin cuantizar en GPU se emplearia `openai/whisper-medium` con la libreria `transformers` o `openai/whisper`.
- Hardware objetivo: una unica chip Tenstorrent Blackhole, preferentemente en una placa TT-QuietBox 2. Tambien se citan Wormhole solo como marca registrada, sin datos de rendimiento.
- Consumo medido: 44,0 W en la placa con umbral de 180 W, lo que deja margen para configuraciones de menor potencia.
- Opciones de despliegue: `tensix-runner` (CLI, con subcomando `transcribe`), `tt-metal`/`ttnn` 0.83.0 y los kernels `tensix-kernels`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: RTF de 0,0468 en ventana caliente y 0,0707 en 40 clips, lo que equivale a una tasa efectiva de aproximadamente 14,1x tiempo real en el conjunto de 40 clips.
- Descarga: `hf download Xylolabs/whisper-medium-Tenstorrent-Tensix --include "bfp8-packed/*"` (excluye el resto del repo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/whisper-medium-Tenstorrent-Tensix` | 769 M | no disponible | WER 1,80 % en LibriSpeech test-clean; RTF 0,0707 en 1 chip Blackhole | MIT | Hugging Face (0 descargas, 0 likes) |
| `openai/whisper-medium` (base) | 769 M | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face, modelo oficial |
| `openai/whisper-medium.en` | 769 M | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face, variante solo ingles |
| `openai/whisper-large-v2` | 1550 M | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face, solo multilingue |
| `openai/whisper-small` | 244 M | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa se limita a variantes de la familia Whisper y tamano de parametros, ya que la informacion disponible no incluye mediciones de otros modelos.

## Limitaciones y advertencias
- Es un empaquetado propietario para Tensix: los pesos no se pueden cargar con `transformers` ni con `openai/whisper` estandar, solo con `tensix-runner` sobre hardware Tenstorrent.
- El modelo base Whisper presenta sesgos conocidos en el reconocimiento de acentos, dialectos y audio con ruido; la model card de esta variante no aporta evaluaciones propias fuera de LibriSpeech.
- El WER de 1,80 % se obtuvo en LibriSpeech test-clean, un dataset limpio de lectura en ingles; el rendimiento real en audio conversacional, telefonia o multiples hablantes puede ser notablemente peor y no se ha publicado.
- No se han publicado datos sobre idiomas soportados ni sobre calidad de traduccion en esta variante; la model card original de Whisper medium declara soporte multilingue, pero aqui no se valida.
- Los resultados de RTF dependen de versiones concretas (TT-NN 0.83.0, tensix-runner del 2026-12-16, tensix-kernels del 2026-12-14); cambios de version pueden alterar el rendimiento.
- La cuantizacion `bfloat8_b` puede introducir degradacion numerica respecto al modelo base en dominios dificiles; el autor reporta coincidencia exacta de tokens en una ventana concreta, pero no una evaluacion exhaustiva.
- Licencia MIT heredada del modelo base, con modificaciones anotadas en `NOTICE` (Copyright 2026 Jiyong Youn y Xylolabs Inc.); es un proyecto comunitario sin afiliacion, respaldo ni patrocinio de Tenstorrent.
- Repositorio sin descargas ni likes y publicado en 2026: soporte y mantenimiento no estan garantizados por terceros.
- Los ejemplos solo cubren audio en ingles con decodificacion voraz; no se documentan beam search, resegmentacion ni marcas de tiempo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-medium-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Codigo original: https://github.com/openai/whisper
- Busqueda de checkpoints Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
- Documentacion de WhisperProcessor: https://huggingface.co/docs/transformers/
