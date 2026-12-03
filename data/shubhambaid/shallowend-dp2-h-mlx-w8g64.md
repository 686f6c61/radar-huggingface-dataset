# shubhambaid/shallowend-dp2-h-mlx-w8g64

## Resumen

Depth Pro 2 H+ en formato MLX es una conversión no oficial del modelo de estimación de profundidad métrica Depth Pro 2 H+ de Apple, adaptada para su ejecución en Apple Silicon mediante la librería mlx-vlm. El trabajo lo firma el usuario independiente shubhambaid y no está respaldado por Apple. El modelo original resuelve la estimación de profundidad monocular con escala métrica absoluta, es decir, produce mapas de profundidad en metros a partir de una sola imagen sin necesidad de calibración externa.

La conversión cuantiza a 8 bits (afín, grupos de 64) las 160 capas lineales de los bloques transformer del codificador, mantiene el resto en float16 y fuerza float32 en las zonas donde float16 desborda (último bloque del codificador, última etapa de reassemble y decodificador completo). El resultado son 895,5 millones de parámetros y un peso de aproximadamente 0,99 GiB, con una fidelidad al modelo PyTorch FP32 de Apple del 0,088 % en iBims-1 y del 0,117 % en KITTI Eigen.

Es relevante porque permite ejecutar un modelo de profundidad métrica de alta calidad en hardware de consumo Apple (probado en un Mac mini M4 Pro con 24 GB), algo que hasta ahora requería GPUs dedicadas. La licencia es exclusivamente de investigación científica no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depth Pro 2 (transformer encoder + reassemble + decoder + cabeza de profundidad inversa + estimador focal), port mlx-vlm |
| Parámetros totales | 895.564.315 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | 8 bits afín con grupos de 64 en las 160 capas lineales del encoder; float16 en el resto; float32 en último bloque encoder, última etapa reassemble, decoder y cabezas |
| Idiomas soportados | no disponible (no aplica, modelo de profundidad) |
| Licencia | Apple Machine Learning Research Model License (solo investigación no comercial) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint PyTorch `apple/DepthPro2-H` y del estimador focal `apple/DepthPro2-focal` al port Depth Pro 2 de mlx-vlm, con el estimador focal incluido en el bundle. La arquitectura es la del Depth Pro 2 original de Apple: un codificador tipo transformer con etapas de reassemble, un decodificador que produce profundidad inversa y una cabeza focal que estima la longitud focal. No hay reentrenamiento ni cambios de arquitectura; solo conversión de formato y cuantización.

Las modificaciones respecto al original son: encoder, etapas de reassemble y tronco del estimador focal en float16, salvo el último bloque del encoder y la última etapa de reassemble, que van en float32; decoder, cabeza de profundidad inversa y cabeza focal en float32. Las 160 capas `Linear` de los bloques transformer del encoder están cuantizadas con `mlx.nn.quantize` a 8 bits, grupo 64, afín. Nada más está cuantizado. La primera versión publicada (revisión `332ed37`) producía NaN o inf en parte de la imagen por dos desbordamientos de float16 (salida del último bloque del encoder por encima de 65504 y convolución Winograd de MLX en GPU); la versión actual corrige esto pasando esas zonas a float32 y se validó con 571 fotogramas de 12 escenas Sintel sin píxeles no finitos.

## Capacidades

- Estimación de profundidad métrica monocular a partir de una sola imagen, con salida en metros.
- Estimación de profundidad inversa y longitud focal (cabeza focal incluida).
- Procesamiento de vídeo con mlx-vlm (requiere el PR #2864 para evitar desbordamiento en float16).
- Ejecución en Apple Silicon vía MLX (GPU).
- No soporta tool calling, agentes, texto, visión general ni audio: es un modelo especializado exclusivamente en profundidad.

## Casos de uso

- Investigación en visión por computador: evaluación de métodos de profundidad monocular sobre iBims-1 o KITTI Eigen en un Mac, sin GPU dedicada, gracias a que la fidelidad al FP32 de Apple se mantiene por debajo del 0,12 %.
- Prototipado de pipelines 3D: generar mapas de profundidad métrica para reconstrucción de escena o realidad aumentada en fases de experimentación, con la ventaja de que la escala es absoluta (metros) sin calibración.
- Procesamiento de vídeo en local: estimación de profundidad por fotograma en secuencias, usando el modo vídeo de mlx-vlm con el PR #2864 aplicado.
- Docencia y reproducción de resultados: comparar el efecto de la cuantización 8 bits frente al modelo FP32 de Apple con las mismas métricas (delta1, AbsRel) publicadas en la model card.
- Automoción y robótica en laboratorio: estimación de profundidad en escenas outdoor tipo KITTI para experimentos de percepción, con la advertencia de que el uso es solo investigación.
- Benchmarking de hardware Apple: medir latencia y memoria pico (528,7 ms y 8,91 GiB en M4 Pro) para dimensionar despliegues MLX.

## Benchmarks y rendimiento

Fidelidad al modelo PyTorch FP32 de Apple (conjuntos de test completos):

| Test set | Imágenes | Diferencia media vs FP32 | Cota superior 95 % | Dispersión de despliegue | Veredicto |
|---|---|---|---|---|---|
| iBims-1 (interior) | 100 | 0,088 % | 0,098 % | 0,161 % | dentro de la dispersión |
| KITTI Eigen (exterior) | 200 | 0,117 % | 0,123 % | 0,270 % | dentro de la dispersión |

Precisión frente a ground truth:

| Test set | Modelo | delta1 | AbsRel |
|---|---|---|---|
| iBims-1 | Apple PyTorch FP32 | 0,9443 | 0,0853 |
| iBims-1 | port float16 sin cuantizar | 0,9443 | 0,0853 |
| iBims-1 | este modelo | 0,9443 | 0,0853 |
| KITTI | Apple PyTorch FP32 | 0,9774 | 0,0575 |
| KITTI | port float16 sin cuantizar | 0,9775 | 0,0574 |
| KITTI | este modelo | 0,9775 | 0,0574 |

Velocidad y tamaño (un fotograma 640x480, Mac mini M4 Pro, 24 GB, MLX en GPU):

| Versión | Latencia mediana | p90 | Pesos | Memoria pico |
|---|---|---|---|---|
| Estos pesos | 528,7 ms | 528,9 ms | 0,99 GiB | 8,91 GiB |
| Primera release (sustituida) | 518,4 ms | 518,6 ms | 0,94 GiB | 8,36 GiB |

El port float16 sin cuantizar tardó 490 ms con 1,67 GiB de pesos en una sesión anterior: la cuantización 8 bits reduce la descarga, no la velocidad.

## Requisitos de hardware

- Memoria pico medida: 8,91 GiB de proceso en Mac mini M4 Pro con 24 GB; se recomienda al menos 16 GB de memoria unificada.
- Pesos: 0,99 GiB en disco (repositorio de 2,1 GB).
- Hardware probado: Apple Silicon con GPU vía MLX (M4 Pro). No hay datos publicados para otras GPU.
- No cabe en GPUs consumer tipo RTX 4090 mediante este formato MLX; para CUDA habría que usar los pesos PyTorch originales de Apple.
- Despliegue: `mlx-vlm` (función `load` y `DepthPro2Predictor`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 528,7 ms mediana por fotograma 640x480 en M4 Pro; el modo vídeo requiere el PR #2864 de mlx-vlm.
- Advertencia: no llamar a `model.to_float16()` ni `set_dtype`, ya que deshace las partes en float32.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Contexto / tarea | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (shallowend-dp2-h-mlx-w8g64) | 895,5 M | MLX safetensors, 8 bits encoder | Apple ML Research (solo investigación) | Profundidad métrica monocular | Hugging Face, 48 descargas |
| apple/DepthPro2-H | no disponible | PyTorch | Apple ML Research | Profundidad métrica monocular | Hugging Face (oficial) |
| Port mlx-vlm float16 sin cuantizar | no disponible | MLX safetensors | Apple ML Research | Profundidad métrica monocular | Referenciado en la model card, 1,67 GiB |
| Otros modelos de profundidad monocular (p. ej. Depth Anything, MiDaS) | no disponible en la información proporcionada | varios | varias | profundidad relativa o métrica según variante | no disponible |

No se dispone de datos comparativos de benchmarks frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia solo para investigación científica no comercial (Apple Machine Learning Research Model License); no apta para uso comercial.
- Conversión no oficial, no respaldada por Apple.
- Riesgo de valores no finitos: la model card indica comprobar `mx.isfinite(result["inverse_depth"]).all()`; si falla, usar los pesos float32 de Apple. La finitud está testada (300 imágenes y 571 fotogramas), no demostrada.
- El modo vídeo requiere el PR #2864 de mlx-vlm; sin él, la media de tokens prefijo en float16 desborda en H+.
- No llamar a `model.to_float16()` ni `set_dtype`: rompe las partes en float32.
- La primera release (revisión `332ed37`) producía NaN/inf y no debe usarse.
- Especializado solo en profundidad: no genera texto, no soporta tool calling ni agentes.
- Sin datos publicados de sesgos, idiomas ni rendimiento fuera de iBims-1 y KITTI.
- Solo probado en Apple Silicon; sin garantías en otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shubhambaid/shallowend-dp2-h-mlx-w8g64
- Revisión antigua con pesos defectuosos: https://huggingface.co/shubhambaid/shallowend-dp2-h-mlx-w8g64/tree/332ed379f7452076e7a84cc556104a87c730c9c8
- Modelo base oficial: https://huggingface.co/apple/DepthPro2-H
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- PR #2864 de mlx-vlm (corrección de vídeo): https://github.com/Neywa-Labs/mlx-vlm/pull/2864
- Licencia: incluida como `LICENSE` en el repositorio del modelo
