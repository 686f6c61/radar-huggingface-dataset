# Sumwith/crack-unet-resnet34

## Resumen

Sumwith/crack-unet-resnet34 es un modelo de segmentación semántica binaria diseñado para detectar grietas en imágenes de infraestructuras. Lo publica el usuario Sumwith en Hugging Face y combina una arquitectura U-Net con un codificador ResNet34 preentrenado con pesos de ImageNet. Su propósito práctico es generar máscaras binarias de grietas a partir de fotografías de superficies de hormigón, asfalto u otros materiales de obra.

El modelo se distribuye principalmente en formato ONNX (FP32), pensado para ejecutarse con ONNX Runtime en CPU, aunque el repositorio incluye también el estado de pesos de PyTorch (`unet_resnet34_continued.pth`) empleado antes de la exportación. La entrada se redimensiona a 256×256 píxeles y la salida se interpreta como logits, que se convierten en máscara binaria aplicando sigmoide y un umbral de 0,50. Según el autor, el checkpoint alcanza un IoU de grieta de 0,6080 y un IoU medio de 0,7958 en su partición de test.

Es relevante ahora como ejemplo de pipeline de segmentación de bajo coste computacional orientado a despliegue en producción: aunque el repositorio tiene cero descargas y cero likes, incluye notebook de entrenamiento, benchmarks de inferencia (171,57 FPS en ONNX FP32, 476 FPS en TensorRT FP16 y 653 FPS en TensorRT INT8) y un Docker separado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con codificador ResNet34 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 256×256 píxeles) |
| Tipos de cuantizacion | FP32 ONNX; benchmarks reportados con TensorRT FP16 e INT8 (motores separados) |
| Idiomas soportados | en (etiqueta de la model card; el modelo procesa imagenes, no texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (crack_unet_resnet34_256.onnx) y PyTorch state dict (unet_resnet34_continued.pth) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica de segmentación semántica con un codificador ResNet34. El codificador se inicializó con pesos de ImageNet, lo que aporta características visuales preentrenadas al extractor de rasgos, mientras que la parte decodificadora reconstruye la máscara a resolución de entrada. El modelo produce logits por píxel y el script de inferencia (`infer.py`) aplica sigmoide, umbraliza a 0,50 y redimensiona la máscara binaria con interpolación por vecino más próximo al tamaño original de la imagen.

El entrenamiento se documenta en un notebook público en GitHub (enlace Krishna-Sumwith/crack-segmentation-deployment) usando el Crack Segmentation Dataset de Kaggle (lakshaymiddha/crack-segmentation-dataset). La model card no detalla el número de tokens (no aplica), el tamaño del dataset, las épocas, la función de pérdida ni si hubo técnicas de refinamiento posteriores como RLHF o DPO, por lo que esos datos quedan como no disponibles. La evaluación reportada por el autor sobre la partición de test indica 0,6080 de IoU para la clase grieta y 0,7958 de IoU medio sobre el checkpoint de PyTorch.

## Capacidades

- Segmentación semántica binaria de grietas en imágenes de superficies e infraestructuras.
- Generación de máscaras binarias a tamaño original de imagen mediante posprocesado (umbral 0,50 y redimensionado nearest-neighbour).
- Inferencia en CPU con ONNX Runtime (exportación FP32 incluida) y despliegue acelerado con TensorRT (FP16/INT8 reportados).
- Procesamiento de imágenes con entrada fija de 256×256 píxeles en formato NCHW y espacio de color BGR (OpenCV).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multimodalidad texto-imagen. Es un modelo puramente visual de segmentación.

## Casos de uso

- Inspección automatizada de firmes y carreteras: el modelo clasifica píxeles de grietas en fotografías de asfalto capturadas por vehículos de inspección, generando máscaras reutilizables para medir longitud y anchura de fisuras.
- Monitorización de estructuras de hormigón: a partir de imágenes de puentes, muros o pilares, el pipeline produce máscaras binarias que alimentan sistemas de seguimiento temporal de la evolución de grietas.
- Preetiquetado en anotación de datasets: al ser un modelo ligero, puede usarse para generar máscaras iniciales que revisores humanos corrigen, reduciendo el coste de anotación manual.
- Prototipado en investigación de visión por computador: el repositorio incluye notebook de entrenamiento y script de inferencia, lo que permite reproducir y adaptar el pipeline a nuevos dominios con un ResNet34 preentrenado.
- Despliegue en dispositivos de borde con CPU: la exportación ONNX FP32 permite ejecutar a ~171 FPS sin GPU, adecuado para cámaras conectadas a mini-PC o Raspberry Pi en campo (el rendimiento concreto en hardware embebido no está documentado).
- Despliegue en servidores con GPU y TensorRT: los benchmarks reportados (476 FPS FP16, 653 FPS INT8) permiten usar el modelo como filtro rápido sobre vídeo en tiempo real en pipelines de inspección masiva.
- Integración en un contenedor Docker: el autor mantiene una aplicación Docker en el repositorio de GitHub, útil como base para servicios API de segmentación.

## Benchmarks y rendimiento

El autor reporta métricas de calidad (sobre el checkpoint PyTorch en el split de test) y de rendimiento (sobre exportaciones ONNX y motores TensorRT). No se reportan comparaciones con otros modelos de segmentación en la información disponible.

| Metrica | Valor |
|---|---|
| Crack IoU (test) | 0,6080 |
| Mean IoU (test) | 0,7958 |
| Throughput ONNX FP32 | 171,57 FPS |
| Latencia ONNX FP32 | 5,83 ms |
| Throughput TensorRT FP16 | 476 FPS |
| Latencia TensorRT FP16 | 1,995 ms |
| Throughput TensorRT INT8 | 653 FPS |
| Latencia TensorRT INT8 | 1,422 ms |

Nota: las cifras de throughput y latencia son las publicadas por el autor en la model card. Los motores TensorRT se construyen por separado respecto a la exportación ONNX incluida en el repositorio. El hardware exacto usado en esos benchmarks no está especificado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un U-Net con codificador ResNet34 y entrada de 256×256, el consumo es reducido, pero no se aporta cifra concreta en la información.
- GPU recomendadas: no disponible. El autor documenta ejecución en CPU con ONNX Runtime y en GPU con TensorRT (FP16/INT8) sin especificar modelos de GPU.
- Cabe en GPU consumer: no hay confirmación explícita, aunque el tamaño reducido de la arquitectura y la entrada de 256×256 son compatibles con GPUs consumer como RTX 4090 o inferiores (dato no verificado en la documentación).
- Opciones de despliegue: ONNX Runtime (ejemplo incluido en CPU), TensorRT (motores FP16/INT8 reportados en los benchmarks) y un contenedor Docker mantenido en el repositorio de GitHub que usa un checkpoint PyTorch.
- Latencia y throughput estimados: 5,83 ms / 171,57 FPS en ONNX FP32; 1,995 ms / 476 FPS en TensorRT FP16; 1,422 ms / 653 FPS en TensorRT INT8, según los valores reportados por el autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de segmentación de grietas (por ejemplo, variantes con encoder EfficientNet, ResNet50 o U-Net entrenadas específicamente sobre Crack500 o DeepCrack). La tabla siguiente resume los datos del modelo frente a lo disponible.

| Modelo | Encoder | Contexto/entrada | IoU grieta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumwith/crack-unet-resnet34 | ResNet34 (ImageNet) | 256×256 px | 0,6080 (test autor) | no disponible | Hugging Face (ONNX +PyTorch) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor explícitamente indica que el modelo es para investigación y prototipado, y que no tiene un rendimiento establecido para tomar decisiones automatizadas de seguridad estructural.
- La iluminación, la escala de la imagen, la textura de la superficie y el material pueden degradar las predicciones; no se documenta evaluación por dominio.
- La entrada está fijada a 256×256 píxeles, lo que puede perder grietas finas en imágenes de alta resolución y obliga a redimensionar (con posible pérdida de información) antes de la inferencia.
- No se incluyen imágenes de entrenamiento en el repositorio, lo que dificulta la auditoría de sesgos y la evaluación de la distribución de datos.
- El IoU de grieta (0,6080) es moderado; para aplicaciones críticas se requiere validación específica en el dominio de destino.
- La licencia no está indicada, por lo que el uso comercial y la redistribución quedan sin marco jurídico explícito.
- La etiqueta de idioma es "en", aunque el modelo es de visión y no procesa texto.
- El repositorio tiene 0 descargas y 0 likes, sin historial de mantenimiento; el Docker del autor se mantiene de forma separada del ejemplo CPU.
- El hardware exacto de los benchmarks no está especificado, por lo que la latencia y el throughput no son reproducibles de forma directa.

## Enlaces

- Hugging Face: https://huggingface.co/Sumwith/crack-unet-resnet34
- Repositorio de GitHub (notebook de entrenamiento, benchmarks y código del Docker): https://github.com/Krishna-Sumwith/crack-segmentation-deployment
- Crack Segmentation Dataset (Kaggle): https://www.kaggle.com/datasets/lakshaymiddha/crack-segmentation-dataset
