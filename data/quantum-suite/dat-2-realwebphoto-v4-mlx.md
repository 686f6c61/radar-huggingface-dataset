# quantum-suite/DAT-2-RealWebPhoto-v4-MLX

## Resumen

DAT-2-RealWebPhoto-v4-MLX es una conversión a float16 y formato MLX del checkpoint 4xRealWebPhoto_v4_dat2, un modelo de superresolución de imagen con factor de escala 4x desarrollado originalmente por Philip Hofmann (Phhofm) sobre la arquitectura DAT (Dual Aggregation Transformer) de Zheng Chen. El modelo está pensado para ampliar fotografías procedentes de la web que presentan artefactos de compresión JPEG y WebP, desenfoque y ruido, devolviendo una imagen de salida limpia a cuatro veces la resolución de entrada. El repositorio lo publica quantum-suite como parte de su suite de upscaling para Apple Silicon, y no constituye un lanzamiento oficial del autor original.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de restauración de imagen de tamaño contenido (65 MB en fp16, aproximadamente el 60 % del peso de DRCT-L con 113 MB) que cabe holgadamente en memoria unificada de un Mac; por otro lado, ilustra el patrón de conversión de checkpoints PyTorch a MLX con verificación de paridad numérica, un flujo cada vez más habitual en el ecosistema open source de Apple Silicon. La arquitectura es una red convolucional transformer híbrida, no un modelo de lenguaje, por lo que no dispone de contexto textual ni de capacidades generativas de texto.

El pipeline declarado es image-to-image, la licencia es CC BY 4.0 y el repositorio ocupa 0,1 GB. No se han publicado idiomas soportados porque la tarea es puramente visual. El modelo tiene 2008 tensores y un único fichero safetensors de 65.281.742 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DAT-2 (Dual Aggregation Transformer), red convolucional con atención por bloques |
| Parametros totales | no disponible (2008 tensores, 65.281.742 B en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp16 (única variante publicada, `native`); no cuantizado |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (fp16), layout PyTorch `[out, in, kH, kW]`; no es layout nativo MLX |

## Arquitectura y entrenamiento

El modelo se basa en DAT (Dual Aggregation Transformer), una arquitectura de restauración de imagen que combina bloques convolucionales con mecanismos de atención espacial y de canal, agregando información en dos dimensiones para capturar dependencias locales y globales. El checkpoint original es `4xRealWebPhoto_v4_dat2.safetensors`, entrenado por Philip Hofmann para la tarea específica de superresolución 4x sobre fotografías comprimidas de la web. La arquitectura de referencia es zhengchen1999/DAT, fijada en el commit 1645c64fad7c94d94abd090bd1319eec1f26f7cc y publicada bajo Apache-2.0.

La conversión realizada por quantum-suite no implica reentrenamiento, fine-tuning, merging ni pruning: se cargó el checkpoint original verificando su SHA-256, se eliminaron los contadores `num_batches_tracked` de las capas BatchNorm (irrelevantes en inferencia), se convirtieron todos los tensores a float16 y se escribieron como safetensors conservando los nombres y layouts originales de PyTorch. El motor de Quantum Upscaler transpone las convoluciones en tiempo de carga. El script de conversión es `tools/photo_convert.py` (SHA-256 `50debb3585449f656e0cbb5de54058d84120667fa74ab3ef7a238a4ef218ff4b`).

La paridad numérica declarada frente a la referencia oficial en PyTorch es: error relativo máximo de 8,1e-6 en fp32 frente a la salida oficial, desviación absoluta máxima de 0,0256 en fp16 frente al port fp32 (en imágenes normalizadas 0..1) y error de 2,0e-6 con tiling de 4 bloques (`use_chop`). No se ha publicado evaluación de calidad visual, velocidad ni memoria pico en producción, y el campo `recommendedMemoryGB` del manifiesto es un placeholder, no una medición.

## Capacidades

- Superresolución de imagen con factor de escala 4x sobre fotografías de entrada.
- Restauración de artefactos de compresión JPEG y WebP, desenfoque y ruido.
- Procesamiento image-to-image en un único paso (no iterativo).
- Soporte de tiling (`use_chop` con 4 bloques) para imágenes grandes, con paridad verificada frente al código oficial.
- Inferencia en Apple Silicon mediante el motor Quantum Upscaler, que carga el modelo con la familia `dat` y `netScale: 4`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión semántica, audio ni generación de texto.

## Casos de uso

- Restauración de fotos descargadas de la web: ampliar una imagen de 640x427 comprimida en JPEG a 2560x1708 limpiando el ruido de compresión, que es exactamente el escenario descrito en la model card.
- Preparación de material gráfico para impresión: escalar capturas y fotos de baja resolución a tamaño de impresión 4x antes de pasarlas a un flujo de maquetación.
- Limpieza de archivos fotográficos históricos digitalizados: reducir artefactos de compresión acumulados en imágenes reencodeadas varias veces.
- Integración en un pipeline de upscaling por lotes en macOS: el motor Quantum Upscaler carga el modelo desde el almacén compartido (id `dat2-realwebphoto-v4`) y permite procesar carpetas enteras en Apple Silicon.
- Preprocesado para modelos de visión downstream: aumentar la resolución de imágenes de entrada antes de pasarlas a un detector o clasificador, aprovechando la limpieza de ruido.
- Restauración de miniaturas y avatares de baja resolución en aplicaciones: el tamaño contenido del modelo (65 MB) permite incluirlo en apps de escritorio sin penalizar el instalador.
- Prototipado e investigación en restauración de imagen: servir de referencia fp16 verificada para comparar implementaciones MLX frente a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la información disponible. Los únicos datos numéricos publicados son de paridad numérica de la conversión:

| Metrica | Valor |
|---|---|
| Error relativo maximo fp32 vs referencia oficial | 8,1e-6 |
| Desviacion absoluta maxima fp16 vs port fp32 (0..1) | 0,0256 |
| Error con tiling `use_chop` 4 bloques | 2,0e-6 |

No se han medido velocidad, throughput ni memoria pico en producción. El límite de paridad se ha comprobado en tres recortes CC0 y un caso con tiling, no en imágenes superiores a 1 MP.

## Requisitos de hardware

- VRAM estimada: no disponible como medición; el manifiesto incluye un `recommendedMemoryGB` que el propio autor declara placeholder, no una medición.
- Tamaño en disco: 65.281.742 B (aproximadamente 65 MB) en fp16, más el manifiesto JSON.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el motor Quantum Upscaler; no se documenta soporte CUDA en este repositorio.
- Cabe en cualquier Mac con memoria unificada moderna; el peso del modelo es inferior a 0,1 GB.
- Opciones de despliegue: Quantum Upscaler (carga nativa vía manifiesto `quantum-model.json`). Para PyTorch, chaiNNer o herramientas similares, el autor indica usar el fichero original de Phhofm en lugar de esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Escala | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAT-2-RealWebPhoto-v4-MLX | 65 MB fp16, 2008 tensores | 4x | no aplica | CC BY 4.0 | Hugging Face (quantum-suite) |
| 4xRealWebPhoto_v4_dat2 (original) | mismo checkpoint en PyTorch | 4x | no aplica | según autor original | GitHub Phhofm/models |
| DRCT-L | 113 MB | no disponible | no aplica | no disponible | no disponible |

La comparación con DRCT-L se limita al tamaño de fichero citado en la model card (65 MB frente a 113 MB) y a la afirmación del autor de que ofrece "el mismo tipo de limpieza". No se dispone de comparativas de calidad ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial del autor del modelo original; es una conversión de pesos realizada por un tercero (quantum-suite).
- No se ha evaluado la calidad visual en la aplicación; la paridad declarada es numérica, no perceptual.
- El límite de paridad fp16 se ha medido frente al port fp32, no frente a la red oficial en fp16.
- No se han probado imágenes superiores a 1 MP; el comportamiento con tiling a gran escala no está validado más allá del caso de 4 bloques.
- El campo `recommendedMemoryGB` del manifiesto es un placeholder, no una medición real de memoria.
- Los derechos sobre los datos de entrenamiento (el dataset del autor, construido a partir de fotografías) no quedan establecidos por este repositorio.
- La licencia CC BY 4.0 exige atribución a Philip Hofmann y a los autores de DAT (Zheng Chen et al.) en cualquier uso o redistribución.
- El layout de tensores es el de PyTorch, no MLX nativo; el motor transpone en carga, por lo que no es directamente portable a otros runtimes MLX sin adaptación.
- No apto para tareas de texto, razonamiento, código ni agentes: es exclusivamente un modelo de imagen.
- Riesgo de sobre-suavizado o artefactos en imágenes con contenido sintético o texto fino, no documentado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/DAT-2-RealWebPhoto-v4-MLX
- Checkpoint original: https://github.com/Phhofm/models/releases/download/4xRealWebPhoto_v4_dat2/4xRealWebPhoto_v4_dat2.safetensors
- Repositorio del autor original: https://github.com/Phhofm/models
- Arquitectura DAT: https://github.com/zhengchen1999/DAT (commit 1645c64fad7c94d94abd090bd1319eec1f26f7cc)
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
