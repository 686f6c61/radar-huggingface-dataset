# sujalchauhan/kla-speckle-sr-model

## Resumen

NAFSR es un modelo de restauración de imagen que combina eliminación de ruido speckle con superresolución 2× en un único paso. Desarrollado por el usuario de Hugging Face `sujalchauhan` en el contexto del proyecto KLA, toma una imagen en escala de grises de 128×128 píxeles contaminada y devuelve una imagen limpia de 256×256. Es relevante porque resuelve en una sola inferencia dos tareas que habitualmente se encadenan de forma separada, y porque su entrenamiento está orientado a una degradación concreta: ampliación seguida de ruido speckle multiplicativo gamma de orden 3.

La arquitectura es una NAFNet con forma de U y configuración `warp`, con 11,17 millones de parámetros. El modelo se distribuye con pesos en PyTorch (repositorio de 0,1 GB) bajo licencia MIT y pipeline `image-to-image`, pensado para aplicaciones de inspección, imagen médica o teledetección donde el ruido speckle es habitual.

El modelo es muy reciente (publicado el 27 de diciembre de 2026) y cuenta con 62 descargas y 1 like en Hugging Face, por lo que la documentación y los datos de evaluación disponibles son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet U-Net (variante `warp`) |
| Parametros totales | 11,17 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija 128×128 en escala de grises) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repositorio de 0,1 GB, cargado mediante `kla_restore.Restorer`) |
| Pipeline | image-to-image |
| Entrada | imagen en escala de grises de 128×128 |
| Salida | imagen en escala de grises de 256×256 |

## Arquitectura y entrenamiento

El modelo sigue el diseño NAFNet (*Nonlinear Activation Free Network*), una red convolucional en forma de U que elimina las funciones de activación convencionales (ReLU/GELU) en favor de un bloque de atención simplificado y una multiplicación por puertas no lineal. La variante usada en este modelo se denomina `warp` en el proyecto original. La red opera directamente sobre la imagen, sin condicionamiento por texto ni por otro tipo de entrada.

La degradación objetivo declarada por el autor es `zoom(clean × gamma speckle, 0.5, order=3)`: un ruido speckle multiplicativo con distribución gamma de orden 3 aplicado a la imagen limpia, seguido de un reescalado (*zoom*). No se detalla en la información disponible el número de ejemplos de entrenamiento, la composición del dataset, ni si se emplearon técnicas como DPO, RLHF o entrenamiento adversarial. El código de entrenamiento está enlazado en el repositorio de GitHub del proyecto, pero no se han extractado sus detalles en la información proporcionada.

## Capacidades

- Eliminación de ruido speckle multiplicativo sobre imágenes en escala de grises.
- Superresolución 2× (de 128×128 a 256×256) integrada en el mismo pase de inferencia.
- Restauración conjunta en una sola llamada, sin necesidad de encadenar un denoiser y un upscaler por separado.
- Entrada y salida como arrays de NumPy en coma flotante, gestionados por la utilidad `kla_restore.Restorer`.
- Carga directa desde Hugging Face mediante `snapshot_download`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio.

## Casos de uso

- Inspección industrial con imagen de ultrasonidos o radar: el ruido speckle es intrínseco a estas modalidades; el modelo puede ampliar una captura de baja resolución y reducir el speckle en una sola inferencia antes de pasar a un clasificador de defectos.
- Teledetección (SAR): las imágenes de radar de apertura sintética tienen speckle aplazado; el modelo permite limpiar y duplicar la resolución de recortes de 128×128.
- Imagen médica (ecografía, OCT): reducción de speckle y ampliación 2× de parches de bajo tamaño antes de su análisis por otro modelo.
- Restauración como preprocesado en pipelines de detección: se puede situar como primera capa de una cadena PyTorch junto a un detector o segmentador que espere 256×256.
- Reproducción de experimentos de denoising: sirve como punto de partida (`nafsr_warp_full`) para comparar contra baseline bicúbica o desenfoque + bicúbica en una tarea concreta y reproducible.
- Integración educativa o de investigación: el modelo pesa solo 0,1 GB y 11,17 M de parámetros, lo que lo hace manejable para experimentación en portátiles con GPU consumer.

## Benchmarks y rendimiento

Resultados sobre 320 imágenes de validación según la model card (SSIM calculado con `skimage`, PSNR en dB):

| Método | SSIM | PSNR (dB) |
|---|---|---|
| bicubic (align_corners=False) | 0,5278 | 22,68 |
| bicubic (align_corners=True) | 0,5386 | 22,93 |
| blur 0.8 + bicubic | 0,6384 | 25,92 |
| nafsr_warp_full | 0,7883 | 28,68 |
| nafsr_warp_full + opciones elegidas en validación | 0,7905 | 28,77 |

Los baselines se refieren a interpolaciones bicúbicas y desenfoque seguidos de bicúbica, sin aprendizaje. No se han publicado resultados frente a otros modelos de restauración aprendidos en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 11,17 M de parámetros, el modelo ocupa del orden de 45 MB en FP32 y unos 22 MB en FP16; la VRAM real dependerá del framework y del tamaño de la entrada (128×128 fija), no de la longitud de contexto.
- GPU recomendadas: no crítico por tamaño; cualquier GPU con soporte CUDA puede ejecutarlo. Funciona también en CPU para lotes pequeños.
- Cabe en GPU consumer (RTX 4050, RTX 3060, RTX 4090, etc.) sin problemas.
- Despliegue: la opción documentada es Python con `kla_restore` (instalado desde `git+https://github.com/sujalchauhan25/KLA-`) y `huggingface_hub`. No se ha documentado exportación a ONNX, TensorRT ni GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| NAFSR (este) | 11,17 M | Denoising speckle + SR 2× | MIT | Hugging Face (62 descargas) |
| NAFNet original | del orden de 17-29 M (no disponible aquí) | Denoising de imagen general | MIT | Repositorio oficial de Megvii |
| Baseline blur + bicúbica | 0 | Denoising suave + SR 2× | — | Implementación trivial con OpenCV/Pillow |
| Modelos genéricos de SR (por ejemplo, Real-ESRGAN) | no disponible en la información | SR perceptual recalada | BSD-3 | Varios |

Los baselines bicúbicos y de desenfoque + bicúbica aparecen en la propia model card con SSIM 0,54 y 0,64 y PSNR 22,9 y 25,9 dB respectivamente, por debajo de NAFSR (0,79 SSIM y 28,8 PSNR). No se dispone de comparación con otros modelos de restauración aprendidos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una degradación muy concreta (zoom + speckle gamma de orden 3, bicanal 2×). Puede degradarse en otros tipos de ruido o en factores de reescalado distintos.
- Entrada y salida son de tamaño fijo: 128×128 → 256×256 en escala de grises. No procesa imágenes en color ni de otros tamaños sin preprocesado.
- El autor no detalla el dataset de entrenamiento ni el tamaño del conjunto de validación; los 320 parches de validación son un conjunto reducido.
- No se han publicado medidas de sesgo, riesgo de alucinaciones (el modelo puede añadir texturas que no estaban en la imagen original durante la superresolución) ni evaluación perceptual más allá de SSIM/PSNR.
- La licencia MIT es permisiva y permite uso comercial sin restricciones significativas, pero no hay garantías de robustez en producción.
- La documentación es escasa: no hay paper ni demo pública enlazada; las comparaciones son solo contra baselines triviales.
- El proyecto es muy reciente y con bajo número de descargas; no hay evidencia madura de su calidad fuera del conjunto de validación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sujalchauhan/kla-speckle-sr-model
- Repositorio de código: https://github.com/sujalchauhan25/KLA-
- Perfil del autor: https://huggingface.co/sujalchauhan
