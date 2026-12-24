# UGREENDEV/RK182X-CNN-MobileNetV2

## Resumen

CNN-MobileNetV2-T20 es una conversión al formato RKNN de la red de clasificación de imágenes MobileNetV2 de onnx/model zoo, publicada por UGREENDEV. El modelo está orientado a la inferencia en el NPU de los chips Rockchip RK1820 y RK1828, con cuantización entera w8a8 y resolución fija de 224x224 píxeles.

La relevancia de esta ficha es acotada: no se distribuye un transformer de propósito general, sino un artefacto de despliegue empaquetado para una familia concreta de aceleradores de borde. Para un desarrollador que integre clasificación de imágenes en hardware Rockchip, el repositorio ofrece los pesos convertidos, un manifiesto de configuración y sumas SHA-256 para verificar la integridad.

El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, no registra descargas ni likes, y la model card no documenta precisión, conjunto de datos de entrenamiento ni benchmarks propios: el rendimiento debe asumirse igual al del MobileNetV2 original en el zoo de ONNX, extremo que no está verificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 (bloques con convoluciones separables en profundidad y cuellos de botella residuales invertidos) |
| Parametros totales | no disponible en la informacion proporcionada (el MobileNetV2 estándar del zoo de ONNX ronda los 3,5 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión por clasificación, entrada de imagen 224x224) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones en int8) en la unica configuracion publicada |
| Idiomas soportados | no disponible (el pipeline es image-classification; los nombres de clase del dataset ImageNet son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos RKNN (runtime RKNN v1.1.0), con config.json, manifiesto de ficheros y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo fuente es MobileNetV2, una CNN diseñada para clasificación de imágenes eficiente en recursos, disponible en el repositorio `onnx/models` bajo la ruta de clasificación de visión (`validated/vision/classification/mobilenet`). Esta publicación no incluye el entrenamiento ni el ajuste fino: solo la conversión al formato RKNN y los ficheros de configuración asociados.

La conversión se ha realizado con RKNN Runtime v1.1.0 y cuantización w8a8, lo que reduce el consumo de memoria y el coste computacional del NPU a cambio de una pérdida de precisión habitual en cuantización entera que el autor no cuantifica en la ficha. La configuración publicada es `MobileNetV2-224x224-w8a8-1`, con entrada de 224x224 píxeles y ejecución en 1 núcleo NPU. El repositorio incluye `LICENSE`, `NOTICE` con la atribución de la conversión y sumas SHA-256 por fichero, lo que permite verificar la integridad antes del despliegue.

## Capacidades

- Clasificación de imágenes en 224x224 con salida de etiquetas de tipo ImageNet, según el modelo fuente del zoo de ONNX.
- Inferencia cuantizada w8a8 optimizada para el NPU de RK1820 y RK1828.
- Ejecución en un solo núcleo NPU, apta para pipelines embebidos con presupuesto de cómputo bajo.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, generación de texto, visión general, audio ni modos de pensamiento.
- Sin capacidades multilingües más allá de las etiquetas de clase en inglés del modelo fuente.

## Casos de uso

- Clasificación embebida de objetos en dispositivos Rockchip RK1820/RK1828: el artefacto RKNN se carga directamente en el runtime v1.1.0 y ejecuta inferencia sobre 224x224 sin necesidad de conversión adicional.
- Inspección visual en línea de producción: con 1 núcleo NPU y cuantización w8a8, el modelo es adecuado para clasificar piezas o productos en cadenas de bajo margen de cómputo, siempre que las categorías coincidan con las del modelo fuente.
- Filtrado previo de imágenes en cámaras y sensores de borde: reduce el volumen de datos enviados a la nube descartando o etiquetando fotogramas en el propio dispositivo.
- Prototipos de búsqueda visual o etiquetado automático: la salida de clasificación puede servir como característica gruesa para indexar imágenes antes de una etapa más pesada.
- Validación de pipelines de conversión a RKNN: el repositorio es útil como referencia de empaquetado (config.json, SHA256SUMS, NOTICE) para equipos que convierten modelos propios a RKNN.
- Verificación de integridad de artefactos en despliegue: `sha256sum -c SHA256SUMS` en el directorio de configuración permite validar los ficheros antes de desplegar en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta exactitud top-1, top-5 ni latencias, ni compara la versión cuantizada w8a8 con el modelo flotante original.

## Requisitos de hardware

- Chips soportados: RK1820 y RK1828. La model card restringe explícitamente la compatibilidad a estas dos referencias.
- VRAM o memoria: no disponible. Al ser un despliegue sobre NPU con pesos int8 y una CNN de tamaño compacto, la huella esperada es mínima, pero la ficha no la cuantifica.
- GPU recomendadas: no aplicable. No es un modelo para CUDA; el objetivo es el NPU de Rockchip. Tampoco hay dato de compatibilidad con CPU genérica, llama.cpp ni vLLM.
- Opciones de despliegue: RKNN Runtime v1.1.0 con su driver correspondiente. El autor indica comprobar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Descarga: `hf download UGREENDEV/CNN-MobileNetV2-T20 --revision v1.1.0 --local-dir ./CNN-MobileNetV2-T20`, o descarga selectiva mediante `snapshot_download` con `allow_patterns`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantizacion | Contexto o entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| CNN-MobileNetV2-T20 (esta ficha) | CNN MobileNetV2 | w8a8 | Imagen 224x224 | Apache 2.0 | Hugging Face, revision v1.1.0 | Optimo para NPU RK1820 y RK1828 |
| MobileNetV2 de onnx/models | CNN MobileNetV2 | Flotante | Imagen 224x224 | Apache 2.0 | Repositorio de ONNX | Modelo fuente, no empaquetado para RKNN |
| CNN-MobileNetV2-T20 original en PyTorch/torchvision | CNN MobileNetV2 | Flotante | Imagen 224x224 | BSD-3-Clause | torchvision o fuente de referencia | No verificado en la informacion proporcionada |
| Otros modelos de clasificación de borde | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos en la información de la búsqueda |

## Limitaciones y advertencias

- El modelo solo está validado en RK1820 y RK1828; no se documenta compatibilidad con otras plataformas ni con ejecución en CPU o GPU.
- La cuantización w8a8 implica una posible pérdida de precisión frente al modelo flotante; el autor no publica métricas de degradación.
- La conversión es un derivado del modelo fuente de `onnx/models`, por lo que está sujeta a las restricciones de uso y atribución de su licencia y a las condiciones de las licencias de RKNN Toolkit y RKNN Runtime.
- Las bibliotecas del runtime no se incluyen en el repositorio; el despliegue requiere obtenerlas por separado.
- El repositorio registra 0 descargas y 0 likes y ocupa 0,0 GB según los metadatos, lo que apunta a una publicación muy reciente o con contenido mínimo; conviene verificar el contenido real antes de usarlo en producción.
- No hay información sobre sesgos, composición del conjunto de datos de entrenamiento del modelo fuente ni sobre el riesgo de clasificaciones erróneas fuera de las clases del dataset original.
- La model card no documenta idiomas ni contexto, datos que no aplican a este tipo de modelo de vision, pero que tampoco se detallan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-MobileNetV2
- Modelo fuente en el zoo de ONNX: https://github.com/onnx/models/tree/main/validated/vision/classification/mobilenet
- Configuración publicada: https://huggingface.co/UGREENDEV/RK182X-CNN-MobileNetV2/tree/main/MobileNetV2-224x224-w8a8-1
- Licencia del modelo fuente: https://huggingface.co/UGREENDEV/RK182X-CNN-MobileNetV2/blob/main/LICENSE
- Atribución de la conversión: https://huggingface.co/UGREENDEV/RK182X-CNN-MobileNetV2/blob/main/NOTICE
