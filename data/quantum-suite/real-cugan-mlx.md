# quantum-suite/Real-CUGAN-MLX

## Resumen

Real-CUGAN-MLX es una conversión no oficial de los pesos del modelo Real-CUGAN de bilibili al formato nativo de MLX, pensada para ejecutarse en Apple Silicon. Real-CUGAN es una red neuronal convolucional de superresolución (upscaling) especializada en imágenes de anime, que permite ampliar una imagen 2x, 3x o 4x con distintos niveles de limpieza de ruido de compresión. El repositorio, publicado por quantum-suite, contiene 11 checkpoints en float16 con layout MLX listos para cargarse mediante la aplicación Quantum Upscaler.

El modelo resuelve el problema clásico del reescalado de material anime: las técnicas de interpolación tradicionales emborronan líneas y el ruido de compresión JPEG/WebP se amplifica al aumentar la resolución. Real-CUGAN aborda ambos problemas con una arquitectura UpCunet que separa la reconstrucción de detalle de la supresión de artefactos, ofreciendo variantes "conservative", "no-denoise" y "denoise1x/2x/3x" según cuánto se quiera limpiar la imagen.

La relevancia de esta ficha es doble: por un lado, documenta una conversión práctica para usuarios de Mac con chip Apple que quieran hacer upscaling local sin depender de CUDA; por otro, aclara que no se trata de un modelo de lenguaje ni de un transformer, sino de una CNN de visión de apenas 1,28 millones de parámetros por checkpoint, con licencia MIT y sin datos de benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Real-CUGAN UpCunet (CNN convolucional para superresolución) |
| Parámetros totales | 1.284.598 parámetros por checkpoint (según state-dict de origen) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | float16 (fp16), sin cuantización; una única variante "native" |
| Idiomas soportados | no aplica (procesa imágenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors con layout MLX `[out, kH, kW, in]` |
| Tamaño por checkpoint | entre 2,57 MB y 2,82 MB según escala |
| Escalas soportadas | 2x, 3x, 4x |
| Niveles de denoise | conservative, no-denoise, denoise1x, denoise2x, denoise3x (2x tiene los cinco; 3x y 4x solo conservative, no-denoise y denoise3x) |
| Pipeline | image-to-image |
| Librería | mlx |
| Hardware objetivo | Apple Silicon |

## Arquitectura y entrenamiento

Real-CUGAN emplea una red UpCunet, una arquitectura convolucional específicamente diseñada para superresolución de imágenes de anime. Cada checkpoint contiene 60 tensores y 1.284.598 parámetros en fp16, lo que lo convierte en un modelo extremadamente ligero (menos de 3 MB por archivo). La red opera sobre la imagen de entrada aplicando bloques convolucionales que reconstruyen detalle de alta frecuencia y, en las variantes con denoise, suprimen artefactos de compresión antes de ampliar.

Los pesos originales fueron entrenados por bilibili y publicados en su repositorio ailab bajo el release `updated_weights.zip`. Esta conversión no ha reentrenado nada: se limita a transformar los tensores del formato PyTorch original al layout MLX y a empaquetarlos en safetensors con metadatos de procedencia (SHA-256 del fichero fuente, URL, revisión y atribución). No hay información disponible sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni sobre si se usó RLHF o DPO (tampoco aplica a un modelo de visión).

La innovación técnica destacable es la separación en variantes de denoise: el usuario elige entre preservar el aspecto original ("conservative"), no tocar el ruido ("no-denoise") o aplicar tres niveles crecientes de limpieza ("denoise1x", "denoise2x", "denoise3x"). Esta granularidad es útil porque el material anime varía mucho en calidad de origen: un Blu-ray limpio no necesita el mismo tratamiento que un rip web con artefactos.

## Capacidades

- Superresolución de imágenes de anime a 2x, 3x y 4x.
- Limpieza de ruido de compresión con cinco niveles en 2x (conservative, no-denoise, denoise1x, denoise2x, denoise3x) y tres en 3x y 4x (conservative, no-denoise, denoise3x).
- Preservación de colores y aspecto original en modo conservative.
- Procesamiento image-to-image local en Apple Silicon mediante MLX.
- Carga a través de Quantum Upscaler y del almacén compartido Quantum Suite (id de catálogo `real-cugan`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general (solo upscaling), audio ni generación de texto.

## Casos de uso

- Restauración de fotogramas de anime en Blu-ray: aplicar `up2x-conservative` sobre un frame 1080p para obtener 4K preservando el grano y la paleta originales, sin introducir cambios de color.
- Limpieza de rips web con artefactos: usar `up2x-denoise3x` sobre una imagen comprimida con JPEG para eliminar el ruido de compresión antes de ampliar, obteniendo un resultado más nítido.
- Preparación de material para impresión o proyección: ampliar ilustraciones o keyframes a 3x o 4x con `up3x-conservative` o `up4x-conservative` para mantener la fidelidad artística en formatos de gran tamaño.
- Pipeline de remasterización por lotes: integrar los 11 checkpoints en un script que seleccione automáticamente la variante según la calidad de origen (conservative para fuentes limpias, denoise3x para fuentes ruidosas).
- Uso en Mac sin GPU dedicada: ejecutar el upscaling en un MacBook con chip Apple Silicon aprovechando MLX, sin necesidad de CUDA ni de tarjeta gráfica NVIDIA.
- Prototipado rápido de upscalers: al ser checkpoints de menos de 3 MB, sirven para experimentar con distintas escalas y niveles de denoise en un entorno local antes de decidir una configuración para producción.
- Comparación de variantes en investigación: estudiar el efecto del denoise en la percepción de detalle usando los cinco niveles de 2x sobre el mismo fotograma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como PSNR, SSIM, LPIPS ni comparaciones cuantitativas con otros upscalers.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; al ser un modelo de menos de 3 MB en fp16, la memoria necesaria es mínima (del orden de decenas de MB incluyendo buffers de imagen).
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX.
- Cabe en cualquier GPU consumer, incluida una RTX 4090 o una GTX 1650, siempre que se use el runtime adecuado; sin embargo, esta conversión concreta está pensada para MLX y Apple Silicon.
- Opciones de despliegue: Quantum Upscaler (carga nativa), MLX; para PyTorch, chaiNNer u otras herramientas se deben usar los ficheros originales de bilibili, ya que el layout MLX `[out, kH, kW, in]` no es directamente compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Escalas | Denoise | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-CUGAN-MLX (esta ficha) | 1.284.598 | 2x, 3x, 4x | 5 niveles en 2x, 3 en 3x/4x | MIT | Hugging Face (quantum-suite) |
| Real-CUGAN original (bilibili) | 1.284.598 | 2x, 3x, 4x | mismos niveles | MIT | GitHub bilibili/ailab |
| Otros upscalers de anime (p. ej. waifu2x, Real-ESRGAN) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La comparación directa con waifu2x o Real-ESRGAN no está documentada en la información proporcionada. La diferencia principal frente al Real-CUGAN original es el formato: esta versión usa safetensors con layout MLX para Apple Silicon, mientras que el original está en PyTorch `.pth` para CUDA/PyTorch.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos contextos es inadecuado.
- Especializado en anime: su rendimiento en fotografía real o ilustraciones no está documentado en la información disponible y podría no ser óptimo.
- Conversión no oficial: los pesos han sido transformados por quantum-suite, no por bilibili; aunque se preserva la procedencia con SHA-256, no hay garantía de equivalencia numérica exacta con el original.
- Layout MLX incompatible con PyTorch: no se puede cargar directamente en chaiNNer, ComfyUI u otras herramientas que esperen el formato `.pth` original.
- Licencia MIT: permite uso comercial, pero se debe conservar la atribución a bilibili y el aviso de cambios incluido en el fichero NOTICE.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (PSNR, SSIM) en la información disponible, por lo que la evaluación debe hacerse visualmente.
- Riesgo de sobre-suavizado: el uso de niveles altos de denoise (denoise3x) sobre material ya limpio puede eliminar detalle fino no deseado.
- Sin soporte de vídeo nativo: es un modelo image-to-image; para vídeo habría que procesar fotograma a fotograma, con el coste computacional asociado.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/Real-CUGAN-MLX
- Repositorio original de Real-CUGAN (bilibili): https://github.com/bilibili/ailab/tree/main/Real-CUGAN
- Release de pesos originales: https://github.com/bilibili/ailab/releases/download/Real-CUGAN/updated_weights.zip
- Repositorio ailab (revisión fijada): https://github.com/bilibili/ailab/tree/2799af78ef105b414cc4b796c67c8511acdcdf6f
