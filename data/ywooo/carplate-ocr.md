# Ywooo/carplate-ocr

## Resumen

Ywooo/carplate-ocr es un modelo de deteccion de objetos especializado en la localizacion de matriculas de vehiculos (license plates), afinado a partir de PekingU/rtdetr_v2_r18vd, un detector RT-DETR v2 con backbone ResNet-18. Lo desarrolla el usuario Ywooo y esta orientado a un pipeline OCR de matriculas coreanas, combinando la deteccion con PaddleOCR para la lectura de caracteres. El modelo se publica bajo licencia Apache 2.0 y con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga.

La relevancia del modelo radica en su enfoque de dos etapas: primero detecta la region de la matricula con RT-DETR y despues delega el reconocimiento de texto en PaddleOCR. Al partir de un detector ligero (ResNet-18), el coste computacional es bajo y puede ejecutarse en GPU de consumo, lo que lo hace atractivo para sistemas de control de acceso, peajes o aparcamiento en tiempo real.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors compatible con la libreria transformers y con la pipeline object-detection. El ambito linguistico declarado es unicamente el coreano (ko), y no se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (transformer detector end-to-end) con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | object-detection |
| Modelo base | PekingU/rtdetr_v2_r18vd |
| Tamano del repositorio | ~0,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en RT-DETR v2, un detector de objetos end-to-end que combina un backbone convolucional (ResNet-18 en esta variante) con un encoder y decoder de tipo transformer. RT-DETR elimina la necesidad de anchors y de supresion no maxima (NMS) en la fase de post-proceso, lo que simplifica el despliegue y reduce la latencia frente a detectores clasicos como YOLO. La variante r18vd emplea un backbone ligero orientado a inferencia en tiempo real.

El modelo ha sido afinado (finetune) sobre PekingU/rtdetr_v2_r18vd para la tarea especifica de deteccion de matriculas. No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de aumento de datos o ajuste fino con RLHF/DPO (no aplicable en deteccion). El pipeline descrito en las etiquetas combina la deteccion con PaddleOCR para el reconocimiento optico de caracteres de la matricula.

## Capacidades

- Deteccion de matriculas de vehiculos en imagenes: localiza la region de la matricula y devuelve bounding boxes.
- Integracion con PaddleOCR para el reconocimiento de caracteres de la matricula detectada (pipeline OCR completo).
- Deteccion de objetos end-to-end sin NMS, lo que simplifica el post-proceso.
- Especializado en matriculas coreanas; el idioma declarado es unicamente coreano.
- Compatible con la pipeline object-detection de transformers y con endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente de vision para deteccion.
- No dispone de modo thinking, vision multimodal general ni audio.

## Casos de uso

- Control de acceso en aparcamientos: el modelo detecta la matricula en la imagen de la camara de entrada y el pipeline con PaddleOCR extrae el texto para validar el acceso contra una base de datos de vehiculos autorizados.
- Peajes automaticos: deteccion y lectura de matriculas en tiempo real gracias al backbone ligero ResNet-18, que permite procesar flujos de video con baja latencia en GPU de consumo.
- Gestion de flotas: registro automatico de entradas y salidas de vehiculos en instalaciones logisticas, combinando la deteccion con un sistema de trazabilidad.
- Seguridad vial y videovigilancia: identificacion de matriculas en grabaciones para busqueda de vehiculos, con la salvedad de que el ambito linguistico es coreano.
- Aparcamiento inteligente: calculo de tiempo de estancia a partir de la matricula detectada en las camaras de entrada y salida.
- Digitalizacion de documentacion de vehiculos: extraccion de la matricula en fotografias de permisos o fichas tecnicas coreanas para su procesamiento automatico.
- Prototipado rapido de sistemas OCR: al partir de un detector preentrenado y afinado, sirve como base para experimentar con pipelines de deteccion + reconocimiento en proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un detector RT-DETR con backbone ResNet-18 y un repositorio de ~0,1 GB, la huella de memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 para inferencia en tiempo real; A100 o H100 no son necesarias para este tamano de modelo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se dispone de cifras oficiales.
- Opciones de despliegue: transformers (pipeline object-detection), endpoints compatibles de Hugging Face; para el reconocimiento de texto se requiere PaddleOCR como componente adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ywooo/carplate-ocr | Deteccion de matriculas (coreano) | RT-DETR v2 + ResNet-18 | Imagenes | Apache 2.0 | Gated en Hugging Face |
| PekingU/rtdetr_v2_r18vd | Deteccion de objetos generica | RT-DETR v2 + ResNet-18 | Imagenes | no disponible en esta ficha | Publico en Hugging Face |
| Detectores tipo YOLO (familia) | Deteccion de objetos generica | CNN | Imagenes | variable (AGPL o Apache segun version) | Amplia |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas especializadas en deteccion de matriculas.

## Limitaciones y advertencias

- El modelo esta especializado en matriculas coreanas; su rendimiento en matriculas de otros paises no esta documentado y previsiblemente sera inferior.
- No se han publicado metricas de precision, recall o mAP, por lo que no es posible evaluar su calidad objetiva antes de probarlo.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion adversa, oclusion, angulos pronunciados o matriculas sucias, comun en detectores de este tipo; no cuantificado en la informacion disponible.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar su uso automatizado en produccion.
- El pipeline completo depende de PaddleOCR como componente externo para el reconocimiento de caracteres; el modelo por si solo no lee el texto de la matricula.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso del modelo base PekingU/rtdetr_v2_r18vd y de PaddleOCR antes de un despliegue comercial.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la procedencia de las imagenes utilizadas en el afinado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ywooo/carplate-ocr
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Repositorio RT-DETR (referencia de la arquitectura): https://github.com/lyuwenyu/RT-DETR
- PaddleOCR (componente de reconocimiento): https://github.com/PaddlePaddle/PaddleOCR
