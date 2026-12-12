# selcukkubur/parakeet-ultra-mlx

## Resumen

parakeet-ultra-mlx es una conversión de formato del modelo de reconocimiento automático del habla (ASR) moondream/parakeet-ultra, realizada por el usuario selcukkubur para que sea consumible por la librería mlx-audio-swift en Apple Silicon. No se ha reentrenado, cuantizado por debajo de bfloat16 ni podado ningún peso: el repositorio es una traducción de nombres y disposiciones de memoria desde el grafo `ParakeetForTDT` de Hugging Face al grafo NeMo/MLX que espera el runtime de Apple.

El modelo subyacente es un sistema ASR de arquitectura TDT (Token-and-Duration Transducer) con 627.052.166 parámetros, derivado de NVIDIA parakeet-tdt-0.6b-v3 y afinado posteriormente por moondream. Cubre 25 idiomas europeos, entre ellos el castellano, y se distribuye con licencia CC-BY-4.0.

Su relevancia es práctica: permite ejecutar un transductor ASR de calidad competitiva de forma nativa en macOS sobre chips de Apple, con un rendimiento medido de 176 a 189 veces el tiempo real en una máquina de prueba, lo que lo hace apto para transcripción en vivo y procesamiento por lotes en portátiles y equipos de sobremesa sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con encoder convolucional y atención relativa, decoder LSTM y red conjunta |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (único formato publicado; no se ha cuantizado por debajo) |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería mlx) |
| Vocabulario | 8192 tokens, idéntico token a token al de mlx-community/parakeet-tdt-0.6b-v3 |
| Numero de tensores | 697 |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transductor TDT, una variante de RNN-Transducer en la que el modelo predice conjuntamente el token y su duración. El encoder combina capas convolucionales de subsampling (con pesos reorganizados de NCHW a NHWC en esta conversión) y bloques de autoatención con proyecciones de posición relativas (`linear_pos`, `pos_bias_u`, `pos_bias_v`). El decoder es una LSTM que actúa como predictor, y la red conjunta (`joint_net`) fusiona las representaciones del encoder y del predictor para emitir la distribución sobre tokens y duraciones.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO. Lo que sí documenta el autor es el proceso de conversión: se eliminaron 32 tensores del checkpoint original (6 de la cabeza de detección de actividad de voz `vad_head` y 24 contadores `num_batches_tracked` de BatchNorm, más 2 no especificados), resultando en 697 tensores que coinciden nombre y forma con la referencia mlx-community/parakeet-tdt-0.6b-v3. La validación incluyó similitud coseno tensor a tensor frente a la referencia (mediana 1,0000, media 0,9998, mínimo por encima de 0,8) y una prueba de transcripción sobre un clip de 7 segundos con coincidencia literal del texto y la puntuación.

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos, incluidos castellano, catalán no listado, inglés, alemán, francés, italiano, portugués, neerlandés y la familia eslava y báltica.
- Transcripción con puntuación y mayúsculas, según la prueba documentada sobre un clip de 7 segundos.
- Salida de marcas de tiempo a nivel de token mediante el mecanismo de predicción de duración propio de TDT.
- Procesamiento eficiente en Apple Silicon mediante MLX, con rendimiento medido de 176 a 189 veces el tiempo real.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio de forma nativa en macOS sobre Apple Silicon, lo que permite integrarlo en aplicaciones de videoconferencia como OpenMeet (destino original de esta conversión) sin enviar audio a servicios externos.
- Subtitulado automático de vídeo: la predicción de duración por token del transductor TDT facilita la alineación temporal necesaria para generar subtítulos sincronizados en 25 idiomas.
- Dictado por voz en aplicaciones de escritorio: con 627 millones de parámetros y pesos en bfloat16, el modelo cabe en memoria unificada de equipos con 8 GB o más y puede mantenerse residente para dictado de baja latencia.
- Procesamiento por lotes de archivos de audio: el rendimiento de 176 a 189 veces el tiempo real permite transcribir horas de grabaciones en minutos en un solo equipo.
- Indexación y búsqueda de contenido hablado: transcripción de archivos de audio de podcasts o archivos corporativos para alimentar motores de búsqueda textual, con cobertura multilingüe europea.
- Accesibilidad: generación de transcripciones en vivo para personas con discapacidad auditiva en entornos macOS, aprovechando la ejecución local y la ausencia de dependencia de red.
- Investigación en ASR multilingüe: al ser una conversión fiel de pesos con licencia CC-BY-4.0, sirve como base reproducible para experimentos de adaptación o evaluación en los 25 idiomas cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las ganancias de precisión del modelo upstream no se reprodujeron en su prueba: frente a mlx-community/parakeet-tdt-0.6b-v3, sobre voz sintetizada en condiciones limpias y con relaciones señal-ruido de 10, 5 y 0 dB, y también en alemán, ambos modelos produjeron texto idéntico salvo un token en el caso de 0 dB, donde este modelo fue peor. El autor atribuye este resultado a la saturación del test con voz sintetizada y recomienda medir sobre audio real y contra el Open ASR Leaderboard.

En cuanto a rendimiento, el único dato disponible es el throughput: 176 a 189 veces el tiempo real frente a 184 a 192 de la referencia, sobre un clip de 19 segundos en la misma máquina.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,3 GB para los pesos en bfloat16, más el estado del runtime y el búfer de audio; en la práctica, entre 2 y 3 GB de memoria disponible.
- GPU recomendadas: cualquier chip de Apple Silicon (series M1, M2, M3 y M4) con soporte de MLX; no se ha validado en GPU NVIDIA ni AMD a través de esta conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y 8 GB de memoria unificada o más.
- Opciones de despliegue: mlx-audio-swift y el ecosistema MLX (mlx-audio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de pesos ni esta arquitectura.
- Latencia y throughput: 176 a 189 veces el tiempo real medidos en una máquina no especificada con un clip de 19 segundos; la latencia por segmento dependerá del tamaño del lote y del chip concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| selcukkubur/parakeet-ultra-mlx | 627 M | no disponible | 25 | CC-BY-4.0 | safetensors (MLX) | Conversión de formato para Apple Silicon |
| mlx-community/parakeet-tdt-0.6b-v3 | ~600 M | no disponible | no disponible en esta ficha | no disponible | safetensors (MLX) | Referencia de la conversión; mismo grafo y tokenizer |
| nvidia/parakeet-tdt-0.6b-v3 | ~600 M | no disponible | no disponible en esta ficha | no disponible | NeMo | Modelo base de NVIDIA sobre el que se afina parakeet-ultra |
| moondream/parakeet-ultra | ~600 M | no disponible | 25 | CC-BY-4.0 | safetensors (HF `ParakeetForTDT`) | Modelo upstream original, orientado a Photon |

## Limitaciones y advertencias

- Las ganancias de precisión anunciadas por el modelo upstream no han sido reproducidas por el autor de esta conversión; las cifras del Open ASR Leaderboard corresponden al modelo original y deben verificarse sobre audio real.
- El modelo solo realiza reconocimiento del habla: no genera texto libre, no razona, no ejecuta herramientas y no procesa imágenes.
- La cobertura lingüística se limita a 25 idiomas europeos; no se documenta soporte de árabe, chino, japonés, coreano ni de lenguas africanas o americanas distintas del inglés.
- Riesgo de alucinación inherente a los sistemas ASR: en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes, puede generar texto plausible pero incorrecto.
- No se han publicado análisis de sesgos por acento, género, edad ni dialecto; se desconoce su comportamiento diferencial en castellano peninsular frente a variedades latinoamericanas.
- La licencia CC-BY-4.0 permite uso comercial con atribución obligatoria a moondream y a NVIDIA; el autor de la conversión reclama únicamente el trabajo de traducción de formato.
- El modelo se distribuye exclusivamente en bfloat16 y para MLX: no hay versiones GGUF, cuantizadas a 8 o 4 bits, ni pesos utilizables directamente en PyTorch o NeMo sin reconversión inversa.
- La licencia y la atribución deben mantenerse en cualquier redistribución; eliminar los créditos a moondream o NVIDIA incumpliría los términos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/selcukkubur/parakeet-ultra-mlx
- Modelo upstream: https://huggingface.co/moondream/parakeet-ultra
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Referencia de conversión: https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v3
- Runtime MLX para audio: https://github.com/Blaizzy/mlx-audio-swift
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Producto Photon de moondream: https://moondream.ai/photon
- Aplicación OpenMeet: https://openmeet.in
