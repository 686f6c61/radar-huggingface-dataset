# vasanth009/gemma4-e2b-diar-halo-champion

## Resumen
Gemma 4 E2B Diarization & ASR (checkpoint `v17i`) es un ajuste fino del modelo multimodal `google/gemma-4-E2B-it` desarrollado por el usuario vasanth009 dentro de la competición White Circle Halo. Su objetivo es realizar en una sola pasada tanto el reconocimiento automático de habla como la diarización de hablantes con solapamiento: a partir de un audio mono de 16 kHz, el modelo separa hablantes simultáneos, etiqueta cada intervención (`<spk1>`, `<spk2>`, ...), genera marcas de tiempo y rechaza el silencio puro con el token `[NO_SPEECH]`, sin necesidad de VAD, diarizador ni separador de forma de onda externos.

El modelo parte de una arquitectura multimodal any-to-any con aproximadamente 2,3 millones de parámetros efectivos (5.104.297.539 parámetros totales contando embeddings, según los metadatos del Hub), y está entrenado con SFT supervisado de 187.734 ejemplos públicos sobre 4x H200 y varias fases de RLVR en Modal. Su relevancia actual radica en que aborda un problema clásico de las pipelines de audio (la cascada VAD + diarización + ASR) mediante un único modelo generativo que maneja solapamientos de 1 a 5 hablantes por adelantado.

La ficha se refiere al checkpoint publicado el 10 de diciembre de 2026 y actualizado el 28 de diciembre del mismo año. El modelo se distribuye con licencia Apache 2.0, en formato safetensors y librería transformers, con un tamaño de repositorio de 40,9 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any derivada de Gemma 4 (frontend convolucional + capas Conformer 0-3 congeladas + capas 4-11 y proyección de audio entrenables + modelo de lenguaje) |
| Parametros totales | 5.104.297.539 (aproximadamente 5,1B, según metadatos del Hub; ~2,3B efectivos según la model card) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El checkpoint es un ajuste fino de `google/gemma-4-E2B-it` con una estrategia de entrenamiento diferenciada por partes: se restauran y congelan el frontend convolucional y las capas Conformer 0 a 3 con los pesos base de Google, verificados mediante comparación muestreada de safetensors contra el modelo base, mientras que se entrenan las capas 4 a 11, la proyección de audio y el modelo de lenguaje. Esta decisión ("Conformer Phonetic Lock", `L0-3`) redujo la regresión en acentos en comparación con el ajuste completo del codificador, aunque en el banco de 100 clips la model card reporta que el habla acentuada de un solo hablante empeoró de 13,86 % a 17,70 %.

El entrenamiento incluyó una fase de SFT con FSDP2 sobre 187.734 filas públicas en 4x H200 durante 2,6 horas, seguida de múltiples fases de RLVR en Modal. En la fase de RLVR se aplica una actualización `Active-Vocab Masked PLE` de bajo rango solo a 2.050 filas (habla, etiquetas de hablante y timestamps) de la tabla Per-Layer Embedding de 262.144 filas, dejando a cero las 260.094 filas restantes. La model card advierte de que el checkpoint final no es bit-exacto respecto al base: la comparación muestreada muestra una deriva BF16 de mediana relativa en torno al 0,1 %, probablemente por mezcla de checkpoints.

El formato de salida del modelo es del tipo `[MM.m-MM.m] <spkN> text` (orientado a enunciados) y no conserva TrueCase ni puntuación completa (5,26 % en el banco RWB-100). El modelo hermano E4B v27 emplea una salida monotónica `@SS.s <spkN> TrueCase text @SS.s` con el 100 % de TrueCase y puntuación.

## Capacidades
- Reconocimiento automático de habla en inglés con marcas de tiempo por intervención.
- Diarización de hablantes solapados en una sola pasada, con capacidad declarada para 1 a 5 hablantes simultáneos.
- Rechazo estricto de silencio mediante el token `[NO_SPEECH]`, sin VAD externo.
- Transcripción con etiquetas de hablante del tipo `<spk1>`, `<spk2>`, etc.
- Procesamiento de audio como entrada (16 kHz mono) junto con texto, dentro del pipeline `any-to-any`.
- Integración con transformers (librería declarada en los metadatos) y compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni otros módulos multimodales en la información disponible, aunque la base sea any-to-any.

## Casos de uso
- Transcripción de reuniones con múltiples hablantes: el modelo puede procesar una grabación mono de 16 kHz y devolver directamente un diálogo con etiquetas `<spkN>` y timestamps, evitando la cascada de VAD, diarizador y ASR por separado.
- Diarización de audio de noticiarios o entrevistas: el formato de salida `[MM.m-MM.m] <spkN> text` permite segmentar y atribuir intervenciones en una sola inferencia.
- Separación y transcripción de habla solapada en mesas de debate: el modelo está entrenado específicamente para 1 a 5 hablantes simultáneos, caso en el que los diarizadores clásicos suelen fallar.
- Evaluación comparativa de sistemas de diarización: con métricas publicadas (DER 31,10 % en VoxConverse, cpWER 51,92 % ± 0,80 en el conjunto de 300 clips) sirve como baseline reproducible para investigación.
- Aplicaciones de borde o con poca VRAM: los 2,3B efectivos lo hacen viable donde un modelo E4B o superiores no cabrían con holgura, aunque el tamaño del repositorio (40,9 GB) obliga a revisar el formato de carga.
- Investigación en RLVR aplicado a audio: la técnica de actualización enmascarada de Per-Layer Embedding y el material de trayectorias de agente publicado (`vasanth009/halo-gemma4-trajectories`) permiten reproducir el pipeline de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | E2B (`v17i`, este modelo) | E4B (`v27`, hermana) | Muestra |
|---|---|---|---|---|
| VoxConverse test | DER ↓ | 31,10 % | 29,89 % | 50 ventanas de 20 s |
| NOTSOFAR-1, canal único | cpWER ↓ | 63,04 % | 60,50 % | 100 clips, 3 semillas |
| AMI, micrófono único distante, sin solapamiento | cpWER ↓ | 46,96 % | 45,29 % | 30 clips, 3 semillas |
| AMI, micrófono único distante, con solapamiento | cpWER ↓ | 58,62 % | 59,07 % | 70 clips, 3 semillas |
| FLEURS-en test | WER ↓ (norma Whisper / crudo) | 9,01 % / 10,64 % | 7,12 % / 8,54 % | 100 clips |
| Earnings-22 | WER ↓ (norma Whisper) | 16,39 % | 13,18 % | 100 clips |
| LibriSpeech limpio, estudio (1 hablante) | WER / DER ↓ | 2,93 % / 1,80 % | No disponible en la información aportada | No disponible |

Además, la model card reporta sobre su banco interno de 100 clips: reducción del error de palabras atribuido a hablante de 73,53 % a 32,77 % en 20 clips multihablante in-the-wild, error global de 61,03 % a 58,61 %, regresión en habla acentuada de un solo hablante de 13,86 % a 17,70 % y regresión en micrófono distante de 74,87 % a 77,03 %. Sobre el conjunto retenido de 300 clips (`vasanth009/halo-gemma4-clean-eval`) se obtiene 51,92 % ± 0,80 cpWER y 36,97 % ± 0,40 DER con reproducción de 3 semillas sin autenticación.

## Requisitos de hardware
- VRAM estimada: no disponible en la información aportada. Con 5,1B parámetros en BF16, una estimación aproximada de inferencia rondaría 12-14 GB en BF16 sin cuantizar, aunque esto no procede de datos publicados.
- GPU recomendadas: el entrenamiento se realizó en 4x H200; para inferencia no se publican recomendaciones.
- ¿Cabe en GPU de consumo? No hay datos oficiales; 5,1B parámetros en BF16 quedan fuera de GPUs de 8-12 GB, pero podrían caber en GPUs de 16-24 GB (no verificado por el autor).
- Opciones de despliegue: transformers (librería declarada) y compatibilidad con endpoints del Hub (`endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | E2B (`v17i`) | E4B (`v27`) | `google/gemma-4-E2B-it` (base) |
|---|---|---|---|
| Parámetros | ~2,3B efectivos (5,1B totales) | ~4,5B efectivos (8,0B totales) | No disponible en la información |
| Tarea principal | Diarización + ASR solapado | Diarización + ASR con TrueCase | Multimodal any-to-any general |
| Mejor escenario | Solapamiento denso de 2-5 hablantes, bajo VRAM | Reuniones reales, audio lejano | No disponible |
| VoxConverse DER | 31,10 % | 29,89 % | No disponible |
| NOTSOFAR-1 cpWER | 63,04 % | 60,50 % | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible en la información |
| Disponibilidad | Hugging Face, transformers | Hugging Face | Hugging Face (`google/gemma-4-E2B-it`) |

## Limitaciones y advertencias
- Solo soporta inglés (`en`); no se documenta cobertura multilingüe.
- No conserva TrueCase ni puntuación completa: 5,26 % en RWB-100, inferior al modelo hermano E4B (100 %).
- El modelo no es bit-exacto respecto a los pesos base de Gemma 4 E2B: el autor reporta una deriva BF16 de mediana relativa del orden del 0,1 % en las filas muestreadas, probablemente por mezcla de checkpoints.
- Regresión documentada en habla acentuada de un solo hablante (13,86 % → 17,70 %) y en audio de micrófono distante (74,87 % → 77,03 %) en el banco interno de 100 clips.
- Las falsas alarmas de nivel de trama en reuniones dispersas de campo lejano son superiores a las de sistemas VAD acústicos dedicados, pese a que el modelo rechaza silencio puro con `[NO_SPEECH]`.
- El código y los datos de entrenamiento no están completamente publicados en la información aportada (solo enlaces a GitHub y al espacio de Hugging Face), lo que limita la reproducibilidad exacta.
- Rendimiento en idiomas distintos del inglés, contextos largos y tareas multimodales más allá de audio: no documentado.
- Aunque la licencia es Apache 2.0, el entrenamiento se realizó dentro de la competición White Circle Halo, por lo que conviene verificar términos de uso si se reutiliza el checkpoint en producto comercial.

## Enlaces
- Hugging Face: https://huggingface.co/vasanth009/gemma4-e2b-diar-halo-champion
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo hermano E4B v27: https://huggingface.co/vasanth009/gemma4-e4b-diar-v27-halo-candidate
- Espacio interactivo de demo: https://huggingface.co/spaces/vasanth009/halo-gemma4-e2b-diarization
- Repositorio GitHub (rama `work`, código `ft-gemma`): https://github.com/VasanthSreeram/halo/tree/work
- Espacio de optimización de kernels: https://huggingface.co/spaces/vasanth009/halo-opt-gemma-wrapper-flce
- Dataset de trayectorias de agente: https://huggingface.co/datasets/vasanth009/halo-gemma4-trajectories
- Conjunto de evaluación de 300 clips: https://huggingface.co/datasets/vasanth009/halo-gemma4-clean-eval
