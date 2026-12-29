# resoajoe/upscale-factor-nano-v2

## Resumen

`upscale-factor-nano-v2` es un clasificador de imágenes de tamaño ultrarreducido (47.029 parámetros, 187 KB en formato ONNX) desarrollado por el usuario de Hugging Face `resoajoe`. Su tarea es determinar si un parche de imagen de alta resolución es nativo, ha sido reescalado mediante interpolación clásica (2×, 3× o 4×) o ha pasado por un superresolutor neuronal (GAN/Swin2SR). Resuelve un problema concreto de forensia de imagen: distinguir reescalado tradicional de superresolución generada por IA en flujos de verificación y análisis de medios.

Es relevante ahora porque los pipelines de detección de contenido manipulado necesitan separar el reescalado clásico (inocuo) de la superresolución neuronal (potencialmente engañosa), y este modelo lo hace con un coste computacional mínimo apto para edge AI. La versión v2 incorpora en el entrenamiento superresolución neuronal Swin2SR real (2× y 4×) y recompresión JPEG Q=75–95, además de evaluar transferencia zero-shot a un upscaler BSRGAN no visto en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagen; tags indican uso de características DCT, arquitectura no especificada) |
| Parametros totales | 47.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ya en ONNX; 187 KB) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (transformer, CNN, etc.), pero los tags `dct` y `super-resolution` sugieren el uso de características en dominio de frecuencia (transformada discreta del coseno) para detectar la periodicidad introducida por interpolaciones. El modelo tiene 47.029 parámetros y pesa 187 KB en ONNX, lo que lo sitúa en la categoría de tiny model para inferencia en edge.

El entrenamiento se realizó sobre 80 imágenes fuente de alta resolución disjuntas de las de evaluación, generando 2.000 parches, con el 50 % sometidos a recompresión JPEG Q=75–95. A diferencia de v1, la v2 incluye en entrenamiento superresolución neuronal Swin2SR real (2× y 4×) y compresión JPEG posterior. Además, se evaluó transferencia zero-shot a un modelo BSRGAN real-world (Swin2SR-realworld-sr-x4-64-bsrgan-psnr) nunca visto en entrenamiento, en condiciones limpias y con JPEG Q=80. No se indica si hubo RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Clasificación de parches de imagen en 5 clases: `native_1x`, `classical_2x`, `classical_3x`, `classical_4x` y `learned_sr`.
- Detección binaria "reescalado sí/no" (cualquier tipo de upscaling frente a nativo).
- Identificación de superresolución neuronal (GAN/Swin2SR) frente a interpolación clásica.
- Mecanismo de rechazo: devuelve `unknown` cuando la confianza softmax superior es < 0,55 o cuando el parche es plano/sin textura (desviación estándar de luma < 0,02).
- Inferencia en formato ONNX, orientada a despliegue en edge.
- Sin soporte de texto, tool calling, agentes ni capacidades multilingües (es un modelo de visión).

## Casos de uso

- Verificación forense de imágenes en redacciones y agencias: analizar parches de una fotografía para determinar si procede de un upscaler neuronal antes de publicarla, usando la ventana de detección por parches (2.000 parches de 80 imágenes).
- Automatización de control de calidad en plataformas de contenido: filtrar imágenes que han pasado por superresolución IA para aplicar políticas de etiquetado o moderación.
- Detección de fraude documental: identificar imágenes de documentos o pruebas que han sido reescaladas artificialmente, gracias a la clase `learned_sr` y al umbral de confianza 0,55.
- Pipelines de edge AI en dispositivos con recursos limitados: su tamaño de 187 KB en ONNX permite ejecutarlo en hardware embebido para clasificar imágenes en el propio dispositivo sin enviar datos a la nube.
- Investigación en forensia de imagen: generar etiquetas automáticas de parches para entrenar o validar modelos de detección más grandes, usando el rechazo `unknown` para descartar parches planos.
- Auditoría de datasets de visión: detectar si imágenes de un conjunto de datos han sido superresueltas para evitar fugas o sesgos de dominio en el entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.000 parches de prueba disjuntos de imagen:

| Metrica | v2 Nano (187 KB ONNX) | Mejor baseline escalar |
|---|---|---|
| Precisión 5 clases (`native`, `2×`, `3×`, `4×`, `learned_sr`) | 0,8970 | no disponible |
| Macro-AP 5 clases | 0,9582 | 0,3882 (+0,5700) |
| AP binario "reescalado alguno" | 0,9960 | no disponible |

AP por clase frente al baseline escalar:

| Clase | AP v2 | AP baseline | Incremento |
|---|---|---|---|
| `native_1x` | 0,9540 | 0,7013 | +0,2527 |
| `classical_2x` | 0,9685 | 0,2043 | +0,7642 |
| `classical_3x` | 0,9819 | 0,3077 | +0,6742 |
| `classical_4x` | 0,9955 | 0,4392 | +0,5563 |
| `learned_sr` | 0,8913 | 0,2886 | +0,6027 |

Transferencia zero-shot a Swin2SR-realworld-BSRGAN-x4 (no visto en entrenamiento, 400 parches):

| Condición de prueba | Detectado como `learned_sr` | Detectado como reescalado (no nativo) |
|---|---|---|
| BSRGAN-x4 limpio | 82,8 % | 99,8 % |
| BSRGAN-x4 + JPEG Q=80 | 67,0 % | 94,2 % |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo pesa 187 KB en ONNX, por lo que la memoria necesaria es mínima y depende más del tamaño del parche de entrada que de los pesos.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU, GPU integrada o aceleradores edge (NPU, Coral, Jetson) por su tamaño tiny.
- Cabe en cualquier GPU consumer (RTX, GTX, incluso iGPU).
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integración en pipelines de visión con OpenCV o similar; no se documentan vLLM, llama.cpp ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| upscale-factor-nano-v2 | 47.029 | ONNX (187 KB) | Clasificación de factor de reescalado (5 clases) | MIT | Hugging Face |
| resoajoe/upscale-factor-nano (v1) | no disponible | no disponible | Clasificación de factor de reescalado (sin `learned_sr`) | no disponible | Hugging Face |
| caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr | no disponible | no disponible | Superresolución 4× (generador, no clasificador) | no disponible | Hugging Face |

No se dispone de modelos comparables de la misma tarea con datos públicos; el más cercano es su antecesor v1, que la model card describe con la limitación documentada de no haber probado GAN ni upscaler aprendido.

## Limitaciones y advertencias

- Dominio de despliegue no cubierto: no se ha probado con upscaling de ISP de cámara ni con superresolución por difusión (por ejemplo, SDXL upscaler).
- El rendimiento en transferencia zero-shot a `learned_sr` baja al 67,0 % con JPEG Q=80 frente al 82,8 % limpio; la recompresión degrada la detección.
- Requiere rechazo explícito: en parches planos (luma std < 0,02) o con confianza < 0,55 el modelo devuelve `unknown` y no debe interpretarse la salida como clasificación.
- Riesgo de falsos positivos/negativos no cuantificado fuera del dominio medido (fotografías reales de alta resolución con JPEG Q=75–95).
- Sin datos de sesgo documentados; no disponible.
- Licencia MIT permite uso comercial, pero la model card no ofrece garantías sobre precisión en producción.
- Modelo publicado con 0 descargas y 0 likes en el momento de la ficha; ecosistema de soporte mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/upscale-factor-nano-v2
- Modelo v1: https://huggingface.co/resoajoe/upscale-factor-nano
- Modelo BSRGAN de referencia: https://huggingface.co/caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr
