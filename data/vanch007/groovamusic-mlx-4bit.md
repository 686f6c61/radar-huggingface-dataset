# vanch007/GroovaMusic-mlx-4bit

## Resumen

GroovaMusic-mlx-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo inclusionAI/GroovaMusic (denominado "Producer"), un sistema de generación de música a partir de texto y letra desarrollado por Ant Group. La conversión la firma el usuario vanch007 y está pensada para ejecutarse exclusivamente en Apple Silicon mediante la librería mlx-audio, eliminando la dependencia de PyTorch, CUDA o FlashAttention 2 en tiempo de ejecución.

El objetivo de esta variante es reducir el pico de memoria transitorio al cargar el modelo: los pesos oficiales en FP32 (11,93 GB decimales) provocan un pico de 12,56 GB que impide cargarlos en Macs de 16 GB y 24 GB. Con la cuantización 4-bit affine (group_size=64) el repositorio ocupa 2,85 GB en disco y el pico de memoria MLX baja a 4,06 GB, manteniendo el decodificador de audio (BigVGAN v2, 48 kHz estéreo) en FP32 sin modificar para preservar la paridad numérica.

El modelo genera canciones estéreo a 48 kHz a partir de una descripción textual (`caption`) y un fichero de letra, con opción de planificación intermedia mediante partituras ABC de dos voces. Su uso está restringido a investigación académica no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generación de audio/música; decodificador BigVGAN v2 48 kHz estéreo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine con group_size=64 (variantes adicionales del mismo autor: 8-bit y BF16) |
| Idiomas soportados | No disponible |
| Licencia | GroovaMusic Academic Research License (solo investigación académica no comercial) |
| Formato de pesos | Safetensors (MLX); `groova/model.safetensors` en 4-bit y `msvae/model.safetensors` en FP32 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base inclusionAI/GroovaMusic ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la estructura del repositorio derivado: un componente principal (`groova/model.safetensors`) convertido de FP32 a 4-bit affine con group_size=64, y un decodificador de audio (`msvae/model.safetensors`) basado en BigVGAN v2 que produce audio estéreo a 48 kHz y que se copia literalmente en FP32 para conservar la paridad numérica (cos = 1,000000 frente a PyTorch CPU según el PR #1481).

La conversión añade metadatos estándar de cuantización MLX en `config.json` y `groova/config.json`. Entre las innovaciones documentadas del pipeline de inferencia destaca la generación en streaming (`--streaming`), la posibilidad de planificación en cadena de pensamiento mediante partituras ABC de dos voces (`--generate-score`) y el control de adherencia al texto mediante `--cfg-scale`. El modelo base está publicado en arXiv con el identificador 2612.48515.

## Capacidades

- Generación de música a partir de texto (text-to-music) con control de estilo, tempo, compás, instrumentación y tipo de voz mediante la descripción textual.
- Generación de canciones a partir de letra (lyrics-to-song), aceptando la letra desde fichero.
- Salida de audio estéreo a 48 kHz (2 canales) con decodificador BigVGAN v2.
- Planificación opcional de la estructura musical mediante partituras ABC de dos voces en cadena de pensamiento.
- Generación en streaming.
- Control de la fidelidad a la descripción mediante escala CFG (por ejemplo, 1,5 en el ejemplo de la model card).
- Ejecución pura en MLX sobre Apple Silicon, sin PyTorch, CUDA ni FlashAttention 2 en tiempo de ejecución.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento textual ni multilingüismo.

## Casos de uso

- Prototipado académico de generación musical: investigadores en síntesis de audio pueden generar canciones estéreo de 48 kHz a partir de descripciones y letras para estudiar modelos text-to-audio, con la ventaja de que el modelo cabe en Macs de 16 GB.
- Experimentación con planificación estructurada: el modo `--generate-score` permite investigar cómo la planificación en partituras ABC de dos voces afecta a la coherencia musical de la salida.
- Evaluación de cuantización: comparar las variantes 4-bit, 8-bit y BF16 del mismo autor sobre el mismo prompt permite medir el impacto de la cuantización en calidad de audio y memoria.
- Docencia y demostraciones en aula: al no requerir GPU NVIDIA ni PyTorch, el modelo se puede ejecutar en portátiles Apple Silicon para ilustrar pipelines de generación de audio.
- Investigación en detección y procedencia de audio: la licencia permite explícitamente el uso de pesos y salidas para detección de audio generado por IA, procedencia y anti-spoofing.
- Pruebas de integración en pipelines MLX: desarrolladores de la librería mlx-audio pueden usar este checkpoint para validar la rama `feat/groovamusic` (PR #1481) con carga estricta (`strict=True`) y sin flags adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad musical en la información disponible. La model card sí incluye mediciones de memoria y salida verificadas en un Apple M3 Max de 128 GB (mlx 0.31.0, Python 3.13):

| Metrica | Valor |
|---|---:|
| Tamano total del repo en disco | 2,85 GB (2,65 GiB) |
| `groova/model.safetensors` | 2,38 GB |
| `msvae/model.safetensors` (FP32 sin cambios) | 0,454 GB |
| Pico de memoria MLX durante la carga | 4,06 GB (frente a 12,56 GB del checkpoint F32 oficial) |
| Memoria MLX residente activa | 2,84 GB |
| Pico de memoria MLX (generación estéreo de 3,2 s, 40 pasos) | 4,06 GB |
| `peak memory footprint` de macOS (`/usr/bin/time -l`) | 4,79 GB |
| Control de calidad de salida | 48000 Hz, 2 canales, rms=0,2192, finite=True |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 4,06 GB en MLX durante la carga y durante una generación de prueba de 3,2 s con 40 pasos; huella de memoria del proceso de 4,79 GB según macOS.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). El autor indica que esta variante 4-bit está pensada para Macs de 16 GB; la variante 8-bit para 16-24 GB y la BF16 para 24-128 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica a esta conversión, que no usa CUDA en tiempo de ejecución.
- Despliegue: rama `feat/groovamusic` de mlx-audio (PR #1481 de Neywa-Labs), instalada con `pip install -e '.[music]'`; la generación se lanza con `python -m mlx_audio.music.generate`.
- Latencia y throughput: no disponibles; la model card solo reporta una generación de prueba de 3,2 s de audio estéreo con 40 pasos en un M3 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Precision | Tamano en disco | Pico de memoria de carga | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/GroovaMusic-mlx-4bit | 4-bit affine (group_size=64) | 2,85 GB | 4,06 GB (MLX) | Academic Research (no comercial) | Hugging Face, MLX |
| vanch007/GroovaMusic-mlx-8bit | 8-bit affine (group_size=64) | No disponible | No disponible | Academic Research (no comercial) | Hugging Face, MLX |
| vanch007/GroovaMusic-mlx-bf16 | BF16 | No disponible | No disponible | Academic Research (no comercial) | Hugging Face, MLX |
| inclusionAI/GroovaMusic (oficial) | FP32 | 11,93 GB (pesos `groova`) | 12,56 GB (pico transitorio) | Academic Research (no comercial) | Hugging Face, PyTorch |

No se dispone de datos de otros modelos comparables de text-to-music en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la GroovaMusic Academic Research License prohíbe cualquier uso comercial, producto o acceso de pago, el despliegue en producción o flujos operativos rutinarios (gratuitos o de pago), las APIs self-serve, endpoints de inferencia alojados, webs, apps o SDK que generen audio para terceros, y el uso de pesos, derivados o salidas para entrenar, destilar o mejorar otros modelos de IA (salvo detección de audio, procedencia o anti-spoofing).
- Esta variante es una modificación derivada del modelo oficial (aviso de modificación, sección 4 de la licencia); el copyright corresponde a Ant Group (2026).
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU convencional sin reconversión.
- La cuantización 4-bit puede degradar la calidad de audio frente a FP32/BF16; no se han publicado métricas comparativas de calidad en la información disponible.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción ni de validación comunitaria.
- Requiere instalar una rama no fusionada de mlx-audio (PR #1481), lo que implica riesgo de cambios de API y de mantenimiento.
- El uso de componentes de terceros (BigVGAN, HiFi-GAN, Snake, alias-free-torch, julius, VoxCPM, Qwen2) queda sujeto a sus licencias respectivas (MIT y Apache-2.0).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/GroovaMusic-mlx-4bit
- Modelo base: https://huggingface.co/inclusionAI/GroovaMusic
- Repositorio GitHub del modelo base: https://github.com/inclusionAI/GroovaMusic
- Paper: https://arxiv.org/abs/2612.48515
- PR de mlx-audio: https://github.com/Neywa-Labs/mlx-audio/pull/1481
- Rama de trabajo del autor: https://github.com/vanch007/mlx-audio
- Variante 8-bit: https://huggingface.co/vanch007/GroovaMusic-mlx-8bit
- Variante BF16: https://huggingface.co/vanch007/GroovaMusic-mlx-bf16
- Licencia: https://huggingface.co/vanch007/GroovaMusic-mlx-4bit/blob/main/LICENSE.txt
- BigVGAN: https://github.com/NVIDIA/BigVGAN
- HiFi-GAN: https://github.com/jik876/hifi-gan
- Snake: https://github.com/EdwardDixon/snake
- alias-free-torch: https://github.com/junjun3518/alias-free-torch
- julius: https://github.com/adefossez/julius
- VoxCPM: https://github.com/OpenBMB/VoxCPM
- Qwen2: https://github.com/QwenLM/Qwen2
- Transformers: https://github.com/huggingface/transformers
