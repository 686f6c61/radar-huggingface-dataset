# StudioYebisu-ship-it/Haas-ja-v1.0-Ternary

## Resumen

Haas-ja-v1.0-Ternary es una versión comprimida a pesos ternarios (tres valores) del modelo de reconocimiento automático de voz japonés third-intelligence/Haas-ja-v1.0, publicada de forma no oficial por StudioYebisu-ship-it. Su objetivo es reducir el coste de almacenamiento e inferencia del modelo base sin renunciar a precisión: pasa de 1.175,29 MiB a 166,54 MiB, lo que supone una reducción del 85,83 %.

Es relevante porque permite ejecutar un modelo ASR de 1,17 GiB en CPU con rendimiento de 36,4 veces tiempo real (mediana de 304,7 ms para 11,10 s de audio en un Ryzen 9 7950X3D, 8 hilos, BF16), algo útil para transcripción offline, subtitulado en directo y despliegues en entornos sin GPU. El repositorio incluye tokénizador SentencePiece empotrado en el propio `.safetensors` y scripts PyTorch autónomos (`haas.py`, `packing.py`, `live.py`) para inferencia 100 % offline. No soporta síntesis de voz (TTS).

El alcance idiomático es únicamente japonés (`ja`), la licencia es Apache 2.0 y el modelo no está afiliado a Third Intelligence. La evaluación publicada se limita a FLEURS japonés (conjunto de test completo, 650 elementos), por lo que no hay datos de otros dominios como audio de conversación, ruido o nombres propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento de voz derivado de third-intelligence/Haas-ja-v1.0; la model card no detalla el tipo de arquitectura ni los componentes encoder/decoder) |
| Parámetros totales | No disponible en número de parámetros; el repo pesa 0,2 GB y el archivo de pesos `haas-ja-ternary.safetensors` ocupa 166,54 MiB (174.627.045 bytes) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; la transcripción se segmenta en porciones de hasta 30 segundos |
| Tipos de cuantización | Ternaria (pesos almacenados con tres valores) en formato `safetensors`; en inferencia se desempaqueta a BF16 (CPU con AVX-512 BF16/AMX BF16 o GPU con `--device cuda`) o a FP32 si la CPU no soporta BF16 |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` propio con vocabulario SentencePiece embebido (no compatible como NeMo nativo; requiere `haas.py` y `packing.py`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (tipo de encoder, decodificador, número de capas ni dimensión de los modelos ocultos) ni los datos de entrenamiento del modelo base third-intelligence/Haas-ja-v1.0. Lo único documentado es que se trata de una derivación cuantizada del original y que el archivo distribuye pesos ternarios empaquetados junto con un tokénizador SentencePiece dentro del `.safetensors` (SHA-256: `d213d05ce39b86a345ed165eec036d3620b040c0945ca66508297b98d3b5d84f`).

El procedimiento aplicado es la cuantización ternaria de los pesos del modelo original: la compresión se aplica al almacenamiento en disco y los tensores se expanden en el momento de la carga. La precisión retenida frente al modelo base se mide en FLEURS japonés: el original obtiene 4,16 % de CER (1.360 errores) y la versión ternaria 5,68 % en CUDA BF16 (1.854 errores) o 5,69 % en CPU BF16 con 8 hilos (1.857 errores). No se publican detalles sobre datos de entrenamiento, RLHF, DPO o innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento automático de voz (ASR) en japonés, tanto de ficheros de audio como de micrófono en directo (`live.py --mic`).
- Transcripción offline sin conexión: el vocabulario SentencePiece va embebido y solo se requieren los scripts PyTorch incluidos.
- Segmentación automática de audio largo: los clips de más de 30 segundos se dividen en tramos de bajo volumen.
- Ejecución en CPU y GPU: por defecto usa CPU; con `--device cuda` aprovecha GPU.
- Concurrencia/batch: el script de evaluación permite lotes (batch 16 en GPU, batch 8 en CPU) y decodificación con el mismo decodificador que el modelo base.
- No soporta síntesis de voz (TTS).
- No soporta diarización de hablantes, marcas de tiempo ni diccionarios personalizados.
- No soporta etiquetas think ni modos de razonamiento (es un modelo ASR).
- No dispone de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Transcripción offline de reuniones en japonés: `haas.py` procesa ficheros `.wav` sin conexión y sin GPU, lo que permite ejecutar el pipeline en portátiles o servidores CPU con una huella de modelo de 166,54 MiB en disco.
- Subtitulado en directo desde micrófono: `live.py --mic` captura entrada de audio con `sounddevice` (PortAudio) y genera leyendas en tiempo real; a 36,4 veces tiempo real en CPU hay margen amplio frente a la duración del habla.
- Ingesta de audio en servidores sin GPU: el modelo cabe en memoria CPU BF16 (~1,16 GiB de tensores) y no depende de CUDA, lo que simplifica el despliegue en contenedores estándar.
- Integración en aplicaciones de escritorio: con un `.safetensors` de 166,54 MiB y un `.py` de 11,6 KiB, el empaquetado del modelo es viable en aplicaciones locales que no pueden descargar modelos de gigabytes.
- Investigación y evaluación reproducible: el repositorio incluye los scripts de evaluación y las gráficas `size_vs_cer.png`, `cpu_speed.png` y `retention_overview.png`, útiles para replicar la comparativa de CER en FLEURS japonés.
- Integración con OpenHinoVoice: la documentación incluye el procedimiento (rama `feature/haas-local`, `docs/haas-redux.md`) para colocar los pesos en `output/haas-ja-ternary.safetensors` junto a `haas.py`, `packing.py` y `LICENSE`.
- Prototipado de ASR japonés en entornos con recursos limitados, como CI o máquinas de desarrollo, gracias al fallback automático a FP32 cuando la CPU no soporta BF16.

## Benchmarks y rendimiento

Evaluación sobre Google FLEURS japonés (test completo, 650 elementos, 8.511,12 s de audio, 32.655 caracteres de referencia tras normalización). Condiciones: RTX 4090 con encoder BF16 y batch 16 en las filas GPU; AMD Ryzen 9 7950X3D con encoder BF16, 8 hilos y batch 8 en la fila CPU; PyTorch 2.11.0+cu128.

| Modelo | Tamaño | Dispositivo / precisión | Batch | Errores | CER | Vacíos |
|---|---:|---|---:|---:|---:|---:|
| Haas-ja-v1.0.nemo (base) | 1.175,29 MiB | CUDA BF16 | 16 | 1.360 | 4,16 % | 0 |
| Haas-ja-v1.0-Ternary | 166,54 MiB | CUDA BF16 | 16 | 1.854 | 5,68 % | 0 |
| Haas-ja-v1.0-Ternary | 166,54 MiB | CPU BF16 (8 hilos) | 8 | 1.857 | 5,69 % | 0 |

- CER calculado tras normalización NFKC y minúsculas, eliminando espacios y puntuación Unicode; no equivale a la métrica oficial JACER.
- Velocidad en CPU: para 11,10 s de audio, mediana de 304,7 ms tras calentar (rango 286,2–315,4 ms), 36,4 veces tiempo real, sin contar ~0,46 s de carga de modelo ni arranque de Python.
- No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible: el modelo es exclusivamente ASR.

## Requisitos de hardware

- Disco: 166,54 MiB para `haas-ja-ternary.safetensors` más scripts y assets del repositorio (tamaño total del repo: 0,2 GB).
- Memoria en inferencia CPU BF16 (AVX-512 BF16/AMX BF16): ~1,16 GiB para los tensores del modelo.
- Memoria en inferencia CPU FP32 (sin soporte BF16): ~2,3 GiB para los tensores del modelo.
- GPU: `--device cuda` habilita inferencia en GPU; el modelo base se evaluó en RTX 4090 con encoder BF16 y batch 16. No se publican requisitos de VRAM concretos para la versión ternaria.
- Cabe en GPU de consumo: sí, con gran margen, al ser de tamaño similar al base y con tensores expandidos a BF16; no se detalla la VRAM exacta.
- Opciones de despliegue: scripts propios `haas.py` (CLI e inferencia) y `live.py` (micrófono/fichero en streaming) con PyTorch; `sounddevice` (PortAudio) solo es necesario para `--mic`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un LLM y el formato `.safetensors` es propio).
- Latencia: 304,7 ms de mediana para 11,10 s de audio en Ryzen 9 7950X3D con 8 hilos y BF16; ~0,46 s de carga de modelo más tiempo de arranque de Python.
- Throughput: 36,4 veces tiempo real en el entorno CPU indicado.
- Fallback: las CPU sin AVX-512 BF16/AMX BF16 pasan automáticamente a FP32, lo que implica el doble de memoria y presumiblemente menor rendimiento (el dato de latencia en FP32 no se publica).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | CER FLEURS JA | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|
| Haas-ja-v1.0-Ternary | 166,54 MiB | No disponible (segmentos de hasta 30 s) | 5,68 % (CUDA BF16) / 5,69 % (CPU BF16) | Apache 2.0 | HF: StudioYebisu-ship-it/Haas-ja-v1.0-Ternary |
| third-intelligence/Haas-ja-v1.0 (base) | 1.175,29 MiB | No disponible (segmentos de hasta 30 s) | 4,16 % (CUDA BF16) | No disponible en esta ficha | HF: third-intelligence/Haas-ja-v1.0 |
| Otros modelos ASR en japonés (p. ej. Whisper, NeMo Canary) | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

El único punto de comparación con datos publicados en el repositorio es el modelo base: la versión ternaria pierde 1,52 puntos de CER (de 4,16 % a 5,68 %) y 494 errores adicionales (de 1.360 a 1.854) sobre 650 elementos, a cambio de una reducción de tamaño del 85,83 %. No hay comparación con otros sistemas ASR japoneses en la documentación disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un modelo ASR en japonés, el rendimiento fuera de ese idioma no está garantizado ni evaluado.
- Riesgo de alucinación: no medido; el CER del 5,68 % implica ~1.854 errores de carácter en 32.655 caracteres en FLEURS, y no se reportan errores de inserción, borrado o sustituciones detallados.
- La métrica publicada (CER con normalización NFKC, minúsculas, sin espacios ni puntuación) no equivale a JACER oficial, y no hay datos para audio con ruido, conversación ni nombres propios, ámbitos donde el CER real puede ser peor.
- Limitación fuerte de contexto/duración: los audios de más de 30 segundos se dividen por volumen bajo; no hay timestamps, diarización ni diccionarios personalizados.
- El formato `.safetensors` es propio y requiere `haas.py` y `packing.py`; no es cargable como NeMo nativo ni mediante librerías genéricas de `safetensors` que no conozcan el desempaquetado ternario.
- El repositorio no está afiliado a Third Intelligence; es una derivación no oficial. Antes de producción conviene verificar que la licencia del modelo base permita este uso (el paraguas del derivado es Apache 2.0).
- Requiere Python 3.11 o superior.
- Reproductibilidad del espacio de nombres del publicador: el ID de Hugging Face `StudioYebisu-ship-it` y la URL de GitHub `yebisu0529-ship-it` difieren; conviene comprobar la autoría real y la trazabilidad de los artefactos (SHA-256 publicado para los pesos: `d213d05ce39b86a345ed165eec036d3620b040c0945ca66508297b98d3b5d84f`).
- No hay soporte de TTS, y no se garantiza la precisión en dominios fuera del conjunto de evaluación.
- Repositorio recién publicado (creado el 15 de diciembre de 2026): sin descargas registradas y con 22 likes; no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.0-Ternary
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Integración OpenHinoVoice (rama feature/haas-local): https://github.com/yebisu0529-ship-it/OpenHinoVoice/tree/feature/haas-local
- Documentación de integración (docs/haas-redux.md): https://github.com/yebisu0529-ship-it/OpenHinoVoice/blob/feature/haas-local/docs/haas-redux.md
