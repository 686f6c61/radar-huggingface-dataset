# vanch007/GroovaMusic-mlx-8bit

## Resumen

GroovaMusic-mlx-8bit es una conversión a cuantización de 8 bits en formato MLX del modelo inclusionAI/GroovaMusic (denominado "Producer"), desarrollado por Ant Group. Se trata de un modelo de generación de música a partir de texto y letras (text-to-music y lyrics-to-song) que produce audio estéreo a 48 kHz, pensado para ejecutarse en Apple Silicon sin necesidad de PyTorch, CUDA ni FlashAttention 2 en tiempo de ejecución.

El problema que resuelve esta variante concreta es el pico de memoria transitorio de 12,56 GB que provoca la carga del checkpoint oficial en FP32 en Macs de 16 GB y 24 GB. Al convertir los pesos de `groova/model.safetensors` a 8 bits afines con `group_size=64`, el pico de memoria durante la carga baja a 5,31 GB medidos en un M3 Max de 128 GB, manteniendo el decodificador VAE (BigVGAN v2) en FP32 para preservar la paridad numérica (coseno de 1,000000 frente a PyTorch CPU).

Es relevante ahora porque permite inferencia local de generación musical en hardware de consumo de Apple, con un repositorio de 4,10 GB en disco y memoria residente activa de 4,09 GB, integrado en la librería mlx-audio mediante una rama de desarrollo específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base GroovaMusic; decodificador BigVGAN v2 48 kHz estéreo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines MLX (`group_size=64`) para el modelo principal; VAE en FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | GroovaMusic Academic Research License (uso exclusivamente académico no comercial) |
| Formato de pesos | safetensors (MLX); `groova/model.safetensors` 3,63 GB y `msvae/model.safetensors` 0,454 GB |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tamano total del repo | 4,10 GB (3,81 GiB) |
| Frecuencia de muestreo de salida | 48.000 Hz, estéreo (2 canales) |
| Libreria | mlx-audio |
| Pipeline | text-to-audio |
| Modelo base | inclusionAI/GroovaMusic |
| Requiere | PR #1481 de Neywa-Labs/mlx-audio (rama `feat/groovamusic`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni la composición del conjunto de entrenamiento, el número de tokens o las fases de alineación (RLHF/DPO). Lo que sí se documenta es que el sistema combina un modelo generativo en `groova/model.safetensors` (convertido de FP32 a 8 bits afines) con un decodificador `msvae/model.safetensors` basado en BigVGAN v2 que produce audio estéreo a 48 kHz.

La innovación técnica de esta variante es puramente de despliegue: la cuantización a 8 bits con `group_size=64` reduce el pico de memòria de carga de 12,56 GB a 5,31 GB, manteniendo el VAE en FP32 para conservar la paridad numérica con la implementación de referencia en PyTorch. La model card menciona además una cadena de planificación opcional de partitura ABC a dos voces mediante la opción `--generate-score`. Los componentes upstream citados (BigVGAN, HiFi-GAN, Snake, alias-free-torch, julius, VoxCPM, Qwen2 y Transformers) sugieren el uso de bloques de atención y vocoders conocidos, pero no se ofrece una descripción arquitectónica completa.

## Capacidades

- Generación de música a partir de una descripción textual (caption) con control de estilo, tempo, compás e instrumentación, por ejemplo "Warm indie acoustic pop song at 100 BPM in 4/4, clear male vocal, fingerpicked guitar".
- Generación de canciones a partir de letras (lyrics-to-song), aceptando un fichero de letras como entrada.
- Síntesis de audio estéreo a 48 kHz con calidad verificada (`rms=0.1539`, salida finita).
- Generación en modo streaming (`--streaming`) y control de fidelidad mediante escala de classifier-free guidance (`--cfg-scale`).
- Planificación opcional de partitura ABC a dos voces como cadena de razonamiento previa a la síntesis (`--generate-score`).
- Inferencia pura en MLX sobre Apple Silicon, sin dependencias de PyTorch, CUDA ni FlashAttention 2 en tiempo de ejecución.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni multilingüismo.

## Casos de uso

- Prototipado musical en local: generar borradores de canciones completas (texto más letras) en un Mac de 16 GB o 24 GB sin acceso a GPU dedicada, algo viable gracias al pico de 5,31 GB con la cuantización de 8 bits.
- Investigación académica en generación de audio: el modelo y sus derivados están licenciados para investigación no comercial, por lo que sirve para experimentos reproducibles sobre modelos text-to-music con pesos abiertos y algoritmo de cuantización documentado.
- Generación de bandas sonoras para proyectos personales o académicos: la salida a 48 kHz estéreo permite integrar el audio en edición de vídeo sin remuestreo adicional.
- Estudio de cuantización de modelos de audio: esta variante ofrece una comparación directa con la versión 4 bits y BF16 del mismo autor para analizar el compromiso entre calidad, tamaño en disco y pico de memoria.
- Creación de demos interactivas en streaming: con `--streaming` y el control de `--cfg-scale`, se pueden montar demos que empiezan a reproducir audio antes de completar la generación.
- Benchmarking de rendimiento en Apple Silicon: las mediciones publicadas (memoria MLX pico y memoria residente) permiten comparar arquitecturas de Apple (M-series) en cargas de síntesis de audio.
- Evaluación de detección y procedencia de audio: la licencia permite explícitamente usar los pesos o sus salidas para entrenar sistemas de detección de audio IA, marcado de procedencia o anti-spoofing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K o equivalentes). El autor sí publica mediciones de memoria y calidad de salida en un Apple M3 Max con 128 GB:

| Metrica | Valor |
|---|---:|
| Tamano total del repo en disco | 4,10 GB (3,81 GiB) |
| `groova/model.safetensors` | 3,63 GB |
| `msvae/model.safetensors` (FP32 sin cambios) | 0,454 GB |
| Pico de memoria MLX durante la carga | 5,31 GB (frente a 12,56 GB del checkpoint oficial F32) |
| Memoria MLX residente activa | 4,09 GB |
| Pico de memoria MLX (generacion estereo de 3,2 s, 40 pasos) | 5,31 GB |
| `peak memory footprint` de macOS (`/usr/bin/time -l`) | 6,28 GB |
| Control de calidad de salida | 48.000 Hz, 2 canales, `rms=0.1539`, `finite=True` |

Entorno de medición: Apple M3 Max de 128 GB, `mlx 0.31.0`, Python 3.13, `load(repo_id, strict=True)` sin opciones adicionales.

## Requisitos de hardware

- Inferencia solo en Apple Silicon (MLX): no hay soporte documentado para CUDA, ROCm u otras plataformas en esta variante.
- Pico de memoria de 5,31 GB durante la carga y durante una generación de prueba de 3,2 s con 40 pasos en un M3 Max; memoria residente activa de 4,09 GB.
- El autor recomienda esta versión de 8 bits para Macs de 16 GB a 24 GB, y la versión de 4 bits para Macs de 16 GB con menor margen.
- Alternativas del mismo autor: `vanch007/GroovaMusic-mlx-4bit` (menor descarga y menor pico de carga) y `vanch007/GroovaMusic-mlx-bf16` (precisión nativa completa para Macs de 24 GB a 128 GB).
- Despliegue: exclusivamente mediante `mlx-audio`, instalando la rama `feat/groovamusic` del PR #1481. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que la generación de prueba de 3,2 s estéreo con 40 pasos cabe en el pico de 5,31 GB, sin cifras de velocidad por segundo de audio generado.

## Comparativa con modelos similares

| Modelo | Precision | Tamano en disco | Pico de memoria | Licencia | Plataforma |
|---|---|---|---|---|---|
| vanch007/GroovaMusic-mlx-8bit | 8 bits (`group_size=64`) | 4,10 GB | 5,31 GB | Académica no comercial | Apple Silicon (MLX) |
| vanch007/GroovaMusic-mlx-4bit | 4 bits (`group_size=64`) | no disponible | no disponible (el autor lo describe como el menor) | Académica no comercial | Apple Silicon (MLX) |
| vanch007/GroovaMusic-mlx-bf16 | BF16 | no disponible | no disponible | Académica no comercial | Apple Silicon (MLX) |
| inclusionAI/GroovaMusic (oficial) | FP32 | 11,93 GB (pesos) | 12,56 GB | Académica no comercial | PyTorch (CUDA/CPU) |

No se dispone de datos en la información proporcionada para comparar con otros modelos de generación musical de terceros (parámetros, contexto o métricas de calidad subjetiva). La comparativa se limita, por tanto, a las variantes del mismo modelo.

## Limitaciones y advertencias

- Licencia restrictiva: la GroovaMusic Academic Research License limita el uso a investigación académica no comercial. La sección 3 prohíbe explícitamente cualquier fin comercial, producto o acceso de pago; el despliegue en producción o flujos operativos rutinarios, gratuitos o de pago; las API de autoservicio, endpoints alojados, webs, apps o SDK que generen audio para terceros; y el uso de los pesos, derivados o salidas para entrenar, destilar o mejorar otros modelos de IA (salvo detección de audio IA, procedencia o anti-spoofing).
- Es un derivado modificado de inclusionAI/GroovaMusic; la propia model card indica el aviso de modificación exigido por la sección 4 de la licencia.
- Dependencia de una rama no fusionada de mlx-audio (PR #1481, rama `feat/groovamusic` del repositorio de vanch007), lo que implica riesgo de API inestable.
- Cuantización de 8 bits: el autor solo documenta paridad numérica para el VAE en FP32; no se publican métricas de degradación de calidad perceptual del modelo cuantizado frente al BF16 o al FP32.
- Sin datos sobre sesgos, riesgo de alucinación musical, idiomas soportados ni longitudes máximas de letra o caption.
- Exclusivo para Apple Silicon: no utilizable en hardware NVIDIA o AMD en esta variante.
- Sin datos de rendimiento (latencia, throughput) más allá de las mediciones de memoria, lo que dificulta dimensionar cargas en producción incluso en contextos académicos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria documentada.
- El aviso de modificación no detalla cambios de configuración más allá de los metadatos de cuantización MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/GroovaMusic-mlx-8bit
- Licencia: https://huggingface.co/vanch007/GroovaMusic-mlx-8bit/blob/main/LICENSE.txt
- Modelo base: https://huggingface.co/inclusionAI/GroovaMusic
- Repositorio upstream en GitHub: https://github.com/inclusionAI/GroovaMusic
- Paper: https://arxiv.org/abs/2612.48515
- PR de mlx-audio #1481: https://github.com/Neywa-Labs/mlx-audio/pull/1481
- Rama de trabajo del autor: https://github.com/vanch007/mlx-audio (rama `feat/groovamusic`)
- Variante 4 bits: https://huggingface.co/vanch007/GroovaMusic-mlx-4bit
- Variante BF16: https://huggingface.co/vanch007/GroovaMusic-mlx-bf16
- Componentes upstream citados: https://github.com/NVIDIA/BigVGAN , https://github.com/jik876/hifi-gan , https://github.com/EdwardDixon/snake , https://github.com/junjun3518/alias-free-torch , https://github.com/adefossez/julius , https://github.com/OpenBMB/VoxCPM , https://github.com/QwenLM/Qwen2 , https://github.com/huggingface/transformers
