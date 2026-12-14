# satoripoyopoyo/SheetSage2-MLX

## Resumen

SheetSage2-MLX es una implementación nativa para Apple Silicon del modelo SheetSage2, un sistema de transcripción musical automática (audio-to-score) desarrollado por el grupo multimodal-art-projection (m-a-p) y presentado en el artículo YuE2: Unifying Symbolic and Audio Music Generation at Frontier Quality (arXiv:2609.33757). El modelo toma una señal de audio (MP3, WAV, M4A, FLAC) y la convierte en partitura simbólica, detectando altura, ritmo, compás, tonalidad, acordes y melodía, con salidas en MIDI, notación ABC, HTML interactivo y JSON estructurado.

El port MLX, publicado por el usuario satoripoyopoyo, reescribe la inferencia sobre el framework MLX de Apple para aprovechar la memoria unificada de los chips M1/M2/M3/M4. Según la model card, alcanza entre 6,7x y 14,8x tiempo real en un M2 Pro de 32 GB, transcribiendo una canción completa de 174,4 segundos en unos 26 segundos con un consumo de memoria de aproximadamente 3,2 GB.

La arquitectura combina un codificador de audio MERT2 (Conformer de 24 capas con RoPE) con un decodificador BART de 6 capas y decodificación restringida por gramática (FSM), lo que garantiza tokens musicales sintácticamente válidos. El modelo se distribuye bajo licencia CC-BY-NC-4.0, por lo que su uso comercial está restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer (MERT2, 24 capas, RoPE) + decoder BART (6 capas, KV-cache y cross-attention) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; benchmark con clips de 30 s y canciones completas de 174,4 s) |
| Tipos de cuantizacion | no disponible (pesos en el repo de 2,7 GB; el benchmark usa FP32 en Metal para la comparativa audio.cpp) |
| Idiomas soportados | no disponible (modelo de audio musical, no lingüístico) |
| Licencia | CC-BY-NC-4.0 (hereda la del modelo original SheetSage2) |
| Formato de pesos | no disponible (repo de 2,7 GB; librería MLX, presumiblemente safetensors/npz nativos de MLX, sin confirmar) |

## Arquitectura y entrenamiento

El pipeline de inferencia parte de audio mono a 24 kHz. Un frontend STFT (ventana 2048, hop 240) con banco de filtros Mel de 128 bins alimenta tres bloques de subsampling ConvNeXt que reducen la secuencia 4x hasta 25 Hz. El codificador es un Conformer de 24 capas con Rotary Position Embeddings, atención multi-cabeza y módulo convolucional, seguido de una mezcla de capas con pesos softmax aprendibles que produce una memoria de audio de dimensión 1 x T x 512. El decodificador BART de 6 capas emplea KV-cache en self-attention y claves/valores de cross-attention precalculados, alcanzando 340–560 tokens por segundo.

La generación está restringida por una gramática implementada como autómata de estados finitos (PromptGrammarState), que garantiza el 100 % de tokens musicales sintácticamente válidos. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información correspondería al artículo YuE2 y no se incluye en la información proporcionada. La innovación principal del port es de ingeniería: codificación de 30 s de audio en 0,40 s (unas 82x más rápida que implementaciones previas) y decodificación con caché agresivo sobre MLX.

## Capacidades

- Transcripción de audio musical a partitura simbólica: altura, ritmo, compás, tonalidad, acordes y melodía.
- Detección y separación de melodía vocal e instrumental (salidas melody_vocal.mid y melody_instrumental.mid).
- Generación de MIDI multipista (transcription.mid, melody.mid).
- Exportación a notación ABC portable (score.abc) y a partitura HTML interactiva con abcjs, con impresión y exportación a PDF.
- Salida de eventos estructurados alineados temporalmente en JSON (events.json, stats.json).
- Decodificación restringida por gramática que evita secuencias de tokens inválidas.
- Procesamiento de ficheros MP3, WAV, M4A y FLAC mediante ffmpeg.
- API de Python (transcribe) y CLI (sheetsage-mlx) con opción de limitar la duración (-t).
- No dispone de tool calling, capacidades de agente, visión ni audio general; es un modelo especializado de transcripción musical.

## Casos de uso

- Digitalización de archivos musicales: convertir grabaciones históricas o demos en MIDI y ABC para su edición en software de notación, aprovechando la detección automática de tonalidad y compás.
- Producción musical asistida: extraer la línea melódica vocal e instrumental de una mezcla para rearmonizar o crear versiones, usando las pistas melody_vocal.mid y melody_instrumental.mid.
- Educación musical: generar partituras HTML interactivas a partir de grabaciones de alumnos para su reproducción, impresión y análisis de acordes en el navegador.
- Análisis musicológico a escala: procesar lotes de canciones en un Mac y explotar events.json y stats.json para estudios de tonalidad, tempo y estructura armónica.
- Prototipado rápido en estudio: transcribir ideas tarareadas o grabadas con el móvil en segundos (14,8x tiempo real en clips de 30 s) para pasarlas al DAW como MIDI.
- Herramientas de karaoke y partituras sincronizadas: usar los eventos alineados temporalmente para sincronizar letra, melodía y acordes en aplicaciones web.
- Investigación en MIR (music information retrieval): servir como baseline reproducible en Apple Silicon para tareas de transcripción automática, con latencias de 2,03 s para 30 s de audio.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple M2 Pro (Mac mini, 32 GB de memoria unificada):

| Motor | Duración de audio | Tiempo de inferencia | Velocidad en tiempo real | Memoria |
|---|---|---|---|---|
| SheetSage2-MLX | 30,0 s | 2,03 s | 14,8x | ~2,8 GB |
| SheetSage2-MLX | 174,4 s (completa) | 26,0 s | 6,7x | ~3,2 GB |
| audio.cpp (Metal FP32) | 30,0 s | 60,4 s | 0,5x | ~2,5 GB |
| PyTorch (MPS) | 30,0 s | 45,2 s | 0,7x | ~4,0 GB |

Datos adicionales de la model card: codificación de 30 s de audio en 0,40 s con el encoder MERT2 y velocidad de generación del decoder BART de 340–560 tokens por segundo. No se han publicado resultados de benchmarks de calidad de transcripción (por ejemplo, métricas tipo note F1 sobre datasets estándar) en la información disponible.

## Requisitos de hardware

- Plataforma: exclusivamente macOS sobre Apple Silicon (M1, M2, M3, M4); requiere Python 3.10 o superior y ffmpeg instalado.
- Memoria: aproximadamente 2,8 GB para clips de 30 s y 3,2 GB para canciones completas de casi 3 minutos, según el benchmark en M2 Pro de 32 GB.
- Cabe en cualquier Mac con memoria unificada de 8 GB o más, aunque no se han publicado mediciones en configuraciones de 8 o 16 GB.
- No hay soporte para GPU NVIDIA, CUDA ni ROCm: el modelo depende de MLX y no se puede desplegar en vLLM, TGI, llama.cpp ni Ollama.
- Despliegue mediante la librería Python sheetsage_mlx (pip install -e .) o la CLI sheetsage-mlx.
- Throughput de referencia: 14,8x tiempo real en clips de 30 s y 6,7x en canciones completas en M2 Pro; no hay datos de latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Framework / plataforma | Velocidad (30 s de audio) | Memoria | Licencia |
|---|---|---|---|---|
| SheetSage2-MLX | MLX / Apple Silicon | 2,03 s (14,8x) | ~2,8 GB | CC-BY-NC-4.0 |
| SheetSage2 (original, m-a-p) | PyTorch | no disponible en la información | no disponible | CC-BY-NC-4.0 |
| audio.cpp (Metal FP32) | C++ / Metal | 60,4 s (0,5x) | ~2,5 GB | no disponible |
| PyTorch (MPS) | PyTorch / Metal | 45,2 s (0,7x) | ~4,0 GB | no disponible |

La comparativa se limita a los motores de inferencia recogidos en la model card. No se dispone de datos de otros sistemas de transcripción musical (por ejemplo, Basic Pitch o MT3) en la información proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorización; cualquier producto derivado hereda esta restricción.
- Dependencia exclusiva de Apple Silicon y MLX: no es desplegable en servidores Linux con GPU NVIDIA, lo que limita su uso en producción a gran escala.
- La model card no documenta sesgos del dataset de entrenamiento ni su composición, por lo que se desconoce el comportamiento en géneros poco representados (música no occidental, microtonal, percusiva sin altura definida).
- Riesgo de errores de transcripción en pasajes polifónicos densos, con percusión fuerte o con mezclas muy comprimidas; no se han publicado métricas de calidad (F1 de notas) que permitan cuantificarlo.
- El rendimiento medido corresponde a un único hardware (M2 Pro, 32 GB); en chips de gama baja o con menos memoria unificada la velocidad y el consumo pueden degradarse.
- La longitud máxima de audio procesable no está documentada; el benchmark más largo es de 174,4 s.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente del port.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satoripoyopoyo/SheetSage2-MLX
- Modelo original SheetSage2: https://huggingface.co/m-a-p/SheetSage2
- Artículo YuE2 (arXiv:2609.33757): https://arxiv.org/abs/2609.33757
- Página del artículo en Hugging Face: https://huggingface.co/papers/2609.33757
- Project page de YuE2: https://map-yue2.github.io/
- Código del proyecto YuE: https://github.com/multimodal-art-projection/YuE
- Repositorio del port MLX: https://github.com/RINkir64/sheetsage-mlx
- Framework MLX de Apple: https://github.com/ml-explore/mlx
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
- abcjs (renderizado de partituras HTML): https://paulrosen.github.io/abcjs/
