# quantum-suite/RealESRGAN-x4plus-MLX

## Resumen

RealESRGAN-x4plus-MLX es una conversión no oficial del checkpoint RealESRGAN_x4plus de Real-ESRGAN al formato MLX, empaquetada por quantum-suite para su uso en Apple Silicon. Real-ESRGAN es un modelo de superresolución ciega (blind super-resolution) desarrollado por Xintao Wang et al. que restaura imágenes del mundo real degradadas por ruido, desenfoque y artefactos de compresión, multiplicando la resolución por cuatro. El modelo original se publicó en ICCVW 2021 y su implementación de referencia vive en el repositorio xinntao/Real-ESRGAN de GitHub.

Este repositorio no contiene un modelo nuevo ni reentrenado: es una copia de los pesos oficiales `RealESRGAN_x4plus.pth` (tag v0.1.0) convertida a safetensors en float16 y con el layout de convoluciones adaptado a MLX (`[out, kH, kW, in]`). La arquitectura subyacente es RRDBNet con 23 bloques residuales-en-residuales densos, 64 canales de características y 32 canales de crecimiento, lo que suma 16,7 millones de parámetros. El peso del fichero safetensors es de 33,5 MB y el pico de memoria medido para una salida de 1024×1024 es de aproximadamente 1,4 GB.

La relevancia de esta ficha es acotada: sirve para desarrolladores que quieran ejecutar el upscaler x4 de Real-ESRGAN en macOS con chips Apple Silicon usando MLX, sin depender de PyTorch ni de MPS. No aporta mejoras de calidad sobre el modelo original y no publica evaluación de calidad propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (23 bloques residuales-en-residuales densos, 64 features, 32 canales de crecimiento) |
| Parametros totales | 16,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor indica que los pesos no están cuantizados; solo float16) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (float16, layout MLX, 702 tensores) |
| Tamano del checkpoint | 33.461.662 bytes (33,5 MB) |
| Entrada / salida | imagen a imagen, factor de escala x4 |
| Memoria unificada recomendada | 4 GB (pico medido ≈ 1,4 GB para salida 1024×1024) |
| Libreria | mlx |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo es RRDBNet, una red generativa convolucional compuesta por 23 bloques residuales-en-residuales densos (RRDB), cada uno con 64 canales de características y 32 canales de crecimiento, seguida de módulos de upsampling que aplican un factor x4. No es un transformer ni un modelo de difusión: es una GAN convolucional de superresolución. Los pesos incluidos en este repositorio son los del checkpoint oficial `RealESRGAN_x4plus.pth` (tag v0.1.0), que corresponde al modelo entrenado por los autores originales con datos sintéticos puros para superresolución ciega del mundo real.

Esta conversión concreta no incluye reentrenamiento, fine-tuning ni merging. El proceso aplicado fue determinista: ordenación de tensores por nombre, conservación de nombres, casting de float32 a float16 y transposición de los pesos de convolución 4D de PyTorch `[out, in, kH, kW]` a MLX `[out, kH, kW, in]` sin alterar valores. El SHA-256 del fichero resultante es `30b22186ea8cd33dad8a4648e21f495037be168067bbf1b69b6267428b701636`, y el del asset original descargado es `4fa0d38905f75ac06eb49a7951b426670021be3018265fd191d2125df9d682f1` (67.040.989 bytes). No se documentan detalles del dataset de entrenamiento original en la información disponible.

## Capacidades

- Superresolución de imágenes x4 sobre fotografías y escenas generales del mundo real.
- Restauración ciega frente a degradaciones complejas: ruido, desenfoque y artefactos de compresión JPEG.
- Procesamiento image-to-image con entrada de tamaño arbitrario y salida cuadruplicada.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de PyTorch en tiempo de inferencia.
- Integración con las apps de Quantum Suite a través del manifest `native/quantum-model.json` y el almacén compartido de modelos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del upscaling.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo aplica un factor x4 con supresión de ruido y artefactos de compresión, adecuado para digitalizaciones domésticas procesadas localmente en un Mac con Apple Silicon.
- Mejora de miniaturas y assets web: permite generar versiones de alta resolución de imágenes pequeñas antes de publicarlas, con un pico de memoria de 1,4 GB que cabe holgadamente en equipos de 8 GB de memoria unificada.
- Preprocesado para pipelines de visión por computador: aumentar la resolución de recortes de entrada antes de pasarlos a detectores o clasificadores que rinden mejor con más píxeles.
- Restauración de capturas de pantalla y documentos escaneados: el modelo x4plus está orientado a fotografía general, por lo que funciona razonablemente en capturas con artefactos de compresión, aunque para texto puro existen variantes específicas del proyecto original.
- Upscaling por lotes en aplicaciones de escritorio: al estar empaquetado como safetensors MLX con manifest y SHA-256, se integra en flujos de Quantum Suite para procesar colecciones de imágenes sin conexión a la nube.
- Prototipado e investigación en superresolución sobre macOS: sirve como baseline reproducible para comparar con otros métodos, dado que los pesos son idénticos a los oficiales y la conversión es determinista.
- Desarrollo de apps de edición fotográfica en Apple Silicon: el formato MLX evita la capa de traducción de PyTorch y simplifica el despliegue en apps nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validación funcional: un recorte de 256×256 se amplió a 1024×1024 mediante el motor de la app Quantum, verificando que la salida es finita y distinta de un redimensionado bicúbico. No se aportan métricas de calidad (PSNR, SSIM, LPIPS) ni comparativas numéricas.

## Requisitos de hardware

- VRAM/memoria unificada recomendada: 4 GB; pico medido de aproximadamente 1,4 GB para una salida de 1024×1024.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con soporte de MLX.
- Cabe en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada; el tamaño del checkpoint (33,5 MB) es despreciable.
- No está pensado para GPUs NVIDIA o AMD: los pesos están en layout MLX y en float16; para CUDA se deben usar los pesos oficiales de PyTorch.
- Opciones de despliegue: librería MLX y las apps de Quantum Suite que cargan el modelo desde el almacén compartido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESRGAN-x4plus-MLX (este) | 16,7 M | x4 | safetensors float16 / MLX | BSD 3-Clause | Hugging Face (quantum-suite) |
| Real-ESRGAN x4plus oficial | 16,7 M | x4 | PyTorch .pth float32 / PyTorch, CUDA | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |
| Real-ESRGAN x2plus oficial | no disponible en la informacion | x2 | PyTorch .pth / PyTorch | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |
| Real-ESRGAN x4plus anime (variante oficial) | no disponible en la informacion | x4 | PyTorch .pth / PyTorch | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |

La comparación relevante es contra el checkpoint oficial: mismos pesos, misma arquitectura y misma licencia; la diferencia es el runtime (MLX frente a PyTorch) y la precisión (float16 frente a float32). No se dispone de datos de benchmarks para comparar calidad entre variantes.

## Limitaciones y advertencias

- No es un lanzamiento oficial de los autores de Real-ESRGAN; es una conversión de terceros (quantum-suite) y así se declara en la model card.
- Solo funciona con MLX y Apple Silicon; los pesos no son directamente utilizables en PyTorch ni en CUDA sin reconversión.
- El casting a float16 puede introducir diferencias numéricas menores frente al checkpoint original en float32; no se documenta una evaluación de impacto en calidad.
- Orientado a fotografías y escenas generales; para ilustración, anime o texto existen variantes específicas del proyecto original que no están incluidas aquí.
- Riesgo de artefactos y alucinación visual: como toda GAN de superresolución, puede inventar texturas o detalles plausibles pero inexistentes, especialmente con factores de ampliación efectivos muy altos o entradas muy degradadas.
- No se publica evaluación de calidad (PSNR, SSIM, LPIPS) ni comparación con el original; la única validación es funcional.
- Sin datos de sesgos documentados; al ser un modelo de imagen, los sesgos potenciales provendrían del dataset de entrenamiento original, no descrito en esta información.
- Licencia BSD 3-Clause: permite uso comercial con atribución y conservación del aviso de copyright; hay que revisar el fichero NOTICE y LICENSE incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.
- No apto para tareas de lenguaje, razonamiento, código ni agentes; cualquier uso en esos dominios está fuera de su ámbito.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/RealESRGAN-x4plus-MLX
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release v0.1.0 con el checkpoint original: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.1.0
- Descarga directa del checkpoint original: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
- Paper (ICCVW 2021): Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data, Xintao Wang, Liangbin Xie, Chao Dong, Ying Shan.
