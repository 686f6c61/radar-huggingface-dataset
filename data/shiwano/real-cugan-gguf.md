# shiwano/real-cugan-gguf

## Resumen

Real-CUGAN GGUF es una conversión al formato GGUF de los modelos de superresolución para anime Real-CUGAN desarrollados por bilibili. El repositorio, publicado por el usuario shiwano, empaqueta dos checkpoints en precisión F32 (escala 2× y 4×, variante conservative) para su uso con el motor de inferencia imaging.cpp, una implementación en C/C++ orientada a ejecutar modelos de imagen de forma ligera.

El modelo resuelve la tarea de superresolución de imágenes de anime, multiplicando por 2 o por 4 las dimensiones de una imagen de entrada y reduciendo el ruido y los artefactos de compresión propios de material animado. Es relevante porque permite ejecutar la superresolución sin depender de PyTorch, con pesos autocontenidos y verificables por SHA-256, lo que facilita el despliegue en entornos ligeros y pipelines reproducibles.

Los pesos suman 1.285.375 parámetros y se distribuyen en ficheros GGUF de precisión completa. La licencia es MIT, heredada del proyecto original de bilibili.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de superresolución con convoluciones transpuestas reordenadas a convolución + PixelShuffle (detalle de arquitectura interna no disponible) |
| Parametros totales | 1.285.375 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | F32 (pesos y sesgos en punto flotante de 32 bits) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | GGUF (variantes x2 y x4, sufijo `-f32`) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional de superresolución de imágenes, no de un transformer de lenguaje. El conversor incluido en el repositorio de imaging.cpp reorganiza los kernels de convolución transpuesta en una secuencia de convolución seguida de PixelShuffle, y almacena pesos y sesgos en F32 dentro del contenedor GGUF. Cada checkpoint fija la escala de ampliación (2× o 4×) y la intensidad de reducción de ruido (variante conservative).

Los pesos provienen de la release oficial de Real-CUGAN de bilibili (asset `updated_weights.zip`, ID 55588387), en concreto de los ficheros `up2x-latest-conservative.pth` y `up4x-latest-conservative.pth`. No se dispone de información sobre el número de imágenes de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste fino o refuerzo en la documentación proporcionada.

## Capacidades

- Superresolución de imágenes de anime con factor de escala 2× y 4×.
- Reducción de ruido y artefactos de compresión en la variante conservative.
- Procesamiento image-to-image: entrada PNG, salida RGB8 con ambas dimensiones multiplicadas por la escala del checkpoint.
- Ejecución mediante la herramienta de línea de comandos `imaging-cli` de imaging.cpp.
- Verificación de integridad mediante hashes SHA-256 publicados para pesos originales y GGUF.
- No dispone de soporte de texto, tool calling, agentes, visión general ni capacidades multilingües.

## Casos de uso

- Escalado de fotogramas de anime para restauración de material antiguo: aplicar el checkpoint 4× sobre fotogramas de baja resolución para obtener una versión ampliada y con menos artefactos de compresión.
- Reescalado de fondos e ilustraciones en pipelines de edición: usar el modelo 2× para duplicar la resolución de assets gráficos antes de su publicación o composición.
- Procesamiento por lotes sin dependencias de Python: la CLI de imaging.cpp permite integrar la superresolución en scripts o contenedores ligeros donde no se quiere instalar PyTorch.
- Limpieza de imágenes comprimidas con JPEG: la variante conservative atenúa el ruido y los bloques de compresión típicos de capturas y escaneos de material animado.
- Generación de datasets de mayor resolución: ampliar un conjunto de imágenes de entrenamiento para tareas de visión por computador relacionadas con anime.
- Verificación reproducible de pesos: los SHA-256 publicados permiten auditar que los ficheros GGUF y los `.pth` originales no han sido alterados en un pipeline de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; con 1.285.375 parámetros en F32 el peso de los parámetros es de aproximadamente 5 MB, por lo que la memoria necesaria vendrá dominada por los mapas de activación de la imagen de entrada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el reducido tamaño de parámetros sugiere que cualquier GPU con soporte de computación general podría ejecutarlo, pero no hay datos confirmados.
- Opciones de despliegue: imaging.cpp mediante `imaging-cli`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia, el proyecto original Real-CUGAN de bilibili es el modelo del que derivan estos checkpoints, pero no se ofrecen cifras comparativas.

| Modelo | Parametros | Escala | Licencia | Formato |
|---|---|---|---|---|
| Real-CUGAN GGUF (este repo) | 1.285.375 | 2× y 4× | MIT | GGUF F32 |
| Real-CUGAN original (bilibili) | No disponible | 2× y 4× | MIT | PyTorch `.pth` |
| Alternativas de superresolución | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializado en anime: no hay evidencia de buen rendimiento en fotografías o imágenes realistas.
- Solo variante conservative: no se incluyen las variantes no conservative de Real-CUGAN en este repositorio.
- Precisión F32 únicamente: no se ofrecen cuantizaciones reducidas (Q8, Q4, etc.), lo que limita el ahorro de memoria y ancho de banda.
- Dependencia de imaging.cpp: los GGUF solo son utilizables con este motor; no se documenta compatibilidad con otras herramientas.
- Sin datos de entrenamiento ni benchmarks: no es posible evaluar objetivamente la calidad frente a otras soluciones de superresolución.
- Licencia MIT heredada del proyecto de bilibili; se recomienda revisar los términos del proyecto original antes de uso comercial.
- El repositorio tiene un tamaño reportado de 0.0 GB y muy pocas descargas (131) y likes (0), lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/real-cugan-gguf
- Proyecto Real-CUGAN (bilibili): https://github.com/bilibili/ailab/tree/2799af78ef105b414cc4b796c67c8511acdcdf6f/Real-CUGAN
- Release de pesos originales: https://github.com/bilibili/ailab/releases/tag/Real-CUGAN
- Asset `updated_weights.zip`: https://github.com/bilibili/ailab/releases/download/Real-CUGAN/updated_weights.zip
- Motor imaging.cpp: https://github.com/shiwano/imaging.cpp
- Licencia upstream: https://github.com/bilibili/ailab/blob/main/Real-CUGAN/LICENSE
- Comentario sobre licencia del modelo: https://github.com/bilibili/ailab/issues/17#issuecomment-1029590725
