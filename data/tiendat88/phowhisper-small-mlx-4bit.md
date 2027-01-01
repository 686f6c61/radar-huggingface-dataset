# Tiendat88/PhoWhisper-small-mlx-4bit

## Resumen

PhoWhisper-small-mlx-4bit es una cuantización de 4 bits del modelo vinai/PhoWhisper-small, un sistema de reconocimiento automático del habla (ASR) especializado en vietnamita. La conversión ha sido realizada por el usuario Tiendat88 de forma comunitaria y no está afiliada a VinAI, el desarrollador original del modelo base. El resultado pesa 139 MB y está pensado para ejecutarse en Apple silicon mediante la librería mlx-whisper.

El modelo parte de la arquitectura Whisper-small de OpenAI (transformer encoder-decoder) afinada por VinAI para vietnamita, y aquí se comprime cuantizando capas Linear y Embedding a 4 bits con group_size=64, manteniendo el resto en 16 bits. Con una longitud de contexto acústico propia de Whisper-small (ventanas de 30 segundos de audio) y una ventana de texto de 448 tokens, cubre transcripción de voz en vietnamita en equipos de consumo.

Su relevancia radica en que permite ASR vietnamita local en Mac con un modelo de apenas 139 MB y pico de memoria de 1,2 GB, a cambio de una degradación moderada del WER frente a la versión 16 bits (13,94 frente a 13,30 en FLEURS vi).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) cuantizado a 4 bits en MLX |
| Parametros totales | No disponible (el modelo base Whisper-small tiene aproximadamente 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s; ventana de texto de 448 tokens (estándar Whisper-small, no indicado explícitamente en la ficha) |
| Tipos de cuantizacion | 4 bits con group_size=64 en capas Linear y Embedding; resto en 16 bits |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | BSD 3-Clause (Copyright 2024 VinAI) |
| Formato de pesos | MLX (pesos cuantizados para Apple silicon, librería mlx-whisper) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper-small de OpenAI: un encoder que procesa espectrogramas de audio de 30 segundos y un decoder autoregresivo que genera tokens de texto. VinAI afinó el modelo base para vietnamita en el trabajo PhoWhisper (ICLR 2024 Tiny Papers). Esta versión concreta es una cuantización post-entrenamiento a 4 bits de las capas Linear y Embedding, con group_size=64, dejando el resto de capas en 16 bits; no se ha realizado un reentrenamiento posterior.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión es comunitaria y no está avalada por VinAI.

## Capacidades

- Reconocimiento automático del habla en vietnamita con salida en texto.
- Transcripción de clips de audio de hasta 30 segundos (ventana estándar de Whisper-small).
- Ejecución local en Apple silicon mediante mlx-whisper.
- Funciona mejor con `without_timestamps=True`: el autor advierte de que los modelos PhoWhisper-small pueden omitir o repetir texto al forzar marcas temporales.
- Soporte de audio en ficheros habituales (mp3, wav, etc.) a través de ffmpeg.
- No dispone de capacidades de traducción, diarización de hablantes, tool calling ni agentes.

## Casos de uso

- Transcripción local de notas de voz en Mac: el modelo convierte grabaciones cortas a texto vietnamita sin conexión ni servicios en la nube, con 139 MB de disco y 1,2 GB de memoria.
- Subtitulado de clips breves en vietnamita: útil para vídeos de menos de 30 segundos donde no se requieren marcas temporales precisas; el autor recomienda evitar timestamps por riesgo de omisiones.
- Dictado en aplicaciones de escritorio para macOS: integrable vía mlx-whisper para convertir voz en texto en herramientas de productividad sin depender de APIs externas.
- Procesamiento por lotes de entrevistas o encuestas en vietnamita: dividiendo el audio en fragmentos de 30 segundos, se puede transcribir en local con coste cero de inferencia.
- Prototipado de asistentes de voz en vietnamita: como pieza de ASR en un pipeline en Apple silicon para pruebas de concepto o demos.
- Indexación y búsqueda de archivos de audio en vietnamita: transcribir y almacenar el texto para búsqueda semántica o por palabras clave.

## Benchmarks y rendimiento

WER (%) sobre conjuntos de 300 clips aleatorios del conjunto de test. Menor es mejor.

| Modelo | Tamano | FLEURS vi | Common Voice 17 vi | Pico de memoria |
|---|---|---|---|---|
| Original PyTorch (vinai/PhoWhisper-small) | No disponible | 13,00 | 10,56 | No disponible |
| 16-bit MLX (sin cuantizar) | 481 MB | 13,30 | 11,46 | 1,5 GB |
| 8-bit MLX | 258 MB | 13,16 | 11,42 | 1,2 GB |
| 4-bit MLX (este modelo) | 139 MB | 13,94 | 11,60 | 1,2 GB |

Diferencia de WER frente a 16 bits (IC 95% bootstrap pareado):

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0,38 a +0,03 | -0,31 a +0,18 |
| 4-bit | +0,14 a +1,16 | -0,76 a +1,05 |

Método: decoding greedy (`temperature=0`), `language="vi"`, `without_timestamps=True`; normalización con minúsculas, sin puntuación y unificación de la posición del acento tonal. El autor señala que el modelo escribe los números en palabras mientras las referencias de FLEURS usan dígitos, lo que infla el WER en ese conjunto.

## Requisitos de hardware

- VRAM/memoria: pico de 1,2 GB según el autor; modelo de 139 MB en disco.
- Hardware objetivo: Apple silicon (Mac con chip Apple), único soportado por la librería MLX.
- GPU dedicadas (NVIDIA, AMD) no aplican: MLX está pensado para chips de Apple.
- Cabe holgadamente en cualquier Mac con chip Apple M1 o posterior.
- Despliegue: exclusivamente mediante mlx-whisper (requiere ffmpeg). No hay versión GGUF ni soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | WER FLEURS vi | WER CV17 vi | Licencia | Plataforma |
|---|---|---|---|---|---|
| PhoWhisper-small-mlx-4bit | 139 MB | 13,94 | 11,60 | BSD 3-Clause | Apple silicon (MLX) |
| PhoWhisper-small-mlx-8bit | 258 MB | 13,16 | 11,42 | BSD 3-Clause | Apple silicon (MLX) |
| PhoWhisper-small MLX 16-bit | 481 MB | 13,30 | 11,46 | BSD 3-Clause | Apple silicon (MLX) |
| vinai/PhoWhisper-small (PyTorch) | No disponible | 13,00 | 10,56 | BSD 3-Clause | GPU/CPU (PyTorch) |

## Limitaciones y advertencias

- La cuantización a 4 bits degrada el WER respecto a 16 bits en FLEURS vi (+0,64 puntos); el intervalo de confianza del 4-bit es amplio (+0,14 a +1,16), por lo que la pérdida puede ser mayor en otras distribuciones.
- No se ha evaluado con audio largo, ruidoso, con solapamiento de hablantes ni con llamadas telefónicas.
- El modelo puede omitir o repetir texto si se le piden marcas temporales; el autor recomienda `without_timestamps=True`.
- Sólo vietnamita; no ofrece traducción ni reconocimiento multilingüe.
- Cualquier número se genera en palabras, lo que complica el postprocesado en dominios con cifras (fechas, importes, etc.).
- La licencia BSD 3-Clause permite uso comercial con atribución, pero es una conversión comunitaria no avalada por VinAI; para producción conviene contrastar con el modelo oficial.
- No hay garantías de mantenimiento de la conversión ni de compatibilidad con versiones futuras de mlx-whisper.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/PhoWhisper-small-mlx-4bit
- Modelo base: https://huggingface.co/vinai/PhoWhisper-small
- Versión 8-bit: https://huggingface.co/Tiendat88/PhoWhisper-small-mlx-8bit
- Librería mlx-whisper: https://pypi.org/project/mlx-whisper/
- Paper PhoWhisper: Le, Nguyen y Nguyen (2024), "PhoWhisper: Automatic Speech Recognition for Vietnamese", Proceedings of the ICLR 2024 Tiny Papers track.
