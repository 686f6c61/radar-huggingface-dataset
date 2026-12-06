# tinylens/head-detector-small

## Resumen

tinylens/head-detector-small es un detector de objetos especializado en localizar cabezas humanas en fotografías, independientemente de la orientación de la persona (de frente, de perfil o de espaldas). Lo desarrolla tinylens y se construye mediante fine-tuning del modelo D-FINE nano preentrenado en COCO (ustc-community/dfine-nano-coco). Con solo 3,7 millones de parámetros, resuelve el problema de la anonimización y el cumplimiento de privacidad en imágenes: permite localizar cabezas para difuminarlas sin necesidad de reconocer identidades.

El modelo es relevante porque ofrece una licencia Apache-2.0 plenamente comercial, algo poco habitual en detectores de cabezas, que suelen emplear licencias AGPL o no comerciales. Además, su tamaño reducido (7 MB en ONNX int8) permite ejecutarlo en CPU con latencias de unos 22-24 ms por imagen de 640x640, lo que lo hace apto para procesamiento por lotes en servidores sin GPU.

La arquitectura subyacente es D-FINE, un detector transformer de tipo DETR con decodificación refinada, exportable a ONNX y compatible con la clase `DFineForObjectDetection` de transformers sin código remoto. El modelo se entrenó exclusivamente con anotaciones de cabezas de Open Images V7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE nano (detector transformer tipo DETR con decodificacion refinada) |
| Parametros totales | 3.748.117 (3,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | fp32 ONNX (18 MB), int8 ONNX (7 MB, pesos por canal simetricos, computo en fp32) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de `ustc-community/dfine-nano-coco`, un detector D-FINE preentrenado en COCO, y se ajusta finamente a 640x640 durante 12.000 pasos con lotes de 16, optimizador AdamW con learning rate 0,0002 y 1.000 pasos de warmup. La aumentación incluye recortes aleatorios (70-100 % por lado) en la mitad de las imágenes y volteos horizontales, conservando el checkpoint con mejor AP de validación. El entrenamiento se realizó en una única RTX 5070 Ti.

Los datos de entrenamiento son las primeras 29.999 imágenes (por ID) de las 52.964 imágenes de entrenamiento de Open Images V7 en las que la presencia o ausencia de cabezas humanas está verificada por humanos y ninguna contiene cajas de tipo group-of. Las anotaciones de Open Images son CC BY 4.0 sobre imágenes CC BY 2.0. La cuantización int8 almacena los pesos de convolución y multiplicación matricial como int8 simétrico por canal de salida con DequantizeLinear, pero el cómputo se realiza en fp32.

## Capacidades

- Detección de cabezas humanas en cualquier orientación: frontal, perfil y nuca.
- Salida de hasta 300 detecciones por imagen con puntuaciones sigmoideas y cajas en coordenadas normalizadas (centro x, centro y, ancho, alto).
- Exportación a ONNX (fp32 e int8) para inferencia con ONNX Runtime.
- Compatibilidad con `DFineForObjectDetection` de transformers sin código remoto.
- Ejecución en CPU con latencias reducidas gracias al tamaño reducido del modelo.
- No realiza reconocimiento facial ni identificación de personas: solo localiza la posición de las cabezas.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Anonimización automática de fotografías: el modelo detecta todas las cabezas y un paso posterior aplica desenfoque o pixelado, útil para cumplir normativas de privacidad antes de publicar imágenes.
- Procesamiento por lotes en servidores sin GPU: con 22-24 ms por imagen en CPU, permite anonimizar grandes volúmenes de fotos sin infraestructura de aceleración.
- Moderación de contenido en plataformas: detectar cabezas para revisar o filtrar imágenes enviadas por usuarios antes de su publicación.
- Edición fotográfica asistida: localizar cabezas para aplicar recortes inteligentes, reencuadres o etiquetado automático en herramientas de edición.
- Análisis de aforo y densidad en imágenes de eventos: contar cabezas en fotografías para estimar ocupación, teniendo en cuenta que las multitudes densas con cajas group-of quedan fuera del dominio de entrenamiento.
- Investigación en visión por computador: modelo base ligero y de licencia permisiva para experimentar con detección de objetos y fine-tuning posterior.
- Integración en pipelines de privacidad por diseño: incorporar la detección como primer paso de un flujo de saneamiento de imágenes en aplicaciones de mensajería o archivo documental.

## Benchmarks y rendimiento

Evaluación sobre 7.997 imágenes de test de Open Images V7 (7.972 cajas de cabeza), AP estilo COCO (IoU 0,50:0,95), a 640 px:

| Modelo | Params | Licencia | AP | AP50 | AP small | ms/imagen CPU |
|---|---|---|---|---|---|---|
| head-detector-small (este), fp32 ONNX | 3,7 M | Apache-2.0 | 44,41 | 72,20 | 14,58 | 22 |
| head-detector-small, int8 ONNX | 3,7 M | Apache-2.0 | 44,46 | 72,20 | 14,73 | 24 |
| head-detector-base, fp32 ONNX | 10,2 M | Apache-2.0 | 46,69 | 74,27 | 16,46 | 54 |
| head-detector-base, int8 ONNX | 10,2 M | Apache-2.0 | 46,68 | 74,29 | 16,44 | 50 |
| wesjos YOLO26n CrowdHuman | 2,5 M | AGPL-3.0 + CC-BY-NC-4.0 | 36,37 | 64,80 | 16,69 | 18 |
| wesjos YOLO11n | 2,6 M | AGPL-3.0 | 13,49 | 24,56 | 4,43 | 13 |
| wesjos YOLO11s | 9,4 M | AGPL-3.0 | 14,29 | 26,48 | 6,09 | 26 |
| wesjos YOLO11m | 20,1 M | AGPL-3.0 | 13,88 | 25,25 | 6,14 | 72 |
| wesjos YOLOv8n | 3,0 M | AGPL-3.0 | 14,65 | 25,78 | 5,02 | 14 |
| wesjos YOLOv8s | 11,1 M | AGPL-3.0 | 15,28 | 27,91 | 5,95 | 28 |
| wesjos YOLOv8m | 25,9 M | AGPL-3.0 | 15,16 | 26,92 | 4,67 | 65 |

El autor advierte de que este modelo se entrenó con el split de entrenamiento de Open Images, por lo que tiene ventaja en este conjunto de test. Los modelos de vigilancia comparados se entrenaron con imágenes de cámaras y el YOLO26n con CrowdHuman, por lo que en multitudes densas o metraje de cámara podrían obtener puntuaciones superiores. El único punto donde este modelo queda por detrás es AP small (14,73 int8 frente a 16,69 de YOLO26n CrowdHuman).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX int8 ocupa 7 MB y el fp32 18 MB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, A100, H100) acelerará la inferencia, pero no es necesaria; el modelo está pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado), transformers con `DFineForObjectDetection`, y exportación a otros runtimes compatibles con ONNX.
- Latencia estimada: 22 ms/imagen (fp32) y 24 ms/imagen (int8) en CPU para entradas de 640x640, según el autor.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por imagen.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | AP (Open Images test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/head-detector-small | 3,7 M | 640x640 | 44,41 | Apache-2.0 | Hugging Face |
| tinylens/head-detector-base | 10,2 M | 640x640 | 46,69 | Apache-2.0 | Hugging Face |
| wesjos YOLO26n CrowdHuman | 2,5 M | 640 px | 36,37 | AGPL-3.0 + CC-BY-NC-4.0 | Hugging Face |
| wesjos YOLO11n | 2,6 M | 640 px | 13,49 | AGPL-3.0 | Hugging Face |

La ventaja principal frente a los YOLO de wesjos es la licencia Apache-2.0, que permite uso comercial sin las obligaciones de AGPL ni la restricción no comercial de CC-BY-NC. En precisión sobre fotos cotidianas, este modelo supera ampliamente a los YOLO11 y YOLOv8, y queda por delante del YOLO26n en AP global, aunque por detrás en AP small.

## Limitaciones y advertencias

- El modelo se entrenó y evaluó con el split de entrenamiento de Open Images, por lo que los resultados de la tabla tienen ventaja de dominio; el rendimiento en otros conjuntos puede ser inferior.
- No detecta cajas de tipo group-of: en multitudes densas donde Open Images anota un grupo como una sola caja, el modelo puede fallar o dar detecciones incompletas.
- Rendimiento inferior en cabezas pequeñas (AP small 14,73) frente al YOLO26n CrowdHuman (16,69).
- Los modelos comparados de vigilancia podrían superarle en metraje de cámaras de seguridad, su dominio de entrenamiento.
- No realiza reconocimiento facial ni identificación; solo localiza cabezas, por lo que no debe usarse para identificar personas.
- La entrada se redimensiona a 640x640 sin mantener la relación de aspecto, lo que puede distorsionar objetos muy alargados.
- Riesgo de falsos positivos y negativos en imágenes con iluminación adversa, oclusiones o ángulos poco representados en Open Images.
- No se han documentado sesgos demográficos específicos; al entrenarse con Open Images (Flickr), puede heredar sesgos de composición del dataset.
- Licencia Apache-2.0 permite uso comercial, pero las imágenes de entrenamiento originales son CC BY 2.0 y las anotaciones CC BY 4.0; conviene revisar obligaciones de atribución si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/head-detector-small
- Modelo hermano (base): https://huggingface.co/tinylens/head-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/head-detector
- Modelo base: https://huggingface.co/ustc-community/dfine-nano-coco
- Codigo de datos, entrenamiento, evaluacion y exportacion: https://github.com/DenDen047/age
- YOLO26n CrowdHuman (comparado): https://huggingface.co/wesjos/YOLO26n-Crowdhuman-Head-Detection
- YOLO head detection (comparado): https://huggingface.co/wesjos/YOLO-head-detection
