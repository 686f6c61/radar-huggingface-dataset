# Vilfer/GigaAM-v4-Blood

## Resumen

GigaAM-v4-Blood es un port independiente de GigaAM v4 (ai-sage) desarrollado por Vilfer para reconocimiento automatico del habla (ASR) en ruso e ingles sobre Apple Silicon. No es un modelo nuevo: reutiliza los pesos originales sin reentrenamiento (checkpoints CTC, RNN-T, SSL y VAD, configuraciones y tokenizador) y sustituye el runtime de PyTorch por una implementacion propia en C++ sobre MLX y Metal, con soporte de la libreria Accelerate para primitivas recurrentes.

La relevancia practica esta en la eficiencia: en mediciones sobre M4 Max (36 GiB), el runtime Blood en FP16 procesa paquetes de streaming de 160 ms en 3,44–3,49 ms de mediana para RNN-T y 3,42 ms para CTC, frente a 14,89–15,41 ms del GigaAM v4 original en PyTorch con MPS, con un pico de memoria de unos 645 MiB frente a unos 2.477 MiB. Incluye ademas decodificacion en streaming, marcas de tiempo por palabra y deteccion de actividad de voz (VAD) con histeresis, todo ejecutable sin Python ni PyTorch.

El proyecto se distribuye como repositorio de 1,4 GB con licencia MIT, pensado para dictado, subtitulado y procesamiento de audio en local en Macs con Apple Silicon. No soporta pipelines de Transformers ni inferencia alojada; el binario se compila desde el codigo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (ASR basado en Conformer) y VAD Conformer; decodificadores CTC y RNN-T |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming por paquetes de 160 ms; 25 filas por segundo de embeddings acusticos) |
| Tipos de cuantizacion | FP16, FP32 e INT8 (opcion `--precision=int8` en streaming) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | MLX/Metal (snapshot de Hugging Face de 1,4 GB); embeddings SSL en float32 little-endian de 768 columnas |
| Modelo base | ai-sage/GigaAM-v4 |
| Libreria | MLX |
| Entrada de audio | PCM mono 16 kHz float32 little-endian (sin cabecera por stdin) o ficheros via FFmpeg |
| Requisitos del sistema | macOS 15 o superior, Apple Silicon, Xcode Command Line Tools, uv, FFmpeg |

## Arquitectura y entrenamiento

El modelo subyacente es GigaAM v4 de ai-sage, un sistema de reconocimiento de voz con arquitectura Zapformer para el bloque ASR y un Conformer especifico para VAD. El port Blood construye estos grafos en C++ y delega las primitivas tensoriales en MLX y Metal: log-mel, proyecciones de salida y kernels recurrentes mediante Accelerate. No hay datos en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o innovaciones de entrenamiento del modelo original.

El port incorpora dos decodificadores sobre los mismos pesos: CTC (con puntuacion y mayusculas por defecto, o salida de texto plano con `raw`) y RNN-T (reconocimiento en streaming end-to-end). Tambien ofrece la extraccion de embeddings acusticos del checkpoint SSL (768 dimensiones, aproximadamente 25 filas por segundo) y el VAD Conformer con histeresis. El procesamiento es por paquetes de 160 ms en streaming, con estado recurrente gestionado entre paquetes; la decodificacion agrupa tokens en palabras con marcas de tiempo estimadas sobre una rejilla de frames. El repositorio no describe tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en ruso e ingles (checkpoints CTC y RNN-T).
- Streaming en tiempo real por paquetes de 160 ms (opciones `--stream=160`, `--stream=320`, `--stream=640`).
- Marcas de tiempo por palabra (`--words`), estimadas por el modelo sobre rejilla de frames.
- Deteccion de actividad de voz (VAD) con histeresis, tambien en modo streaming.
- Extraccion de embeddings acusticos SSL (matriz float32 de 768 columnas, ~25 filas/s).
- Salida CTC con puntuacion y mayusculas, o texto plano con `raw`.
- Inferencia con precision FP16, FP32 e INT8.
- Interfaz de linea de comandos y API C en proceso, sin Python ni PyTorch.
- Entrada por fichero (m4a, wav via FFmpeg) o por stdin en PCM float32 mono 16 kHz sin cabecera.
- Un stream por proceso; la senal de fin de stdin fuerza el vaciado del ultimo tramo y de la ultima palabra.

## Casos de uso

- Dictado en local en Macs Apple Silicon: transcripcion de notas de voz y reuniones con el modo CTC o RNN-T, sin enviar audio a servicios externos ni requerir Python. La latencia de 3,4–3,5 ms por paquete de 160 ms permite experiencia interactiva.
- Subtitulado y cierres de video: el modo RNN-T con `--words` genera transcripciones con marcas de tiempo por palabra, utiles para generar subtitulos SRT/VTT a partir de audio de 16 kHz.
- Pipelines de streaming a baja latencia: la entrada por stdin con paquetes PCM permite integrar el decodificador en aplicaciones de captura de audio en tiempo real, con el proceso gestionando estado entre paquetes y vaciando al cerrar el flujo.
- Segmentacion de audio con VAD: el VAD Conformer con histeresis (`./giga recording.wav vad` o en streaming `--stream=640`) permite detectar y aislar turnos de voz antes de transcribir, reduciendo audio inutil e infecciones.
- Procesamiento de audio largo por lotes: el pico de memoria de ~645 MiB en FP16 (frente a ~2.477 MiB del original en PyTorch) hace viable procesar horas de grabaciones en serie en un solo Mac sin agotar memoria.
- Extraccion de caracteristicas acusticas para modelos propios: la opcion SSL escribe una matriz float32 de 768 columnas con ~25 filas por segundo, util como representacion para clasificacion de audio, biometria de voz o analisis forense.
- Herramientas embebidas sin Python: la API C en proceso y el ejecutable unico permiten integrar ASR en aplicaciones nativas de macOS o en scripts de automatizacion sin dependencias de Python ni PyTorch.

## Benchmarks y rendimiento

Latencia de streaming con marcas de tiempo por palabra (RNN-T), sobre 24 grabaciones FLEURS en ruso e ingles, 1.639 paquetes de 160 ms por runtime, M4 Max con 36 GiB (Blood vs. portes alternativos; todos con 34 errores en 507 palabras, WER 6,71%):

| Runtime | Precision | Mediana | p95 | Memoria pico | WER |
|---|---|---:|---:|---:|---:|
| Blood | FP16 | 3,49 ms | 3,67 ms | 645,9 MiB | 6,71% |
| Aystream | FP16 | 6,50 ms | 7,30 ms | 673,8 MiB | 6,71% |
| Vanch007 | FP16 | 6,80 ms | 7,06 ms | 784,9 MiB | 6,71% |
| Blood | FP32 | 5,41 ms | 5,51 ms | 1.232,7 MiB | 6,71% |
| Aystream | FP32 | 8,70 ms | 9,45 ms | 1.583,6 MiB | 6,71% |
| Vanch007 | FP32 | 8,74 ms | 8,99 ms | 1.664,1 MiB | 6,71% |
| Pantafive | FP32 | 9,87 ms | 10,50 ms | 1.167,1 MiB | 6,71% |

Comparativa Blood frente a GigaAM v4 original en PyTorch MPS (streaming sostenido de 160 ms sin marcas de tiempo; medias de dos ejecuciones de 2,5 s; WER medido aparte con la cabeza raw sobre 200 grabaciones FLEURS en ruso y 200 en ingles):

| Decodificador | Runtime | Mediana | p95 | Memoria pico | WER ruso | WER ingles |
|---|---|---:|---:|---:|---:|---:|
| RNN-T | Blood FP16 | 3,44 ms | 3,54 ms | 645,15 MiB | 5,60% | 7,77% |
| RNN-T | Blood FP32 | 5,38 ms | 5,47 ms | 1.232,09 MiB | 5,60% | 7,77% |
| RNN-T | GigaAM v4 original FP32 | 15,41 ms | 17,45 ms | 2.477,07 MiB | 5,60% | 7,77% |
| CTC | Blood FP16 | 3,42 ms | 3,51 ms | 631,71 MiB | 5,85% | 8,00% |
| CTC | Blood FP32 | 5,35 ms | 5,43 ms | 1.235,85 MiB | 5,85% | 8,00% |
| CTC | GigaAM v4 original FP32 | 14,89 ms | 15,81 ms | 2.463,55 MiB | 5,85% | 8,00% |

En streaming sostenido RNN-T, la potencia media de todo el chip fue de 27,04 W para Blood FP16 y 14,84 W para GigaAM v4 original. Las cifras de latencia incluyen la E/S de la tuberia; la captura de audio, la carga inicial y el vaciado final anaden tiempo. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La muestra de 507 palabras es demasiado pequena para establecer precision sobre otros tipos de habla.

## Requisitos de hardware

- Plataforma obligatoria: Mac con Apple Silicon y macOS 15 o superior; no funciona en CPU x86, GPU NVIDIA ni Linux.
- VRAM unificada: pico de ~645 MiB en FP16 (RNN-T) o ~632 MiB (CTC); ~1.233 MiB en FP32; el repo completo con checkpoints pesa 1,4 GB en disco. El modo INT8 esta disponible pero sin cifras de memoria publicadas.
- GPU recomendadas: Apple M4 Max (medido, 36 GiB). No hay cifras publicadas para M1, M2, M3 u otras configuraciones.
- Cabe en cualquier Mac Apple Silicon reciente por consumo de memoria (menos de 1 GiB en FP16); el rendimiento en modelos base no esta documentado.
- Despliegue: ejecutable nativo compilado desde fuente con `setup.sh` y `build.sh` (`uv`, Xcode Command Line Tools y FFmpeg). No soporta vLLM, TGI, llama.cpp, Ollama ni piplines de Transformers; usa MLX y Metal directamente.
- Latencia y throughput: ~3,4–3,5 ms por paquete de 160 ms en FP16, es decir, aproximadamente 45 paquetes por segundo procesables frente a los 6,25 paquetes/s de audio real, margen amplio para tiempo real. p95 de 3,54–3,67 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Streaming | VAD | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| GigaAM-v4-Blood (este) | no disponible | paquetes de 160 ms | Si (160/320/640 ms) | Si | MIT | Apple Silicon (MLX/Metal) |
| GigaAM v4 original (ai-sage) | no disponible | paquetes de 160 ms | Si (PyTorch MPS) | Si | MIT | PyTorch (CPU/CUDA/MPS) |
| Port Aystream | no disponible | paquetes de 160 ms | Si | no disponible | no disponible | Apple Silicon |
| Port Vanch007 | no disponible | paquetes de 160 ms | Si | no disponible | no disponible | Apple Silicon |
| Port Pantafive | no disponible | paquetes de 160 ms | Si | no disponible | no disponible | Apple Silicon |

En rendimiento medido, Blood FP16 es el mas rapido y con menor memoria pico de los cuatro portes comparados (3,49 ms y 645,9 MiB en RNN-T con marcas de tiempo), mientras que el original en PyTorch es entre 4 y 4,5 veces mas lento y consume casi 4 veces mas memoria. Todos los portes evaluados obtuvieron el mismo WER (6,71%) en la muestra de 24 grabaciones, al compartir pesos.

## Limitaciones y advertencias

- Solo ruso e ingles; no hay evaluacion de otros idiomas.
- Riesgo de omision o confusion de palabras, especialmente con ruido, acentos y hablantes solapados; revisar transcripciones importantes contra el audio.
- Las marcas de tiempo por palabra son estimaciones del modelo sobre una rejilla de frames, no alineaciones exactas.
- La evaluacion de WER se basa en muestras pequenas (200+200 grabaciones FLEURS y 507 palabras en la comparativa de portes); no garantiza precision en otros dominios de habla.
- Requiere compilar desde fuente en cada Mac objetivo, porque el wheel de MLX debe coincidir con la version de macOS.
- No soporta pipelines de Transformers ni inferencia alojada; no es un paquete instalable via pip.
- Un proceso gestiona un solo stream; las utterances no relacionadas necesitan un proceso nuevo.
- La potencia media del chip en streaming RNN-T FP16 (27,04 W) es casi el doble que la del original en PyTorch (14,84 W), lo que puede afectar a portatiles con bateria.
- Licencia MIT: uso comercial permitido conservando el aviso de copyright; el proyecto preserva el aviso MIT upstream.
- No hay datos sobre parametros del modelo, sesgos conocidos ni comportamiento con audio de baja calidad (telefono, 8 kHz).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vilfer/GigaAM-v4-Blood
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Documentacion de la API C: API.md (en el repositorio)
- Mediciones de streaming: benchmarks/REPLAY.md (en el repositorio)
- Comparativa con PyTorch original: benchmarks/RESULTS.md (en el repositorio)
- Diagnostico M4 Pro: benchmarks/STREAMING.md (en el repositorio)
- Comparativa de portes: benchmarks/PORTS.md (en el repositorio)
- Informe de reposo: benchmarks/IDLE.md (en el repositorio)
- Codigo fuente Blood: src/Main.blood y src/Metal.cpp (en el repositorio)
