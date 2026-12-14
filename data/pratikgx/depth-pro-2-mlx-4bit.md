# pratikgx/Depth-Pro-2-MLX-4bit

## Resumen

Depth Pro 2 MLX 4-bit es una conversión no oficial, realizada por la comunidad, del modelo de estimación de profundidad monocular métrica Depth Pro 2 de Apple. El autor del repositorio es pratikgx y el trabajo se apoya en el port a MLX `depth_pro_2_mlx` 0.1.0 (sobre MLX 0.32.4) desarrollado por @SpaceXSI. El modelo original estima mapas de profundidad en metros a partir de una sola imagen RGB, sin necesidad de calibración de cámara, e incluye un estimador de distancia focal compartido entre variantes.

Este repositorio concreto ofrece dos de las cuatro variantes de tamano del modelo original (L, con 334M parámetros, y H+, con 872M) cuantizadas a 4 bits mediante cuantización afín de MLX con grupo de 64 aplicada únicamente a las capas `nn.Linear` del encoder. El decoder DPT, las convoluciones, la cabeza de profundidad inversa y el estimador de campo de visión se mantienen en BF16 o FP32. El resultado es una reducción de tamano sustancial (272 MiB frente a 1274 MiB en L; 563 MiB frente a 3327 MiB en H+) con una correlación de Pearson frente a la referencia PyTorch de 0,99959 en L y 0,99986 en H+.

Es relevante porque permite ejecutar un modelo de profundidad métrica de calidad de investigación en hardware Apple Silicon con un consumo de memoria Metal de 283 MiB (L) o 576 MiB (H+) tras la carga, algo que las versiones oficiales en BF16 no permiten con la misma holgura. La licencia sigue siendo la Apple Machine Learning Research Model License, de uso exclusivamente investigador y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con encoder tipo ViT y decoder DPT; cabeza de profundidad inversa y estimador de FOV independiente |
| Parametros totales | 334M (variante L) y 872M (variante H+) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto; entrada de imagen a resolución nativa, p. ej. 1920×1440) |
| Tipos de cuantizacion | 4 bits afín MLX, group size 64, solo en capas `nn.Linear` del encoder; decoder DPT en BF16; cabeza de profundidad inversa en FP32; estimador de FOV en BF16/FP32 |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), uso solo para investigación |
| Formato de pesos | safetensors (MLX), con `config.json` por variante y `load_4bit.py` en la raíz del repo |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Pro 2 de Apple, un estimador de profundidad monocular métrica construido sobre un encoder transformer tipo ViT con patch embedding convolucional y un decoder DPT que reconstruye el mapa de profundidad a resolución de entrada. La predicción se produce en forma de profundidad inversa y se convierte a metros; un estimador de campo de visión (FOV) compartido entre las variantes calcula la distancia focal en píxeles, lo que permite obtener profundidad métrica sin metadatos de cámara. La conversión aquí descrita es weight-only: no hay reentrenamiento ni fine-tuning, solo cuantización afín de 4 bits con grupo de 64 en las capas lineales del encoder, manteniendo LayerNorms, embeddings de tokens de clase y registro, todas las convoluciones, la cabeza de profundidad inversa (FP32) y el estimador de FOV (BF16/FP32) en mayor precisión. Los pesos convolucionales se almacenan en el layout NHWC que usa el port a MLX.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card solo documenta el proceso de conversión y las métricas de paridad frente a la referencia PyTorch MPS en BF16, no el entrenamiento original de Apple.

## Capacidades

- Estimación de profundidad monocular métrica: predice profundidad en metros a partir de una sola imagen RGB.
- Estimación de profundidad inversa, útil para representaciones normalizadas y para comparación con la referencia.
- Estimación de distancia focal en píxeles mediante la cabeza de FOV, sin necesidad de metadatos EXIF ni calibración.
- Funcionamiento a resolución nativa de la imagen de entrada (probado a 1920×1440) y a resoluciones reducidas con recorte (probado a 1280×720).
- Dos variantes de tamano con compromiso calidad/memoria: L (334M) y H+ (872M).
- Inferencia en Apple Silicon mediante MLX, con carga desde un único directorio por variante.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni otros idiomas: es un modelo puramente visual de profundidad.

## Casos de uso

- Reconstrucción 3D y fotogrametría: a partir de la profundidad métrica y de la distancia focal estimada se puede levantar una nube de puntos por imagen sin calibrar la cámara, útil para escaneo de interiores o modelado de escenas con un solo disparo.
- Realidad aumentada en dispositivos Apple: la variante L en 4 bits ocupa 283 MiB de memoria Metal tras la carga, lo que permite insertar oclusiones y anclajes con profundidad métrica en apps de iOS o macOS sin agotar el presupuesto de memoria.
- Edición fotográfica con desenfoque de profundidad: el mapa de profundidad en metros permite generar máscaras de desenfoque físicamente coherentes y efectos de retrato en postproducción, con la ventaja de que la escala es absoluta y no relativa.
- Robótica y navegación de bajo coste: con una sola cámara RGB y este modelo se obtiene profundidad métrica para evitación de obstáculos o planificación de trayectorias, evitando el coste y la calibración de un sensor LiDAR o estéreo.
- Preprocesado para pipelines de visión: la profundidad se puede usar como entrada auxiliar en segmentación, detección o generación de imágenes condicionada por profundidad, beneficiándose de la resolución nativa de entrada.
- Prototipado e investigación en Apple Silicon: al reducir el modelo a 4 bits y mantener la paridad con la referencia (Pearson r ≥ 0,99959 en L), es adecuado para experimentos académicos en portátiles y equipos de sobremesa con chip M-series.
- Evaluación comparativa de cuantización: sirve como caso de estudio de cuánto degrada la cuantización de 4 bits en una tarea densa de regresión, con métricas de error relativo mediano publicadas (0,0123 en L y 0,0311 en H+ frente a la referencia).

## Benchmarks y rendimiento

Los datos publicados en la model card miden paridad frente a la referencia PyTorch MPS en BF16, no rendimiento absoluto frente a otros modelos. Foto oficial de 1920×1440:

| Tamano | Subido | Pearson r 4-bit | Pearson r BF16 | Error rel. mediano 4-bit | Error rel. mediano BF16 | NaNs 4-bit | Error FOV vs ref (px) |
|---|---|---:|---:|---:|---:|---:|---:|
| S | no | 0,99499 | 0,99996 | 0,0489 | 0,00336 | 0 | 0,581 |
| B | no | 0,99653 | 0,99998 | 0,1552 | 0,00217 | 0 | 0,581 |
| L | si | 0,99959 | 0,99999 | 0,0123 | 0,00204 | 0 | 0,581 |
| H+ | si | 0,99986 | 1,00000 | 0,0311 | 0,00230 | 0 | 0,581 |

Recorte 1280×720, 4 bits frente a MLX BF16 en la misma sesión:

| Tamano | Pearson r | Error rel. mediano | NaNs |
|---|---:|---:|---:|
| S | 0,99421 | 0,0446 | 0 |
| B | 0,99714 | 0,1569 | 0 |
| L | 0,99897 | 0,0416 | 0 |
| H+ | 0,99973 | 0,0405 | 0 |

Memoria Metal pico tras la carga del bundle de 4 bits: L 282,8 MiB, H+ 576,2 MiB. No se han publicado datos de latencia ni throughput en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 283 MiB (L) y 576 MiB (H+) de pico Metal tras la carga del bundle de 4 bits, medido en un Mac mini M5 Pro de 64 GB.
- Hardware recomendado: Apple Silicon con MLX 0.32.4 o superior; el autor midió en un M5 Pro. No se documenta soporte para GPU NVIDIA, AMD ni CPU x86 en esta conversión.
- Cabe en cualquier Mac Apple Silicon moderno con al menos 8 GB de memoria unificada, dado el reducido consumo.
- Despliegue: requiere el port `depth_pro_2_mlx` 0.1.0 y el script `load_4bit.py` incluido en la raíz del repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Depth Pro 2 MLX 4-bit (este repo) | 334M / 872M | Imagen a resolución nativa | apple-amlr (solo investigación) | Hugging Face, conversión comunitaria | 4 bits, MLX, paridad r ≥ 0,99959 en L |
| apple/DepthPro2-L (original) | 334M | Imagen a resolución nativa | apple-amlr (solo investigación) | Hugging Face, oficial | BF16, 1274 MiB de descarga |
| apple/DepthPro2-H (original) | 872M | Imagen a resolución nativa | apple-amlr (solo investigación) | Hugging Face, oficial | BF16, 3327 MiB de descarga |
| apple/DepthPro2-focal | no disponible | Imagen | apple-amlr | Hugging Face, oficial | Estimador de FOV compartido, incluido en este bundle |

No se dispone de información sobre otros modelos de profundidad monocular comparables (p. ej. MiDaS, Depth Anything) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio Depth Pro 2.

## Limitaciones y advertencias

- Licencia apple-amlr: uso exclusivamente para investigación científica no comercial y desarrollo académico; no se permite uso comercial sin licencia adicional de Apple.
- Conversión no oficial: no es un producto de Apple y Apple no la respalda; el autor la describe como derivado comunitario.
- Las métricas de calidad provienen de un conjunto de prueba muy reducido (una foto oficial a resolución nativa y un recorte a 1280×720 de esa misma foto); no constituyen una afirmación de precisión sobre un dataset amplio.
- En pruebas previas del port MLX en precisión completa, FP16 produjo mapas de profundidad con todos los valores NaN en algunas entradas; debe usarse BF16 para precisión completa, nunca FP16.
- La cuantización de 4 bits degrada el error relativo mediano frente a BF16 (0,0123 frente a 0,00204 en L; 0,0311 frente a 0,00230 en H+), aunque mantiene correlaciones muy altas.
- Solo se incluyen las variantes L y H+; S y B no alcanzaron el umbral de inclusión (Pearson r ≥ 0,999 y ausencia de NaNs) y deben usarse con los pesos originales de Apple en BF16.
- No hay información sobre sesgos del modelo, riesgo de alucinación en el sentido de profundidades plausibles pero incorrectas, ni comportamiento en dominios fuera de distribución.
- Dependencia de un port comunitario (`depth_pro_2_mlx` 0.1.0) y de una versión concreta de MLX (0.32.4 o superior), lo que puede afectar a la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pratikgx/Depth-Pro-2-MLX-4bit
- Modelo original: https://huggingface.co/apple/DepthPro2
- Variante L original: https://huggingface.co/apple/DepthPro2-L
- Variante H original: https://huggingface.co/apple/DepthPro2-H
- Estimador de FOV: https://huggingface.co/apple/DepthPro2-focal
- Código upstream de Apple: https://github.com/apple-aiml-research/ml-depth-pro-2
- MLX: https://github.com/ml-explore/mlx
- Perfil del autor del port MLX: https://x.com/SpaceXSI
