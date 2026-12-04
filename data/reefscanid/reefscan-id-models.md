# ReefScanID/reefscan-id-models

## Resumen

ReefScan-ID models es una colección de dos modelos ONNX que implementan un pipeline de segmentación y clasificación para la estimación automática de cobertura de coral vivo y blanqueamiento a partir de fotografías de buceo. Lo desarrolla ReefScanID, un proyecto de curso de Deep Learning de la Universidad BINUS, y se publica como complemento de la aplicación web ReefScan-ID, que ejecuta la inferencia íntegramente en el navegador mediante ONNX Runtime Web sin enviar las imágenes a ningún servidor.

El pipeline reproduce el método de transecto fotográfico submarino (UPT): la etapa 1, un SegFormer-B0 derivado de `nvidia/mit-b0`, etiqueta cada píxel como coral, sustrato u "otro"; la etapa 2, un EfficientNet-B0 inicializado con pesos ImageNet, clasifica el parche de 128 px alrededor de cada punto de coral como sano, blanqueado o muerto. Sobre esa base se calculan la cobertura de coral vivo y el porcentaje de blanqueamiento, y se asigna una categoría según la norma indonesia KepMenLH No. 4/2001.

Es relevante por su enfoque de despliegue extremo a extremo en el cliente (modelos de 15 y 16 MB, sin dependencias de servidor) y por publicar métricas de error a nivel de foto en un conjunto de test de 392 imágenes. No obstante, se trata de un modelo de ámbito académico, no entrenado con arrecifes indonesios y con licencia que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etapa 1: SegFormer-B0 (transformer jerárquico con decoder MLP). Etapa 2: EfficientNet-B0 (CNN con compound scaling) |
| Parametros totales | No disponible de forma desglosada; tamaños de archivo ONNX: 15.156.827 bytes (etapa 1) y 16.038.404 bytes (etapa 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada etapa 1 `[1, 3, H, W]` a 512 px de alto, etapa 2 parches de 128×128 px |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX float32) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | NVIDIA Source Code License for SegFormer (etapa 1); uso no comercial |
| Formato de pesos | ONNX (`stage1_segformer_b0.onnx`, `stage2_efficientnet_b0.onnx`) |

## Arquitectura y entrenamiento

La etapa 1 es un SegFormer-B0 inicializado desde `nvidia/mit-b0` y afinado sobre el split de entrenamiento de Coralscapes, con las clases del dataset colapsadas en tres categorías (coral, sustrato, otro). Se entrenó con recortes aleatorios de 512×512, 50 épocas, AdamW con learning rate 6e-5 y entropía cruzada ponderada; el checkpoint publicado corresponde a la época 37, la mejor por mIoU de validación. La salida es un tensor de logits `[1, 3, H/4, W/4]` que se reescala bilinealmente (`align_corners=False`) al tamaño de la foto y se resuelve con argmax.

La etapa 2 es un EfficientNet-B0 inicializado con los pesos ImageNet de torchvision (`EfficientNet_B0_Weights.IMAGENET1K_V1`) y entrenado sobre parches de 128 px procedentes de Coralscapes y del dataset NOAA PIFSC ESD Coral Bleaching, 30 épocas; el checkpoint es la época 9, la mejor por macro-F1 en validación de Coralscapes. Devuelve logits `[N, 3]` (sano, blanqueado, muerto) y mapas de activación de clase `cam` de `[N, 3, 7, 7]`. Ambos grafos incorporan la normalización ImageNet (media/desviación) y la etapa 2 redimensiona internamente de 128 a 224 px. La conversión a ONNX se validó contra los checkpoints de PyTorch: diferencia máxima de logits de ~3×10⁻⁶ (etapa 1) y ~9×10⁻⁴ (etapa 2), con etiquetas idénticas.

## Capacidades

- Segmentación semántica densa de imágenes de arrecife en tres clases: coral, sustrato y otro (agua abierta, peces, equipo).
- Clasificación de parches de coral en tres estados: sano, blanqueado y muerto.
- Generación de mapas de activación de clase (CAM) de 7×7 para cada parche clasificado.
- Cálculo end-to-end de cobertura de coral vivo y porcentaje de blanqueamiento mediante muestreo de puntos en rejilla (30 o 60 puntos por foto, semilla determinista basada en el índice de la foto).
- Asignación de categoría de estado del arrecife según KepMenLH No. 4/2001 (Buruk, Sedang, Baik, Baik sekali).
- Inferencia en navegador con ONNX Runtime Web, sin envío de datos a servidores.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Monitorización de cobertura de coral en campañas de buceo: el pipeline procesa fotos cenitales de transecto y devuelve un porcentaje de coral vivo con un error medio absoluto de 5,60 puntos con 60 puntos por foto, adecuado para seguimiento aproximado de arrecifes.
- Educación y formación de biólogos marinos: la app permite visualizar cómo funciona el método de conteo por puntos sobre imágenes reales, con mapas CAM que muestran qué regiones activan cada clase.
- Herramienta de campo sin conectividad: al ejecutarse en el navegador con ONNX Runtime Web, permite estimar cobertura en embarcaciones o zonas remotas sin subir imágenes a la nube, útil por privacidad y por ancho de banda.
- Precribado de grandes volúmenes de fotos: descarta o prioriza imágenes para revisión experta según la categoría KepMenLH asignada (coincidencia del 82,6% con etiquetas expertas con 60 puntos).
- Detección preliminar de blanqueamiento: pese a subestimar el blanqueamiento (2,95 puntos de media), sirve como alerta temprana en series temporales de un mismo arrecife.
- Integración en aplicaciones web de ciencia ciudadana: los modelos de 15 y 16 MB caben en el cliente y permiten ofrecer estimaciones instantáneas a usuarios no expertos que suben fotos de inmersión.
- Prototipado de pipelines de segmentación con SegFormer-B0 y EfficientNet-B0 en entornos de recursos limitados, como referencia de conversión ONNX validada numéricamente.

## Benchmarks y rendimiento

Validación sobre el split de validación de Coralscapes:

| Métrica | Valor |
|---|---|
| Etapa 1, mIoU | 0,6775 |
| Etapa 1, IoU coral | 0,6284 |
| Etapa 1, IoU sustrato | 0,6733 |
| Etapa 1, IoU otro | 0,7309 |
| Etapa 2, macro-F1 | 0,7743 |
| Etapa 2, recall sano | 0,884 |
| Etapa 2, recall blanqueado | 0,689 |
| Etapa 2, recall muerto | 0,722 |

Test end-to-end sobre 392 fotos de Coralscapes (errores en puntos porcentuales por foto):

| Puntos por foto | Error medio absoluto cobertura de coral vivo | Error medio absoluto blanqueamiento | Misma categoría KepMenLH que el experto |
|---|---|---|---|
| 30 | 6,43 (377 fotos) | 5,08 (267 fotos) | 79,3% (377 fotos) |
| 60 | 5,60 (379 fotos) | 4,38 (297 fotos) | 82,6% (379 fotos) |

No se han publicado resultados de benchmarks por etapa de forma aislada en el conjunto de test (mIoU de etapa 1 y macro-F1 de etapa 2 pendientes de cálculo).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los modelos suman unos 31 MB en float32 y pueden ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; cualquier GPU integrada o discreta acelera la inferencia vía WebGPU/WebGL en el navegador. En servidor, cualquier GPU consumer sirve.
- Cabe en GPU consumer: sí, en todas (RTX 4090, RTX 3060, GTX 1650, etc.), con un consumo de memoria despreciable.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime (Python/C++), y conversión a otros runtimes ONNX compatibles. No se distribuyen pesos GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño de los modelos y la resolución de entrada (512 px de alto en etapa 1, parches de 128 px en etapa 2) se espera latencia de decenas a cientos de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReefScan-ID (etapa 1) | SegFormer-B0 | ~3,7 M (B0) | Imagen 512×1024 | Segmentación coral/sustrato/otro | NVIDIA Source Code License | ONNX en HF |
| ReefScan-ID (etapa 2) | EfficientNet-B0 | ~5,3 M (B0) | Parches 128×128 | Clasificación sano/blanqueado/muerto | NVIDIA Source Code License | ONNX en HF |
| nvidia/mit-b0 | SegFormer-B0 | ~3,7 M | Imagen variable | Segmentación genérica (ImageNet/ADE20K) | NVIDIA Source Code License | HF |
| EfficientNet-B0 (torchvision) | EfficientNet-B0 | ~5,3 M | Imagen 224×224 | Clasificación ImageNet | BSD-3-Clause | torchvision |

No se dispone de datos de benchmarks comparativos con otros modelos específicos de segmentación de arrecifes en la información proporcionada.

## Limitaciones y advertencias

- No entrenado con arrecifes indonesios: los datos provienen del mar Rojo (Coralscapes) y Hawái (NOAA), lo que puede degradar el rendimiento en otras regiones biogeográficas.
- El blanqueamiento se subestima: solo el 57,1% de los puntos realmente blanqueados se leen como tal en test, con una infraestimación media de 2,95 puntos.
- El coral muerto se confunde frecuentemente con sustrato (49,1% de los puntos muertos en test), lo que no afecta a la cobertura de coral vivo pero sí a las cifras de mortalidad.
- Los errores de la etapa 1 se propagan: el coral no detectado nunca se evalúa en la etapa 2.
- Sensibilidad a condiciones de imagen: en pruebas de robustez con 30 puntos, el error de cobertura pasa de 10,33 puntos en fotos limpias a 29,54 con dominante azul fuerte, 16,97 con desenfoque de 5 px y 19,48 con imagen oscura y ruido intenso. La compresión JPEG y la media resolución apenas afectan.
- Solo válido para fotos cenitales de transecto; las fotos oblicuas no son marcos UPT válidos.
- Licencia NVIDIA Source Code License for SegFormer: uso comercial no permitido; restringido a investigación y educación no comerciales.
- Riesgo de alucinación conceptual: el pipeline puede asignar categorías KepMenLH con aparente confianza aunque la imagen no sea un transecto válido, sin mecanismo de rechazo.
- Resultados son estimaciones, no sustituyen a un muestreo de arrecife realizado por expertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReefScanID/reefscan-id-models
- Repositorio de la aplicación: https://github.com/GilbertOwen/reefscan-id
- Paper SegFormer (arXiv:2105.15203): https://arxiv.org/abs/2105.15203
- Dataset Coralscapes: https://huggingface.co/datasets/EPFL-ECEO/coralscapes
- Dataset NOAA PIFSC ESD Coral Bleaching: https://huggingface.co/datasets/NMFS-OSI/NOAA-PIFSC-ESD-CORAL-Bleaching-Dataset
- Modelo base nvidia/mit-b0: https://huggingface.co/nvidia/mit-b0
