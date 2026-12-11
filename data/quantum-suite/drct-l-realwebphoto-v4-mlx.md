# quantum-suite/DRCT-L-RealWebPhoto-v4-MLX

## Resumen

DRCT-L 4xRealWebPhoto v4 es un modelo de superresolución de imagen (upscaling x4) especializado en fotografías descargadas de la web. Lo desarrolla Philip Hofmann (Phhofm) como parte de su colección de modelos de restauración de imagen, y esta versión concreta es una conversión a formato MLX realizada por quantum-suite para su uso en Apple Silicon dentro de la aplicación Quantum Upscaler. El modelo resuelve un problema específico: ampliar imágenes que ya vienen degradadas por compresión JPEG o WebP y ruido, eliminando los artefactos de bloque sin inventar detalle inexistente como harían los modelos entrenados con fuentes limpias.

Arquitectónicamente es una red DRCT-L (Dense Residual Convolutional Transformer), una arquitectura de tipo transformer convolucional para restauración de imagen, con 1000 tensores y un peso total de aproximadamente 113,5 MB en float16. No es un modelo de lenguaje ni un modelo generativo multimodal: es un modelo image-to-image puro, sin contexto textual, sin capacidades de razonamiento y sin soporte de tool calling.

La relevancia de esta ficha es acotada: se trata de una conversión comunitaria, no de un lanzamiento oficial, con cero descargas y cero likes en el momento de la consulta, y con el propio autor recomendando su versión 4xRealWebPhoto_v3_atd por encima de esta para la misma tarea. Es útil para quien necesite integrar el modelo en el ecosistema MLX de Apple, pero conviene tener presente que las garantías de calidad y rendimiento publicadas son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DRCT-L (Dense Residual Convolutional Transformer), red de superresolución image-to-image |
| Parametros totales | no disponible (peso de 113.457.270 bytes en fp16; 1000 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; la unica variante publicada es fp16 sin cuantizar |
| Idiomas soportados | no aplica (modelo de imagen); la model card no declara idiomas |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (fp16), con manifiesto JSON propio de Quantum Suite |
| Escala de ampliacion | x4 |
| Entrada / salida | imagen RGB a imagen RGB ampliada 4x |
| Tamano del repo | 0,1 GB |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es una red DRCT-L, una variante de la arquitectura DRCT (Dense Residual Convolutional Transformer) desarrollada por Chih-Chung Hsu et al. y publicada en el repositorio ming053l/DRCT bajo licencia MIT. DRCT combina bloques convolucionales con mecanismos de atención para restauración de imagen, y en esta variante "L" (large) se emplea para superresolución x4. El checkpoint contiene 1000 tensores con layouts PyTorch originales (convoluciones en formato `[out, in, kH, kW]`), que el motor de Quantum Upscaler transpone en tiempo de carga; por tanto, el fichero no está en un layout nativo de MLX.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron técnicas de RLHF, DPO o similares; la model card no documenta el proceso de entrenamiento más allá de indicar que el modelo está pensado para fotografías con artefactos de compresión web. La conversión realizada por quantum-suite consistió en cargar el checkpoint original (`params_ema` cuando existe, si no el state dict plano), verificar su SHA-256, eliminar los contadores `num_batches_tracked` de BatchNorm (sin efecto en inferencia), convertir todos los tensores a float16 y escribirlos como safetensors conservando los nombres y layouts originales. No hubo reentrenamiento, fine-tuning, merging ni pruning: los valores difieren del original únicamente por el redondeo a fp16.

## Capacidades

- Superresolución de imagen x4 sobre fotografías RGB.
- Eliminación de artefactos de compresión JPEG y WebP durante la ampliación.
- Reducción de ruido en imágenes de origen web.
- Comportamiento conservador ante bloques de compresión: no los convierte en detalle inventado, a diferencia de modelos entrenados con fuentes limpias.
- Procesamiento por teselas (tiling) para imágenes de mayor tamaño, con parámetros de tile 64/32 documentados en las pruebas de paridad.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Restauración de fotografías descargadas de páginas web: ampliar una imagen de 500x333 a 2000x1332 eliminando el bloqueo JPEG y el ruido, que es exactamente el escenario descrito en la model card.
- Preparación de imágenes para impresión de baja/media resolución: ampliar capturas web antes de enviarlas a imprenta, aceptando que el modelo no inventará detalle fino ausente.
- Limpieza de archivos históricos con compresión agresiva: recuperar imágenes antiguas guardadas en WebP o JPEG de baja calidad antes de archivarlas en un formato sin pérdida.
- Integración en la aplicación Quantum Upscaler en macOS: el modelo se carga como `drct` con el fichero `weights.model`, y también puede usarse desde Hone Image con `net: "drct"`.
- Pipeline de preprocesado en proyectos de visión por computador: normalizar el tamaño y reducir artefactos de un corpus de imágenes web antes de pasarlas a un detector o clasificador.
- Uso en flujos de trabajo con Apple Silicon: al estar empaquetado en MLX, encaja en herramientas nativas de macOS que aprovechan la GPU unificada sin depender de CUDA.
- Conversión a otros ecosistemas: el propio repositorio indica que para PyTorch o chaiNNer debe usarse el fichero original del autor, no esta conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la información disponible. La model card únicamente documenta pruebas de paridad numérica frente a la referencia oficial en PyTorch:

| Metrica | Valor |
|---|---|
| Error relativo peor en salida fp32 (frente a referencia oficial fp32 en CPU) | 1,8e-6 |
| Error absoluto maximo fp16 frente al port fp32 (imagenes 0..1) | 0,0221 |
| Error con tiling (caso tile_process 64/32) | 1,6e-6 |

Estas cifras miden fidelidad numérica de la conversión, no calidad visual. La propia model card advierte que no se ha evaluado la calidad visual en la aplicación, ni la velocidad, ni el pico de memoria en producción, ni imágenes por encima de 1 MP. El campo `recommendedMemoryGB` del manifiesto es un marcador de posición, no una medición.

## Requisitos de hardware

- VRAM estimada: no disponible como medición; el peso del modelo es de ~113 MB en fp16, por lo que la huella de pesos es mínima y el consumo real dependerá de la resolución de la imagen y del uso de tiling.
- GPU recomendadas: cualquier Apple Silicon compatible con MLX (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple Silicon; en GPUs NVIDIA/AMD no es la vía soportada (para eso, usar el checkpoint original en PyTorch).
- Opciones de despliegue: Quantum Upscaler (motor `drct`), Hone Image (`net: "drct"`), o carga directa con la librería MLX. Para PyTorch, chaiNNer u otras herramientas, usar el fichero `.pth` original.
- Latencia y throughput: no disponibles; no se han publicado mediciones de producción.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRCT-L 4xRealWebPhoto v4 (esta ficha) | DRCT-L | x4 | ~113 MB fp16 | CC BY 4.0 | MLX (conversion comunitaria) |
| 4xRealWebPhoto_v3_atd (Phhofm) | ATD | x4 | no disponible | no disponible en la informacion | Recomendado por el propio autor por encima de v4 |
| DRCT-L 4xNomos2 (Phhofm) | DRCT-L | x4 | no disponible | no disponible en la informacion | Mismo loader en Quantum Upscaler |

La model card no aporta comparativas de calidad frente a estos u otros modelos; la única indicación es la recomendación del autor de usar la variante v3_atd para la tarea de fotografía web real. No se dispone de datos para comparar PSNR, SSIM ni rendimiento percibido.

## Limitaciones y advertencias

- No es un lanzamiento oficial del autor: es una conversión comunitaria a fp16 y MLX; no se ha reentrenado ni validado visualmente por el autor original.
- El propio autor recomienda su 4xRealWebPhoto_v3_atd por encima de esta versión para la tarea de fotografía web real.
- No se ha evaluado la calidad visual en la aplicación, ni la velocidad, ni el pico de memoria en producción, ni imágenes de más de 1 MP.
- El error absoluto máximo fp16 frente al port fp32 es de 0,0221 en escala 0..1, lo que implica una desviación numérica no despreciable en algunos píxeles; no se ha comparado contra la red oficial ejecutada en fp16.
- La licencia es CC BY 4.0, que permite uso comercial con atribución; la model card original del autor contiene una errata ("CC-BY-0.4", licencia inexistente) que este repositorio interpreta como CC BY 4.0.
- Los derechos sobre los datos de entrenamiento (el dataset del autor, construido a partir de fotografías) no quedan establecidos por este repositorio, lo que es un riesgo a considerar en despliegues comerciales.
- El campo `recommendedMemoryGB` del manifiesto es un marcador de posición, no una medición real de memoria.
- No soporta texto, código, razonamiento ni ninguna capacidad de lenguaje; es exclusivamente image-to-image.
- El fichero no está en layout nativo MLX: usa nombres y layouts PyTorch, y el motor transpone en carga; no es directamente interoperable con otras herramientas MLX sin ese motor.
- Riesgo de alucinación: en el contexto de superresolución, el equivalente es la invención de detalle; el modelo está diseñado para no convertir bloques de compresión en detalle falso, pero no hay evaluación publicada que lo cuantifique.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/DRCT-L-RealWebPhoto-v4-MLX
- Checkpoint original (Phhofm): https://github.com/Phhofm/models/releases/download/4xRealWebPhoto_v4_drct-l/4xRealWebPhoto_v4_drct-l.pth
- Repositorio del autor: https://github.com/Phhofm/models
- Arquitectura DRCT: https://github.com/ming053l/DRCT (commit c0a8b51e69241cf7f8ae598053235ff498517935)
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
