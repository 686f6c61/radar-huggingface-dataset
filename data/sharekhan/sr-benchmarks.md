# SharekhaN/sr-benchmarks

## Resumen

`SharekhaN/sr-benchmarks` no es un modelo único, sino un repositorio de benchmarks que documenta trece configuraciones de superresolución de imagen 2× orientadas a anime ("Animefilm 2× SR Benchmarks"). El autor, SharekhaN, publica los resultados de entrenamiento de cada arquitectura (PSNR, SSIM, TOPIQ, velocidad en iteraciones por segundo, VRAM y tamaño del checkpoint) junto con los artefactos de entrenamiento: configuraciones YAML de traiNNer-redux, ficheros de arquitectura en Python, logs de TensorBoard y validaciones PNG cada 50.000 pasos.

El problema que resuelve es la falta de una comparativa reproducible y extensible —local y alojada— para elegir arquitectura de superresolución en dominios de animación, donde las métricas perceptuales y el coste computacional varían mucho más que en fotografía natural. Es relevante ahora para equipos que despliegan pipelines de upscaling de anime y necesitan decidir entre variantes como `flashrelay_details`, `dual_light`, `FDAT` o `ESRGAN` en función de su presupuesto de VRAM y latencia.

Los checkpoints entrenados (`.safetensors`) y las exportaciones ONNX están explícitamente excluidos de esta release, por lo que el repositorio sirve como referencia metodológica y de resultados, no como distribución de pesos listos para inferencia. El tamaño total del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como única: el repositorio agrupa 13 arquitecturas distintas (`flashrelay_details`, `dual_light`, `FDAT-RD4`, `fdat_rd_aligned`, `fdat_medium_aligned`, `fdat_rd3_medium`, `gaterv3_r`, `esrgan`, `wsr`, `nerve`, `smosr`, `compact`, `span`) |
| Parametros totales | No disponible (solo se publican tamaños de checkpoint por run, entre 2,30 MB y 85,36 MB) |
| Parametros activos | No disponible (no aplica, no son modelos MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se mencionan exportaciones ONNX en algunos runs, sin detalle de cuantización) |
| Idiomas soportados | No disponible (tarea de imagen; el dominio es anime) |
| Licencia | `other` (licencia no estándar, sin texto detallado en la información disponible) |
| Formato de pesos | Los checkpoints `.safetensors` y `.onnx` están excluidos de esta release; se incluyen configs YAML, código de arquitectura, logs de TensorBoard, `meta.json`, `leaderboard.csv` y validaciones PNG |

## Arquitectura y entrenamiento

El repositorio documenta un pipeline de entrenamiento basado en `traiNNer-redux`, con una configuración YAML completa por run, los ficheros `.py` exactos de la arquitectura (más `arch_util.py` cuando se importa) y logs de entrenamiento con eventos de TensorBoard. Las trece arquitecturas cubren diseños de distinta complejidad: desde variantes compactas (`compact`, con checkpoint de 2,30 MB y 32,187 it/s) hasta modelos de mayor capacidad (`gaterv3_r` con 85,36 MB, `dual_light` con 69,90 MB o `esrgan` con 63,79 MB).

Todas las métricas del leaderboard corresponden al track `l1`, con validaciones guardadas cada 50.000 pasos (50k / 100k / 150k / 200k). No se proporcionan datos sobre el número de tokens, composición del dataset ni técnicas de refinamiento por preferencias o RL, ya que la tarea es de regresión de imagen de imagen y no de generación de texto. El dataset completo de Animefilm (`HR`/`LR`) no está incluido en el repositorio por motivos de redistribución.

## Capacidades

- Superresolución 2× de imagen en el dominio anime, tarea de image-to-image.
- Selección entre trece arquitecturas preentrenadas con métricas objetivas (PSNR, SSIM y TOPIQ) y coste computacional medido (it/s, VRAM y tamaño de checkpoint).
- Reproducción local o alojada de los entrenamientos mediante configs YAML y código de arquitectura incluidos.
- Exportación ONNX disponible en algunos runs: `dual_light`, `fdat_rd3_medium`, `gaterv3_r` y `wsr`.
- Suite extensible: el repositorio define `archs/` y `tracks/` como plantillas estandarizadas reutilizables para nuevos benchmarks.
- Los datos en formato máquina (`leaderboard.csv`, `meta.json`) permiten integración en pipelines de evaluación automatizados.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general ni audio.

## Casos de uso

- Upscaling de material de animación en producción: para un episodio o largometraje rodado a baja resolución, se elige la arquitectura según la tabla (por ejemplo `fdat_rd3_medium` con 27,06 PSNR y 6,429 it/s frente a `compact` con 32,187 it/s), priorizando calidad perceptual o throughput en función del SLA.
- Selección de modelo para despliegue en hardware limitado: la columna de VRAM (entre 4,46 GB y 11,34 GB) permite descartar arquitecturas antes de entrenar o exportar, algo útil en GPUs de consumo o servidores con presupuesto acotado.
- Reproducción de benchmarks internos: el repositorio sirve como plantilla (`archs/`, `tracks/`) para comparar nuevas arquitecturas de superresolución frente a las trece existentes en el mismo conjunto de validación.
- Integración en pipelines CI de visión por computador: `leaderboard.csv` y `meta.json` permiten que un pipeline verifique automáticamente que una nueva iteración de entrenamiento no degrada PSNR, SSIM ni TOPIQ.
- Investigación académica en restauración de anime: los logs de TensorBoard y validaciones cada 50.000 pasos permiten analizar la convergencia y comparar técnicas de restauración sin tener que reentrenar desde cero.
- Auditoría de exportaciones ONNX: los cuatro runs con exportación ONNX disponible (`dual_light`, `fdat_rd3_medium`, `gaterv3_r`, `wsr`) permiten evaluar sobre el terreno el compromiso entre precisión y portabilidad para servidores con runtime ONNX.

## Benchmarks y rendimiento

| Rank | Run | Arq. | PSNR | SSIM | TOPIQ | it/s | VRAM (GB) | Ckpt (MB) | ONNX |
|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `2x_ANIMEFILM_FLASHRELAY_DETAILS_L1` | `flashrelay_details` | 27,9797 | 0,9008 | 0,8456 | 1,736 | 11,34 | 54,64 | No |
| 2 | `2x_ANIMEFILM_DUAL_L1` | `dual_light` | 27,3396 | 0,8902 | 0,8180 | 2,293 | 9,23 | 69,90 | Sí |
| 3 | `2x_ANIMEFILM_FDAT_RD4_L1` | `FDAT-RD4` | 27,1640 | 0,8855 | 0,8076 | 6,126 | 7,90 | 15,93 | No |
| 4 | `2x_ANIMEFILM_FDAT_RD_L1` | `fdat_rd_aligned` | 27,1049 | 0,8851 | 0,7999 | 6,221 | 7,62 | 29,52 | No |
| 5 | `2x_ANIMEFILM_FDAT_L1` | `fdat_medium_aligned` | 27,0950 | 0,8845 | 0,8029 | 5,229 | 9,93 | 17,44 | No |
| 6 | `2x_ANIMEFILM_FDAT_RD3_L1` | `fdat_rd3_medium` | 27,0644 | 0,8840 | 0,8017 | 6,429 | 7,20 | 29,68 | Sí |
| 7 | `2x_ANIMEFILM_GATERV3_L1` | `gaterv3_r` | 26,9478 | 0,8813 | 0,7961 | 5,419 | 7,00 | 85,36 | Sí |
| 8 | `2x_ANIMEFILM_ESRGAN_L1` | `esrgan` | 26,8556 | 0,8774 | 0,7936 | 5,756 | 9,48 | 63,79 | No |
| 9 | `2x_ANIMEFILM_WSR_L1` | `wsr` | 26,2165 | 0,8668 | 0,7737 | 4,106 | 6,91 | 30,48 | Sí |
| 10 | `2x_ANIMEFILM_NERVE_L1` | `nerve` | 25,6314 | 0,8554 | 0,7344 | 14,043 | 4,48 | 6,80 | No |
| 11 | `2x_ANIMEFILM_SMOSR_L1` | `smosr` | 25,1261 | 0,8449 | 0,7108 | 22,260 | 4,48 | 4,45 | No |
| 12 | `2x_ANIMEFILM_COMPACT_L1` | `compact` | 24,8575 | 0,8368 | 0,7006 | 32,187 | 4,46 | 2,30 | No |
| 13 | `2x_ANIMEFILM_SPAN_L1` | `span` | 24,8483 | 0,8401 | 0,7019 | 8,050 | 6,55 | 9,96 | No |

Se trata de comparativas internas del propio benchmark; no se han incluido resultados frente a referencias externas como Real-ESRGAN o SwinIR, por lo que no se han publicado comparaciones con modelos ajenos en la información disponible.

## Requisitos de hardware

- VRAM medida por el autor: mínimo de 4,46 GB (`compact`) y máximo de 11,34 GB (`flashrelay_details`); el rango intermedio va de 6,55 a 9,93 GB.
- GPU con al menos 12 GB son suficientes para cubrir todas las variantes del benchmark; GPUs con 8 GB cubren las arquitecturas `compact`, `smosr`, `nerve`, `wsr` y `gaterv3_r` sin margen holgado.
- GPUs recomendadas: cualquier GPU con ≥12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) es apta; A100/H100 no son necesarias por el tamaño reducido de los modelos y sus checkpoints (máximo 85,36 MB en este repositorio, sin contar pesos, que están excluidos).
- Opciones de despliegue: los modelos se entrenan en `traiNNer-redux`; para inferencia se puede usar PyTorch o, en los cuatro runs con soporte, ONNX Runtime (`dual_light`, `fdat_rd3_medium`, `gaterv3_r`, `wsr`). No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni frameworks de LLM, por ser un modelo de imagen.
- Throughput medido: de 1,736 it/s en `flashrelay_details` a 32,187 it/s en `compact`; la latencia exacta por imagen no está disponible.
- Para reproducir el benchmark completo se requiere además el dataset Animefilm, que no se redistribuye en el repositorio.

## Comparativa con modelos similares

| Aspecto | `sr-benchmarks` (este repo) | Real-ESRGAN | SwinIR | BSRGAN |
|---|---|---|---|---|
| Tarea | SR 2× anime | SR general | SR general | SR general |
| Nº de arquitecturas documentadas | 13 | No disponible | No disponible | No disponible |
| Métricas por arquitectura | PSNR, SSIM, TOPIQ, it/s, VRAM, ckpt | No incluido en este repo | No incluido en este repo | No incluido en este repo |
| Exportación ONNX documentada | 4 de 13 runs | No disponible | No disponible | No disponible |
| Licencia | `other` | Licencia propia | Licencia propia | Licencia propia |
| Pesos disponibles en este repo | No | No aplica | No aplica | No aplica |

Las tres alternativas citadas son la referencia habitual en la literatura de superresolución; los resultados directos con ellas no están publicados en la información proporcionada, por lo que la comparativa es estructural, no numérica.

## Limitaciones y advertencias

- Los pesos (`.safetensors`) y los ONNX están excluidos de esta release: no se puede utilizar el repositorio para inferir directamente; hay que recurrir a los ficheros de arquitectura y reentrenar o localizar los pesos en otra fuente.
- El dataset Animefilm completo (`HR`/`LR`) no se redistribuye: los experimentos no son reproducibles sin sustituir el dataset, y los resultados no son verificables directamente.
- La licencia es `other` sin texto adjunto en la información disponible; es imprescindible consultar los términos antes de cualquier uso comercial.
- El dominio es exclusivamente anime: los PSNR/SSIM de la tabla no son extrapolables a fotografía natural ni a vídeo con movimiento rápido.
- La métrica de velocidad (`it/s`) está medida en el entorno del autor y no se especifica la GPU, por lo que no es directamente comparable entre plataformas.
- `PSNR` sobre `l1` es una métrica de fidelidad y no garantiza calidad perceptual en contenido de líneas finas; conviene validar con `TOPIQ` y con inspección visual de las PNG de validación incluidas cada 50.000 pasos.
- No se documenta sesgo ni comportamiento multilingüe por no tratarse de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/SharekhaN/sr-benchmarks
- No hay más enlaces (papers, blogs, demos ni repositorios adicionales) en la información proporcionada.
