# vasanth009/gemma4-e2b-diar-halo-champion

## Resumen

Gemma 4 E2B Diarization & ASR (v17i) es un ajuste fino del modelo base google/gemma-4-E2B-it, desarrollado por el autor vasanth009 en el marco de la competicion White Circle Halo 1.3.0. El modelo resuelve una tarea concreta y dificil: la diarizacion de hablantes con solapamiento y la transcripcion con marcas de tiempo en una sola pasada. Dada una senal de audio mono a 16 kHz, el modelo separa hablantes simultaneos, asigna etiquetas del tipo spk1, spk2, etc., genera marcas de tiempo por intervencion y rechaza segmentos sin voz con la salida [NO_SPEECH], sin necesidad de VAD, diarizador ni separador de forma de onda externos.

El checkpoint tiene 5.104.297.539 parametros en el repositorio (2,3B efectivos segun la model card) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia actual radica en que reduce el cpWER en Halo-300 del 98,37% del modelo base al 51,92%, supera a un sistema de 30B (Nemotron 3.5 + Diar, 59,05%) y mejora a Pyannote Community-1 en DER con solapamiento (36,17% frente a 40,10%), todo ello manteniendo el razonamiento general del modelo base (GSM8K pasa del 24% al 64%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas Conformer para audio (base Gemma 4 E2B, pipeline any-to-any) |
| Parametros totales | 5.104.297.539 (5,1B con embeddings; 2,3B efectivos segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal any-to-any de Gemma 4 que incluye capas Conformer para el procesamiento de audio y una tabla de embeddings por capa (Per-Layer Embedding, PLE) de 262.144 filas. El ajuste fino se realizo en dos fases: SFT con Halo FSDP2 y RLVR multi-etapa sobre Modal, con un reparto de hardware de 4x H200, 1x H100 y 1x B200. La model card indica que el entrenamiento se hizo integramente dentro de White Circle Halo.

Las innovaciones tecnicas destacadas son tres. Primero, un bloqueo fonetico Conformer (capas L0-L3, es decir, subsample + layers.0..3) que mantiene los pesos originales de Google con un 0,0% de deriva, preservando la robustez frente a acentos y el ASR limpio (2,93% WER en LibriSpeech test-clean, 100% de acierto en un solo hablante). Segundo, una adaptacion PLE-32 enmascarada que solo actualiza 2.050 filas activas de audio, hablante y marca de tiempo de las 262.144 filas de la tabla PLE, con 0,0 de deriva en las 260.094 filas restantes, lo que evita el olvido catastrofico. Tercero, un mecanismo de rechazo estricto de silencio que emite [NO_SPEECH] ante ruido de fondo, aplausos, zumbidos y segmentos mudos.

## Capacidades

- Transcripcion de audio (ASR) con marcas de tiempo por intervencion en formato [MM.m-MM.m] spkN texto.
- Diarizacion de hablantes en una sola pasada, con soporte de 1 a 5 hablantes simultaneos y solapamiento denso.
- Separacion de hablantes solapados sin VAD, diarizador ni separador de forma de onda externos.
- Rechazo explicito de silencio y ruido no vocal mediante la etiqueta [NO_SPEECH].
- Capacidad multimodal any-to-any heredada del modelo base (image-text-to-text y audio).
- Razonamiento general preservado: GSM8K sube del 24% al 64% tras el ajuste.
- Salida en minusculas con puntuacion ligera (a diferencia de la hermana E4B v27, que ofrece TrueCase y puntuacion completas).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Actas de reuniones con multiples participantes: el modelo transcribe y etiqueta hablantes en una sola pasada, lo que simplifica pipelines de grabacion de reuniones donde antes hacia falta encadenar VAD, diarizacion y ASR.
- Analisis de llamadas de atencion al cliente: al separar hablantes solapados y generar marcas de tiempo, permite medir tiempos de habla por agente y cliente y auditar conversaciones con precision temporal.
- Subtitulado y transcripcion de contenido audiovisual con entrevistas o debates: la salida con etiquetas spkN y timestamps facilita la generacion de subtitulos diferenciados por hablante.
- Investigacion en diarizacion y ASR: el checkpoint sirve como referencia reproducible en Halo-300 y como punto de partida para experimentos de solapamiento, dado que la model card documenta la reproduccion no autenticada en 1x H200.
- Despliegue en edge o entornos con VRAM limitada: al ser un modelo de 2,3B efectivos, es adecuado para escenarios donde un sistema de 30B no cabe, manteniendo un cpWER competitivo (51,92% frente a 59,05% del sistema de 30B).
- Procesado de audio en entornos ruidosos o con silencios frecuentes: el rechazo estricto de silencio evita transcripciones espurias en grabaciones con pausas, aplausos o ruido de fondo.
- Evaluacion comparativa de sistemas de diarizacion: sus resultados en VoxConverse (31,10% DER), FLEURS-en (9,01% WER) y Earnings-22 (16,39% WER) permiten usarlo como baseline en pruebas de OOD.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. En cpWER, WER y DER, menor es mejor; en exactitud de numero de hablantes y GSM8K, mayor es mejor.

| Benchmark | Base Gemma 4 E2B | Ours E2B (v17i) | Ours E4B (v27) | 30B Nemotron 3.5 + Diar | Cohere 2.0 + Pyannote |
|---|---|---|---|---|---|
| Halo-300 cpWER | 98,37% | 51,92% (no autenticado) / 52,15% | 53,69% | 59,05% | 70,40% |
| Halo-300 DER | 77,87% | 36,17% | 42,21% | 63,14% | 56,21% |
| Halo-300 exactitud de numero de hablantes | 5,33% | 46,78% | 43,45% | 34,00% | 29,00% |
| Audio Lab DER (11 clips reales) | 99,7% | 35,79% | 38,97% | no disponible | no disponible |
| Audio Lab exactitud de conteo | 0,0% | 54,5% | 45,5% | no disponible | no disponible |
| VoxConverse DER (n=50) | no disponible | 31,10% | 29,89% | no disponible | no disponible |
| FLEURS-en WER (n=100) | no disponible | 9,01% | 7,12% | no disponible | no disponible |
| Earnings-22 WER (n=100) | no disponible | 16,39% | 13,18% | no disponible | no disponible |
| LibriSpeech test-clean WER (1 hablante) | no disponible | 2,93% | no disponible | no disponible | no disponible |
| GSM8K exactitud (n=50) | 24,0% | 64,0% | 78,0% | no disponible | no disponible |

La model card menciona ademas una reproduccion independiente no autenticada en 1x H200 con una duracion de 555,2 segundos, usando la imagen publica public.ecr.aws/whitecircle/halo:hopper-1.3.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 5,1B parametros totales, la inferencia en FP16 requeriria del orden de 10-11 GB, y en cuantizacion de 8 bits o 4 bits aproximadamente 5-6 GB y 3-4 GB respectivamente, aunque estos valores son estimaciones y no figuran en la model card.
- GPU recomendadas: el entrenamiento se realizo en 4x H200, 1x H100 y 1x B200; la reproduccion no autenticada se verifico en 1x H200.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el modelo esta orientado a escenarios de edge y baja VRAM segun la model card, pero no se especifican GPU concretas.
- Opciones de despliegue: transformers (libreria declarada), con endpoints_compatible en los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documenta el tiempo total de reproduccion de la evaluacion (555,2 segundos en 1x H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Diar v17i (este) | 5,1B (2,3B efectivos) | no disponible | Halo-300 cpWER 51,92%; DER 36,17%; GSM8K 64% | Apache 2.0 | Hugging Face |
| Gemma 4 E4B Diar v27 (hermana) | 8,0B (4,5B efectivos) | no disponible | Halo-300 cpWER 53,69%; DER 42,21%; GSM8K 78%; TrueCase 100% | Apache 2.0 | Hugging Face |
| 30B Nemotron 3.5 + Diar | 30B | no disponible | Halo-300 cpWER 59,05%; DER 63,14% | no disponible | no disponible |
| Cohere 2.0 + Pyannote | no disponible | no disponible | Halo-300 cpWER 70,40%; DER 56,21% | no disponible | no disponible |
| Pyannote Community-1 | no disponible | no disponible | DER con solapamiento 40,10% | no disponible | no disponible |
| Gemini Cloud (referencia Audio Lab) | no disponible | no disponible | Audio Lab DER 50,93%; conteo 27,3% | no disponible | servicio en la nube |

La hermana E4B v27 es mejor para ASR de produccion con TrueCase y puntuacion, reuniones reales (59,73% en NOTSOFAR) y OOD; la E2B v17i es preferible para solapamiento denso de 2 a 5 hablantes y latencia en edge.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede generar transcripciones incorrectas en audio ruidoso o solapado; la model card solo documenta el rechazo de silencio, no la tasa de alucinacion en voz.
- Limitaciones de contexto e idioma: el unico idioma declarado es ingles (en); el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base google/gemma-4-E2B-it, ya que el ajuste hereda su origen.
- Caveats para produccion: la salida de la E2B v17i es en minusculas y con puntuacion ligera, no TrueCase; para transcripcion con mayusculas y puntuacion completa la model card remite a la E4B v27. El formato de salida ([MM.m-MM.m] spkN texto) es especifico y requiere parseo en el pipeline. La exactitud de conteo de hablantes en Halo-300 es del 46,78%, lo que implica errores frecuentes en el numero de hablantes detectados. Los datos de benchmarks son mayoritariamente autoinformados por el autor, con una unica reproduccion no autenticada documentada.
- El repositorio ocupa 40,9 GB, muy por encima de lo esperable para 5,1B parametros en safetensors, lo que sugiere artefactos adicionales no detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vasanth009/gemma4-e2b-diar-halo-champion
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo interactiva (Audio Lab): https://huggingface.co/spaces/vasanth009/halo-gemma4-e2b-diarization
- GitHub (rama work, ft-gemma): https://github.com/VasanthSreeram/halo/tree/work
- Hermana E4B v27: https://huggingface.co/vasanth009/gemma4-e4b-diar-v27-halo-candidate
- Optimizacion de kernel: https://huggingface.co/spaces/vasanth009/halo-opt-gemma-wrapper-flce
- Dataset de trayectorias de agente: https://huggingface.co/datasets/vasanth009/halo-gemma4-trajectories
- Perfil del autor: https://github.com/VasanthSreeram
