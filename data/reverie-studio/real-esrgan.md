# reverie-studio/Real-ESRGAN

## Resumen

Real-ESRGAN es un modelo de superresolución de imagen (image upscaling) desarrollado originalmente por Xintao Wang, Liangbin Xie, Chao Dong e Ying Shan, presentado en ICCVW 2021. Resuelve el problema de la superresolución ciega en condiciones del mundo real, es decir, reconstruir imágenes de alta resolución a partir de entradas degradadas por ruido, compresión, desenfoque y artefactos propios de imágenes reales, no solo por un downsampling ideal.

Este repositorio concreto, `reverie-studio/Real-ESRGAN`, es un espejo (mirror) no oficial mantenido por Reverie Studio. Contiene copias sin modificar de dos ficheros de pesos del release original de GitHub (`RealESRGAN_x4plus.pth` y `realesr-general-x4v3.pth`) junto con sus conversiones a safetensors. No se ha reentrenado, cuantizado ni fusionado nada: los tensores conservan nombres, formas, valores y dtype float32 originales.

Es relevante porque ofrece una vía de descarga centralizada con formato safetensors (sin pickle, legible por MLX y otros frameworks) para pipelines de escalado de imagen en producción. El modelo escala imágenes por un factor de 4x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generativa de superresolucion (RRDBNet en `x4plus`, SRVGGNetCompact en `general-x4v3`); detalles exactos no disponibles en la ficha |
| Parametros totales | No disponible (tamano de pesos: ~67 MB para `x4plus`, ~4,9 MB para `general-x4v3`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 sin cuantizar |
| Idiomas soportados | No aplica (procesamiento de imagen) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch `.pth` (checkpoint) y `.safetensors` (conversion sin perdida) |

## Arquitectura y entrenamiento

Real-ESRGAN emplea una arquitectura de superresolución basada en redes generativas adversarias (GAN) entrenada con datos sintéticos puros para simular degradaciones del mundo real. El modelo `RealESRGAN_x4plus` usa una red generadora de tipo RRDBNet (Residual in Residual Dense Block Network) con un factor de escala de 4x. El modelo `realesr-general-x4v3` usa una arquitectura más ligera y compacta (SRVGGNetCompact), pensada para mayor eficiencia con un tamaño de pesos de apenas ~4,9 MB.

La innovación principal del trabajo original es el pipeline de degradación sintética de alta orden que modela ruido, desenfoque, compresión JPEG y artefactos de redimensionado para que el modelo generalice a imágenes reales degradadas. El repositorio espejo no aporta información adicional sobre número de tokens, composición del dataset ni detalles de RLHF/DPO, ya que no es un modelo de lenguaje. Los ficheros `.pth` originales son checkpoints de PyTorch que deben cargarse con `torch.load(..., weights_only=True)`.

## Capacidades

- Superresolución de imagen con factor de escala 4x.
- Reconstrucción de imágenes degradadas en condiciones reales (ruido, desenfoque, compresión, artefactos).
- Dos variantes: `x4plus` (mayor calidad, ~67 MB) y `general-x4v3` (más ligera y rápida, ~4,9 MB).
- Carga directa en PyTorch mediante `.pth` y en frameworks compatibles con safetensors (MLX, entre otros).
- No soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es exclusivamente un modelo de visión para escalado de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo reconstruye detalles y reduce artefactos de compresión, adecuado por su entrenamiento con degradaciones sintéticas realistas.
- Escalado de imágenes para impresión: ampliar imágenes a 4x antes de imprimir en tamaños mayores, usando `x4plus` cuando prima la calidad.
- Mejora de miniaturas y assets web: procesar lotes de imágenes pequeñas con `general-x4v3` por su bajo coste computacional y tamaño reducido.
- Preprocesado en pipelines de visión por computador: aumentar la resolución de entradas antes de tareas de detección o segmentación.
- Restauración de frames de vídeo de baja calidad: aplicar el modelo frame a frame en flujos de postproducción.
- Integración en servicios de descarga centralizada: el repositorio sirve como espejo con safetensors para pipelines que evitan formato pickle, por ejemplo en entornos MLX o con requisitos de seguridad de carga de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; por el tamaño de pesos (~67 MB para `x4plus`, ~4,9 MB para `general-x4v3`), la inferencia es viable en GPU consumer de gama media y en CPU, aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeño para ejecutarse en tarjetas consumer (RTX 3060, RTX 4090, etc.), pero no hay datos oficiales en la información proporcionada.
- Cabe en GPU consumer: sí, por el reducido tamaño de los pesos, aunque sin cifras de VRAM confirmadas.
- Opciones de despliegue: carga directa en PyTorch (`torch.load`), lectura de safetensors en frameworks compatibles (MLX, etc.); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| Real-ESRGAN (este espejo) | No disponible (~67 MB / ~4,9 MB en pesos) | 4x | BSD 3-Clause | Hugging Face (espejo) y GitHub original |
| Real-ESRGAN original (xinntao) | No disponible | 4x | BSD 3-Clause | GitHub releases |
| Otros modelos de superresolucion (p. ej. ESRGAN, SwinIR) | No disponible | Variable | Variable | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores originales (Xintao Wang et al.).
- No se ha reentrenado ni cuantizado; los pesos son idénticos a los del release original.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento ni multilingües.
- Riesgo de artefactos o alucinaciones visuales en la reconstrucción de detalles finos, propio de los modelos GAN de superresolución (caveat general de la técnica, no documentado específicamente en la ficha).
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin respaldo implícito; debe conservarse el aviso de copyright y la licencia original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del espejo.
- Los datos de arquitectura, parámetros exactos y benchmarks no están disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/reverie-studio/Real-ESRGAN
- Repositorio original: https://github.com/xinntao/Real-ESRGAN
- Release v0.1.0 (RealESRGAN_x4plus.pth): https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.1.0
- Release v0.2.5.0 (realesr-general-x4v3.pth): https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Paper (ICCVW 2021): Xintao Wang, Liangbin Xie, Chao Dong, Ying Shan, "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data"
