# tianhanxu/between-patches

## Resumen

Between-patches es un repositorio de dos modelos de síntesis de vistas novedosas (novel-view synthesis) desarrollados por tianhanxu, asociados al artículo "Revisiting Rotary Frequencies for Multi-View Attention" (arXiv:2612.00223). Cada modelo tiene 24,5 millones de parámetros y se entrenó sobre RealEstate10K a 256 píxeles con dos vistas de entrada, 80.000 pasos, tamaño de lote total de 16 y semilla 1.

Ambos modelos comparten arquitectura y datos de entrenamiento; la única diferencia es la codificación rotatoria (RoPE) empleada en la atención multivista. El checkpoint `harmonic/model.pt` utiliza una variante de WorldRoPE con frecuencias propias y sin promedio de claves sobre el parche fuente, mientras que `worldrope/model.pt` es la línea base entrenada por los autores con WorldRoPE estándar.

Es relevante ahora porque propone una revisión empírica de las frecuencias rotatorias para atención multivista, un componente clave en modelos de síntesis de vistas y reconstrucción 3D, con una mejora medible de PSNR (26,93 frente a 26,70) y LPIPS (0,0700 frente a 0,0737) en un conjunto de prueba de 6474 escenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de vistas novedosas con atención multivista y codificación rotatoria (WorldRoPE); arquitectura detallada no disponible |
| Parametros totales | 24,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los dos checkpoints son modelos de síntesis de vistas novedosas con atención multivista y 24,5 millones de parámetros. Se entrenaron sobre RealEstate10K a resolución de 256 píxeles con dos vistas de entrada, durante 80.000 pasos, con tamaño de lote total de 16 y semilla 1. La única diferencia entre ellos es la codificación rotatoria: `harmonic/model.pt` usa WorldRoPE con frecuencias propuestas por los autores y sin promedio de claves sobre el parche fuente; `worldrope/model.pt` usa WorldRoPE estándar como línea base.

No se dispone en la información proporcionada de detalles sobre la composición del dataset, el número total de tokens o muestras vistas, ni de si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se especifican innovaciones adicionales más allá de la codificación rotatoria.

## Capacidades

- Síntesis de vistas novedosas a partir de dos vistas de entrada a 256 píxeles.
- Generación de imágenes en el dominio de escenas de RealEstate10K.
- Atención multivista con codificación rotatoria WorldRoPE.
- Variante experimental con frecuencias rotatorias propias (`harmonic`) y variante de línea base (`worldrope`).
- Evaluación mediante PSNR y LPIPS sobre 6474 escenas de prueba.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües, visión general, audio ni modo de razonamiento.

## Casos de uso

- Reconstrucción de recorridos inmobiliarios: el modelo genera vistas intermedias entre dos fotografías de una vivienda, útil para visores de tour virtual con dos imágenes de entrada.
- Evaluación de métodos de RoPE en atención multivista: el par de checkpoints permite comparar de forma controlada la variante `harmonic` frente a `worldrope` con el mismo entrenamiento.
- Línea base para investigación en síntesis de vistas: `worldrope/model.pt` sirve como referencia reproducible para nuevos métodos de codificación posicional.
- Prototipado de interpolación de cámaras: con dos vistas de entrada se pueden generar vistas a lo largo de una trayectoria, adecuado para experimentos académicos a 256 píxeles.
- Docencia y reproducción de resultados: los checkpoints y el código asociado permiten reproducir las métricas PSNR y LPIPS del artículo sobre el conjunto de prueba.
- Experimentos de ablación de frecuencias rotatorias: permite sustituir la codificación de un pipeline existente y medir el impacto en calidad de imagen sin reentrenar desde cero.

## Benchmarks y rendimiento

| File | Encoding | PSNR ↑ | LPIPS ↓ |
|---|---|---:|---:|
| `harmonic/model.pt` | WorldRoPE con frecuencias propias, sin promedio de claves sobre el parche fuente | 26,93 | 0,0700 |
| `worldrope/model.pt` | WorldRoPE (línea base) | 26,70 | 0,0737 |

Los resultados son de una única semilla sobre 6474 escenas de prueba; el artículo reporta la media de 3 semillas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de visión y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 24,5 millones de parámetros y precisión FP32, los pesos ocupan aproximadamente 98 MB, por lo que cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con al menos 4-6 GB de VRAM sería suficiente para inferencia a 256 píxeles.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se confirma en la model card.
- Opciones de despliegue: no disponibles; los checkpoints son archivos PyTorch (`model.pt`) y se cargan con el código del repositorio `xth430/between-patches` mediante los parámetros `--checkpoint` y `--method harmonic` o `--method worldrope`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Between-patches (`harmonic`) | 24,5 M | 256 px, 2 vistas | PSNR 26,93 / LPIPS 0,0700 | Apache 2.0 | Hugging Face (repo `tianhanxu/between-patches`) |
| Between-patches (`worldrope`) | 24,5 M | 256 px, 2 vistas | PSNR 26,70 / LPIPS 0,0737 | Apache 2.0 | Hugging Face (mismo repo) |
| Otros modelos de novel-view synthesis | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados publicados corresponden a una única semilla y no a la media de 3 semillas que reporta el artículo, por lo que pueden variar ligeramente.
- Resolución fija de 256 píxeles y exactamente dos vistas de entrada; no se documenta soporte para más vistas ni para resoluciones superiores.
- Entrenado sobre RealEstate10K, un dominio específico de escenas inmobiliarias; el rendimiento fuera de ese dominio no está caracterizado.
- No se dispone de información sobre sesgos, riesgos de alucinación visual ni comportamiento en escenas con oclusiones complejas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su robustez en producción.
- El tamaño del repositorio es de 0,2 GB, coherente con checkpoints de 24,5 M de parámetros en precisión estándar.

## Enlaces

- Hugging Face: https://huggingface.co/tianhanxu/between-patches
- Paper: https://arxiv.org/abs/2612.00223
- Project page: https://xth430.github.io/between-patches/
- Code: https://github.com/xth430/between-patches
