# tinylens/traffic-sign-light-detector-base

## Resumen

tinylens/traffic-sign-light-detector-base es un detector de objetos especializado en localizar señales de tráfico (cualquier tipo, incluida la señal de stop) y semáforos en fotografías de escenas urbanas. Lo desarrolla tinylens y se construye mediante fine-tuning del modelo D-FINE small de COCO, publicado por ustc-community. Con 10,2 millones de parámetros, es un modelo compacto pensado para inferencia en CPU y despliegue en el borde, no para servidores de altas prestaciones.

El modelo resuelve un problema acotado pero frecuente: dado un frame o una imagen, devolver las cajas delimitadoras de señales y semáforos con su probabilidad. No interpreta el tipo de señal ni el color del semáforo; para eso hay que encadenar un clasificador. Esta separación de responsabilidades lo hace útil como primera etapa de un pipeline de visión para automoción, señalización aumentada o análisis de imágenes de street view.

Es relevante por su relación entre tamaño, licencia permisiva (Apache-2.0) y rendimiento en su dominio: supera a detectores dedicados de señales europeas y británicas en las métricas publicadas por el autor, y se distribuye en ONNX int8 de 30 MB, lo que permite ejecutarlo en navegador o en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con decodificacion fine-grained), derivado de D-FINE small |
| Parametros totales | 10.249.905 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | fp32 (ONNX, 45 MB), int8 (ONNX, 30 MB) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

Se trata de un detector D-FINE, una familia de detectores transformer que refina las predicciones de cajas mediante un mecanismo de distribución fine-grained sobre las consultas de objeto. El modelo parte de los pesos de ustc-community/dfine-small-coco y se afina sobre el split de entrenamiento de Open Images V7, usando únicamente las anotaciones de cajas de las clases Traffic sign, Stop sign y Traffic light. Las anotaciones de Open Images son CC BY 4.0 sobre imágenes CC BY 2.0.

El entrenamiento colapsa las clases Traffic sign y Stop sign en una sola clase "sign", de modo que la cabeza de detección produce dos clases: señal y semáforo. No hay datos publicados sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO (no aplica en un detector). La innovación técnica destacable es la eficiencia: el modelo completo pesa 10,2 M de parámetros y se cuantiza a int8 sin pérdida medible de precisión (variación inferior a 0,1 puntos de AP en ambas clases), lo que permite inferencia en CPU a 52-56 ms por imagen.

## Capacidades

- Detección de señales de tráfico de cualquier tipo, incluidas las señales de stop, con cajas delimitadoras y probabilidad por clase.
- Detección de semáforos, sin determinar el color ni el estado de la luz.
- Salida en formato COCO: 300 consultas con puntuaciones sigmoid y cajas normalizadas (centro x, centro y, ancho, alto) relativas a la imagen.
- Entrada RGB normalizada a [0, 1] redimensionada a 640x640 sin preservar la relación de aspecto.
- Inferencia en CPU y en navegador gracias al formato ONNX int8.
- Integración nativa con transformers mediante DFineForObjectDetection, sin código remoto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un detector visual.

## Casos de uso

- Preprocesado para sistemas de señalización aumentada: el detector localiza señales y semáforos en cada frame y un clasificador posterior identifica el tipo concreto; la separación permite sustituir el clasificador sin reentrenar el detector.
- Análisis de imágenes de street view o mapas: procesar lotes de fotografías para inventariar la presencia y posición de señales y semáforos en una ciudad, con 56 ms por imagen en CPU.
- Asistencia a la conducción de bajo coste: ejecutar el modelo int8 en una Raspberry Pi o en el navegador de un dispositivo embebido para alertar de la presencia de señales en el campo de visión.
- Filtrado previo en pipelines de anotación: usar el detector para proponer cajas candidatas y reducir el trabajo manual de etiquetado en proyectos de datos de tráfico.
- Demo interactiva en navegador: la Space oficial ejecuta el modelo ONNX en el cliente sin subir imágenes, útil para validar la integración antes de desplegar.
- Control de calidad de inventario de señalización: comparar las detecciones contra un registro de señales conocidas para detectar señales nuevas, movidas o ausentes en imágenes repetidas de la misma vía.
- Moderación o análisis de contenido urbano: localizar señales y semáforos en imágenes subidas por usuarios para etiquetado automático o para recortar regiones de interés.

## Benchmarks y rendimiento

Evaluación COCO-style AP (IoU 0.50:0.95) y AP50 por clase sobre imágenes de test de Open Images V7 (175 imágenes y 184 cajas de señal; 100 imágenes y 141 cajas de semáforo). Todas las cifras las obtuvo el autor ejecutando cada modelo sobre las mismas imágenes.

| Modelo | Parametros | Licencia | Sign AP (AP50) | Light AP (AP50) | ms/imagen en CPU |
|---|---|---|---|---|---|
| tinylens/traffic-sign-light-detector-small, fp32 | 3,7 M | Apache-2.0 | 44,95 (54,37) | 37,60 (61,13) | 23 |
| tinylens/traffic-sign-light-detector-small, int8 | 3,7 M | Apache-2.0 | 45,52 (55,28) | 37,67 (61,44) | 25 |
| **tinylens/traffic-sign-light-detector-base, fp32** | 10,2 M | Apache-2.0 | 45,38 (57,06) | 41,39 (65,09) | 52 |
| **tinylens/traffic-sign-light-detector-base, int8** | 10,2 M | Apache-2.0 | 45,29 (56,89) | 41,43 (65,53) | 56 |
| D-FINE small COCO (stop sign, traffic light) | 10,3 M | Apache-2.0 | 26,94 (32,49) | 37,97 (63,03) | 72 |
| D-FINE nano COCO (stop sign, traffic light) | 3,8 M | Apache-2.0 | 27,23 (33,37) | 36,24 (59,78) | 33 |
| dsilbermann YOLO26m (señales europeas) | 22,0 M | AGPL-3.0 | 22,30 (37,99) | n/a | 67 |
| pgodlews multi8-v4-s (señales UK) | 9,4 M | AGPL-3.0 | 11,69 (20,53) | n/a | 103 |
| pgodlews multi8-v4-n (señales UK) | 2,6 M | AGPL-3.0 | 11,14 (20,35) | n/a | 40 |

El modelo int8 supera a todos los comparados en AP y AP50 para señales y semáforos. La ventaja en señales es amplia (unos 18 puntos sobre D-FINE nano COCO); en semáforos es de +3,4 puntos sobre D-FINE small COCO, dentro del ruido del test. D-FINE nano COCO es más rápido en CPU (33 ms frente a 56 ms) y pgodlews multi8-v4-n también (40 ms frente a 56 ms).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 de 30 MB cabe en memoria de cualquier dispositivo y el fp32 de 45 MB también.
- GPU recomendadas: no necesarias. En caso de usar GPU, cualquier tarjeta con soporte CUDA (RTX 4090, A100, H100) acelera la inferencia, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el formato int8 está pensado para CPU y navegador.
- Opciones de despliegue: ONNX Runtime (recomendado para int8), transformers con DFineForObjectDetection, exportación a otros runtimes ONNX compatibles. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput: 52 ms por imagen en fp32 y 56 ms en int8 en CPU (medidos por el autor); el throughput depende del número de núcleos y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (Sign AP / Light AP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/traffic-sign-light-detector-base | 10,2 M | 640x640 | 45,38 / 41,39 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| D-FINE small COCO | 10,3 M | 640x640 | 26,94 / 37,97 | Apache-2.0 | Hugging Face, transformers |
| dsilbermann YOLO26m (señales europeas) | 22,0 M | 640x640 | 22,30 / n/a | AGPL-3.0 | Hugging Face, pesos YOLO |
| pgodlews multi8-v4-s (señales UK) | 9,4 M | 1280x1280 | 11,69 / n/a | AGPL-3.0 | Hugging Face, pesos YOLO |

Frente a los detectores dedicados de señales, la ventaja en AP de señal es de más de 20 puntos, aunque conviene matizar que aquellos se entrenaron con imágenes de una cámara de salpicadero y aquí se evalúan sobre fotografías de Flickr, un dominio distinto. Frente a D-FINE small COCO, el modelo base mejora la detección de señales de forma clara y la de semáforos de forma marginal.

## Limitaciones y advertencias

- No identifica el tipo de señal ni el color del semáforo; solo localiza. Para esas tareas hay que encadenar un clasificador.
- El conjunto de evaluación es pequeño (175 imágenes para señales, 100 para semáforos), por lo que las diferencias de pocos puntos, especialmente en semáforos, pueden estar dentro del ruido.
- Entrenado exclusivamente con Open Images V7, cuyas imágenes son fotografías cotidianas de Flickr y no footage de salpicadero; el rendimiento en vídeo de conducción puede diferir del reportado.
- La entrada se redimensiona a 640x640 sin preservar la relación de aspecto, lo que puede distorsionar objetos en imágenes con formatos extremos.
- Riesgo de falsos positivos en escenas con objetos que se parecen a señales o semáforos (carteles, luces de vehículos), dado que solo hay dos clases y no se publican umbrales de calibración.
- Licencia Apache-2.0 permite uso comercial, pero las imágenes de entrenamiento de Open Images tienen condiciones propias (CC BY 2.0 en las imágenes y CC BY 4.0 en las anotaciones); conviene revisar la atribución si se redistribuye el modelo.
- No dispone de métricas de sesgo por región geográfica ni por condiciones de iluminación; no se han publicado análisis de robustez ante lluvia, noche o desenfoque.
- El modelo fue creado y actualizado en diciembre de 2026 y no tiene descargas ni likes registrados, por lo que carece de validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/traffic-sign-light-detector-base
- Modelo hermano (small, 3,7 M): https://huggingface.co/tinylens/traffic-sign-light-detector-small
- Demo en navegador: https://huggingface.co/spaces/tinylens/traffic-sign-light-detector
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- Detector de señales europeas comparado: https://huggingface.co/dsilbermann/traffic_sign_detection_europe
- Detector de señales UK comparado: https://huggingface.co/pgodlews/uk-traffic-signs-yolo11
