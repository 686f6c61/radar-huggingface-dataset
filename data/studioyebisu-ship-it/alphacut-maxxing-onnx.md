# StudioYebisu-ship-it/AlphaCut-maxxing-ONNX

## Resumen

AlphaCut-maxxing ONNX es una exportación del modelo de eliminación de fondos y matting BEN3, empaquetada en formato ONNX para su ejecución con onnxruntime. Lo publica el usuario StudioYebisu-ship-it como parte del proyecto AlphaCut-maxxing, una herramienta de recorte automático de imágenes. El modelo resuelve la tarea de segmentación de primer plano: dado un tensor de imagen RGB de 1024x1024 píxeles, devuelve una máscara alfa de un solo canal con la misma resolución, adecuada para composición y matting de precisión.

La relevancia de esta ficha es doble. Por un lado, ofrece un artefacto ONNX autocontenido (un único archivo de unos 431 MB) que puede ejecutarse sin autenticación en entornos de producción con onnxruntime, incluyendo CoreML en Apple Silicon gracias a la reescritura de los nodos `Gather`/`Reshape`. Por otro, su licencia es mixta: el código y el empaquetado son MIT, pero el codificador visual deriva de Meta DINOv3 y queda sujeto a la DINOv3 License, lo que condiciona el uso comercial.

El repositorio tiene un tamaño de 0,9 GB y no registra descargas ni likes en el momento de la consulta. No se dispone de información sobre arquitectura interna, número de parámetros, datos de entrenamiento ni benchmarks; esta ficha refleja únicamente lo que la model card y los metadatos permiten afirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación/matting; codificador visual derivado de DINOv3 ViT-B/16) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1024x1024) |
| Tipos de cuantización | no disponible (el artefacto publicado es FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT para código y empaquetado; DINOv3 License para los pesos del codificador visual (`mit-and-dinov3`) |
| Formato de pesos | ONNX (archivo `ben3-1024.onnx`, 431.653.403 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura completa del modelo. La model card indica que se trata de una exportación ONNX de una sola cabeza (`selected-v2`) en FP32, con entrada `pixels` de forma `[1, 3, 1024, 1024]` y salida `alpha` de forma `[1, 1, 1024, 1024]`. El grafo incluye nodos `Reshape` por cabeza después de cada `Gather`, un ajuste introducido para compatibilidad con CoreML en Apple Silicon. El checkpoint de origen es `ben3.safetensors` del repositorio `StudioYebisu-ship-it/BEN3-safetensors-ComfyUI` (commit `daa332318560b94800483f8670cbaf0c5dd1c4e9`).

El codificador visual deriva de Meta DINOv3, concretamente de `facebook/dinov3-vitb16-pretrain-lvd1689m`, un ViT-B/16 preentrenado con el método DINOv3 sobre el conjunto LVD-1689M. No se especifican en la información proporcionada el número de tokens de entrenamiento del cabezal de matting, la composición del dataset de segmentación, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO (estas dos últimas no tendrían sentido en una tarea de visión). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Eliminación de fondo (background removal) sobre imágenes RGB de 1024x1024 píxeles, con salida de máscara alfa de un canal a la misma resolución.
- Matting de precisión: la salida alfa permite composición con bordes suaves, adecuada para recorte fino de sujetos.
- Segmentación de primer plano de un solo sujeto por inferencia (una cabeza `selected-v2`).
- Ejecución en onnxruntime, incluyendo el proveedor CoreML para Apple Silicon.
- Entrada y salida tensoriales fijas, lo que facilita su integración en pipelines deterministas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- **Recorte automático en herramientas de diseño gráfico**: el modelo recibe una imagen de 1024x1024 y devuelve la máscara alfa, que se puede aplicar como canal de transparencia en Photoshop, GIMP o Figma mediante un plugin que invoque onnxruntime.
- **Generación de avatares y fotos de producto**: en un pipeline de comercio electrónico, se separa el producto del fondo para generar imágenes con fondos neutros o de estudio de forma masiva, aprovechando la resolución nativa de 1024x1024.
- **Preprocesado para modelos generativos**: la máscara alfa sirve como entrada de control para modelos de difusión (inpainting, composición) que necesitan un recorte limpio del sujeto antes de generar el fondo.
- **Edición de vídeo asistida**: aplicando el modelo fotograma a fotograma sobre secuencias cortas, se obtiene un canal alfa para composición (chroma key alternativo) en herramientas de postproducción; la latencia dependerá del hardware y del proveedor de onnxruntime.
- **Automatización de catálogos y marketplaces**: integrado en un servicio backend con onnxruntime, procesa lotes de imágenes para cumplir requisitos de fondo blanco o transparente en listados de productos.
- **Aplicaciones móviles y de escritorio con CoreML**: gracias a la reescritura de nodos `Gather`/`Reshape`, el grafo es compatible con CoreML en Apple Silicon, lo que permite recorte local en apps de macOS o iOS sin enviar imágenes a la nube.
- **Investigación en matting**: como referencia reproducible (hash SHA-256 documentado) para comparar algoritmos de segmentación o para hacer fine-tuning sobre el checkpoint safetensors de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el artefacto es FP32 con 431.653.403 bytes de pesos (aproximadamente 0,43 GB). La inferencia requiere además memoria para activaciones a resolución 1024x1024; no se dispone de cifras medidas. Como orientación, un presupuesto de 2-4 GB de VRAM es razonable para FP32, pero no está confirmado por el autor.
- **GPU recomendadas**: no disponibles. Por tamaño, cualquier GPU con al menos 4 GB de VRAM debería poder cargar los pesos; se recomiendan A100, H100 o RTX 4090 para procesamiento por lotes de alta concurrencia.
- **Consumer GPU**: el tamaño de pesos (0,43 GB) sugiere que cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, siempre que la memoria para activaciones no sea limitante; no confirmado.
- **Opciones de despliegue**: onnxruntime (CPU, CUDA, CoreML, DirectML), integración en ComfyUI mediante el checkpoint safetensors de origen, y servidores de inferencia compatibles con ONNX.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas para establecer una comparativa rigurosa. Se indican alternativas de la misma categoría (eliminación de fondo/matting) sin cifras comparativas:

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| AlphaCut-maxxing ONNX (BEN3) | Matting/segmentación ONNX | 1024x1024 | MIT + DINOv3 | Hugging Face, onnxruntime |
| BEN3 (checkpoint safetensors) | Matting/segmentación | 1024x1024 | MIT + DINOv3 | Hugging Face, ComfyUI |
| RMBG-1.4 / RMBG-2.0 (BRIA) | Eliminación de fondo | variable | no comercial en algunos casos | Hugging Face |
| U2-Net / IS-Net | Segmentación salient object | variable | Apache 2.0 / MIT | Repositorios públicos |

No se han publicado métricas (IoU, SAD, MSE) que permitan comparar AlphaCut-maxxing ONNX con estas alternativas.

## Limitaciones y advertencias

- **Licencia mixta**: el código y el empaquetado son MIT, pero los pesos del codificador visual derivan de DINOv3 y quedan sujetos a la DINOv3 License. Es imprescindible revisar `DINOV3_LICENSE.md` antes de cualquier uso comercial; la licencia DINOv3 puede imponer restricciones adicionales.
- **Sin datos de entrenamiento ni evaluación**: no se documentan el dataset de matting, el proceso de ajuste ni métricas de calidad, lo que impide garantizar su comportamiento en dominios concretos (pelo, transparencias, objetos finos).
- **Entrada fija**: el grafo espera exactamente `[1, 3, 1024, 1024]`; imágenes de otra resolución requieren redimensionado previo, con posible pérdida de detalle en bordes.
- **Una sola cabeza (`selected-v2`)**: no se ofrece selección de cabezas ni salidas múltiples; el modelo está orientado a un único tipo de segmentación.
- **Sesgos**: no disponibles; al derivar de DINOv3, podría heredar sesgos del preentrenamiento visual de Meta, pero no se han documentado.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de máscaras incorrectas en imágenes ambiguas o con fondos complejos.
- **Madurez**: el repositorio no registra descargas ni likes y no hay evidencia de uso en producción; conviene validarlo en el dominio objetivo antes de desplegarlo.
- **Idiomas**: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/AlphaCut-maxxing-ONNX
- Checkpoint de origen (BEN3 safetensors para ComfyUI): https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI
- Repositorio del proyecto AlphaCut-maxxing: https://github.com/yebisu0529-ship-it/AlphaCut-maxxing
- Licencia DINOv3: https://huggingface.co/StudioYebisu-ship-it/AlphaCut-maxxing-ONNX/blob/main/DINOV3_LICENSE.md
- Modelo DINOv3 de referencia: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
