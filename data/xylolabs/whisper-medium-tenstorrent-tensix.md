# Xylolabs/whisper-medium-Tenstorrent-Tensix

## Resumen

whisper-medium-Tenstorrent-Tensix es una version cuantizada de openai/whisper-medium (769 M de parametros) preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole). El modelo conserva la arquitectura original de Whisper (transformer encoder-decoder para reconocimiento automatico del habla y traduccion de voz) pero empaqueta los pesos en tiles Tensix con proyecciones lineales del encoder y decoder en `bfloat8_b` (block floating point de 8 bits) y embeddings, convoluciones y normalizaciones en `bf16`.

El objetivo es desplegar ASR de calidad media-alta sobre hardware NPU de Tenstorrent con un consumo reducido: en un chip Blackhole p300c con limite de placa de 180 W, la version empaquetada ocupa 831,5 MB y reporta un WER de 1,80 % en LibriSpeech test-clean con un factor de tiempo real (RTF) de 0,0707 en un lote de 40 clips, y 44 W de consumo. Es relevante para quienes evaluan inferencia de ASR fuera de GPU (edge, servidores de bajo consumo o entornos con NPU dedicada) y para estudiar el impacto de la cuantizacion block-floating-point en modelos seq2seq de audio.

El modelo base fue entrenado por OpenAI sobre 680 000 horas de audio etiquetado de forma debil y soporta multitud de idiomas, transcripcion y traduccion de voz. Esta ficha se centra en el artefacto cuantizado para Tensix, que no es un modelo nuevo sino un empaquetado especifico de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) de Whisper |
| Parametros totales | 769 M (modelo base whisper-medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | `bfloat8_b` (block floating point 8 bits) en lineales de encoder/decoder; `bf16` en embeddings, convoluciones y normalizaciones |
| Idiomas soportados | no disponible en la ficha del artefacto; el modelo base whisper-medium es multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder que recibe espectrogramas log-Mel de 30 segundos y genera tokens de texto. El modelo base se entreno con 680 000 horas de audio etiquetado mediante supervision debil a gran escala, cubriendo tareas de transcripcion (mismo idioma) y traduccion de voz (idioma distinto). No se dispone de informacion sobre el proceso de cuantizacion mas alla de lo indicado: los pesos lineales del encoder y decoder se convierten a `bfloat8_b` y el resto de tensores permanecen en `bf16`, con embeddings de tokens compartidos (tied).

El artefacto no incluye reentrenamiento ni ajuste fino adicional; es una conversion de pesos para el stack `tt-metal`/`ttnn` de Tenstorrent. El autor reporta que la inferencia con kernels trazados (`--trace --kernels`) produce coincidencia exacta de tokens entre modo eager y trazado en una ventana caliente de 30 s (94 tokens, 1,403 s), lo que indica que la cuantizacion no degrada la salida respecto al camino no trazado en esa prueba.

## Capacidades

- Reconocimiento automatico del habla (ASR) en modo transcripcion, prediciendo texto en el mismo idioma del audio.
- Traduccion de voz a texto en el modelo base multilingue (la ficha del artefacto no detalla que idiomas estan activos).
- Procesamiento de audio de hasta 30 segundos por ventana, con segmentacion para audio mas largo.
- Decodificacion greedy en ingles documentada en las pruebas del autor.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de ASR/traduccion.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en servidores de bajo consumo: el modelo cabe en 831,5 MB empaquetado y corre en un unico chip Blackhole con 44 W, lo que permite desplegar ASR continuo en entornos donde una GPU dedicada no es viable.
- Subtitulado y transcripcion de archivos por lotes: con un RTF de 0,0707 en LibriSpeech test-clean (40 clips, 362 s de audio en 25,59 s de tiempo total), un solo chip puede procesar horas de audio en minutos.
- Pipelines de accesibilidad en tiempo real: el RTF caliente de 0,0468 sobre ventanas de 30 s deja margen para transcripcion casi en directo en aplicaciones de subtitulado.
- Evaluacion de cuantizacion en hardware NPU: sirve como referencia para medir el impacto de `bfloat8_b` frente a `bf16` en un modelo seq2seq conocido, con WER de 1,80 % en LibriSpeech test-clean.
- Investigacion en despliegue edge de ASR: util para comparar latencia, consumo y precision entre Tensix, GPU y CPU en la misma tarea.
- Traduccion de voz en entornos multilingues: el modelo base soporta traduccion de voz; el artefacto puede usarse para transcripcion y traduccion en ingles y otros idiomas, aunque la ficha no detalla la lista completa.
- Prototipado de asistentes de voz locales: combinado con un LLM pequeno en el mismo servidor, permite construir un asistente de voz sin dependencia de la nube.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (chip Blackhole p300c, limite de placa 180 W, TT-NN 0.83.0, kernels trazados):

| Metrica | Valor |
|---|---|
| Carpeta | `bfp8-packed/` |
| Chips | 1 |
| RTF caliente (ventana de 30 s) | 0,0468 (1,403 s, 94 tokens) |
| RTF en 40 clips de LibriSpeech test-clean | 0,0707 (362,0 s de audio en 25,59 s) |
| WER en LibriSpeech test-clean | 1,80 % (945 palabras, greedy, ingles) |
| Consumo | 44,0 W |
| Tamano empaquetado | 831,5 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es de ASR y no de texto generativo general.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Blackhole (probado en un chip p300c con limite de placa de 180 W; el autor menciona TT-QuietBox 2).
- VRAM: no aplica en el sentido de GPU; el artefacto ocupa 831,5 MB empaquetado en memoria del dispositivo.
- GPU: no se documenta ejecucion en GPU con este artefacto; el formato de pesos esta empaquetado para Tensix y no es directamente cargable en CUDA.
- Consumer GPU: no disponible para este artefacto; para el modelo base whisper-medium en GPU se requeriria aproximadamente 1,5-2 GB en fp16, pero no es el proposito de esta ficha.
- Despliegue: `tensix-runner` (commit `b4c11bd`) con `tensix-kernels` (commit `02d7470`) sobre TT-NN 0.83.0. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0468 en ventana caliente de 30 s y 0,0707 en lote de 40 clips; 44 W de consumo medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-Tenstorrent-Tensix (este) | 769 M | ventana de 30 s (no detallada en la ficha) | 1,80 % (reportado por el autor) | MIT | Hugging Face, solo Tensix |
| openai/whisper-medium | 769 M | ventana de 30 s | no disponible en la informacion proporcionada | MIT | Hugging Face, multiplataforma |
| openai/whisper-large-v2 | 1550 M | ventana de 30 s | no disponible en la informacion proporcionada | MIT | Hugging Face, multiplataforma |
| openai/whisper-small | 244 M | ventana de 30 s | no disponible en la informacion proporcionada | MIT | Hugging Face, multiplataforma |

La comparativa se limita a la familia Whisper porque no se han proporcionado datos de otros modelos ASR (por ejemplo, wav2vec 2.0 o Conformer) en la informacion disponible.

## Limitaciones y advertencias

- El artefacto esta empaquetado para Tensix/Blackhole; no es portable a GPU o CPU sin reconversion.
- La cuantizacion `bfloat8_b` en lineales puede degradar la precision en dominios distintos de LibriSpeech; el unico WER reportado es 1,80 % en test-clean en ingles.
- La ficha no detalla la lista de idiomas activos tras la cuantizacion ni el comportamiento en traduccion de voz.
- El modelo base Whisper tiene sesgos conocidos derivados de los datos de entrenamiento (680 000 horas de audio etiquetado de forma debil) y puede alucinar texto en segmentos de silencio o ruido.
- La licencia MIT del artefacto coincide con la del modelo base, pero el uso comercial debe verificar tambien las condiciones del stack `tt-metal`/`ttnn` de Tenstorrent.
- El proyecto es una iniciativa comunitaria de Xylolabs y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- No se documentan pruebas de robustez en audio con ruido, acentos o dominios distintos de LibriSpeech.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente ASR/traduccion de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de Whisper: https://github.com/openai/whisper
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
