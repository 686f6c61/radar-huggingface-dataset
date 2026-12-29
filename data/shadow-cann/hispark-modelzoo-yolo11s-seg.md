# shadow-cann/hispark-modelzoo-yolo11s-seg

## Resumen

El repositorio `shadow-cann/hispark-modelzoo-yolo11s-seg` contiene una version compilada de YOLO11s-seg, el modelo de segmentacion de instancias de la familia YOLO11 de Ultralytics, preparada especificamente para aceleradores NPU de HiSilicon (Hispark). El modelo resuelve la tarea de segmentacion de instancias: detecta cada objeto de una imagen y genera su mascara de segmentacion individual, frente a la mera deteccion por caja delimitadora.

El paquete esta orientado a despliegue en placa bajo OpenHarmony y Linux, con artefactos compilados en formato `.om` para los chips Hi3403V100 (en configuraciones SVP_NNN y NNN) y Hi3516CV610. La arquitectura subyacente es YOLO11 en su variante small (`s`) de segmentacion, con una entrada fija de 640x640, 10,123 millones de parametros y 38,183 GFLOPs por inferencia.

Es relevante porque demuestra el flujo de conversion de un modelo de vision de Ultralytics (PyTorch) a un artefacto ejecutable en NPU de bajo consumo para dispositivos de borde. El repositorio es un espejo del portal de desarrolladores de HiSilicon y no incluye pesos en formato abierto como `.pt`, `.onnx` o `.safetensors`, sino unicamente los binarios `.om` compilados. La model card restringe explicitamente el uso a fines de aprendizaje y evaluacion, exigiendo contactar con el autor original para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (detector one-stage con rama de segmentacion de instancias) |
| Parametros totales | 10,123 M (10,123 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen fija 640x640) |
| Tipos de cuantizacion | A16W8, FP16 y A8W8 (segun artefacto compilado) |
| Idiomas soportados | no aplica (vision; metadatos con `zh`) |
| Licencia | no disponible en el repositorio; referencia a la licencia de Ultralytics (AGPL-3.0) y restriccion de uso comercial indicada en la model card |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); no se distribuyen `.pt`, `.onnx` ni `.safetensors` |
| Entrada | Imagen de 640x640 |
| Computo por inferencia | 38,183 GFLOPs |
| Plataformas | OpenHarmony, Linux |
| Hardware objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

YOLO11 es una red convolucional de la familia YOLO (Ultralytics) en su version mas reciente, que mantiene el esquema one-stage con backbone, neck de fusion multi-escala y cabeza de prediccion. En la variante `seg`, la cabeza anade ramas de mascaras de prototipos y coeficientes por instancia para producir mascaras de segmentacion, ademas de las cajas delimitadoras y las clases. La variante `s` (small) equilibra precision y coste computacional; en este repositorio consta de 10,123 M de parametros y 38,183 GFLOPs con resolucion de entrada de 640x640.

No se dispone de informacion detallada en la model card sobre el dataset de entrenamiento, el numero de tokens o imagenes, la composicion de datos ni el uso de tecnicas de alineamiento como RLHF o DPO. Tampoco se documentan innovaciones adicionales de despliegue como decodificacion especulativa o atencion lineal, ya que el paquete se centra en los artefactos `.om` compilados para NPU. Las variantes compiladas cubren cuantizaciones A16W8 (activas 16 bits, pesos 8 bits), FP16 y A8W8 (activas y pesos 8 bits).

## Capacidades

- Deteccion de objetos en imagenes: localizacion por caja delimitadora y clasificacion de clases.
- Segmentacion de instancias: generacion de mascaras por objeto individual, separando cada instancia del resto de la imagen.
- Inferencia en NPU de bajo consumo: ejecuta en Hi3403V100 e Hi3516CV610 mediante modelos compilados `.om`.
- Compatibilidad con OpenHarmony y Linux para despliegue en dispositivos de borde.
- Cuantizacion configurable por variante: FP16, A16W8 y A8W8 para equilibrar precision y velocidad.
- No incluye capacidades de texto, tool calling, agentes, razonamiento multi-paso ni vision-lenguaje; es un modelo puramente de vision por computador.

## Casos de uso

- Inspeccion industrial en linea: ejecutar el modelo sobre la NPU de una placa Hi3403V100 para detectar y segmentar defectos en piezas fabricadas, con cuantizacion A8W8 o A16W8 para reducir consumo y latencia.
- Vigilancia y conteo en dispositivos de borde: procesar flujos de camara en OpenHarmony con Hi3516CV610 para segmentar personas o vehiculos, aprovechando la baja huella del modelo small.
- Robotica y automatizacion: alimentar un pipeline de manipulacion con mascaras de instancia para calcular regiones de agarre o reconocer objetos apilados en la escena.
- Analisis de imagen medica o cientifica en el borde: segmentar regiones de interes en equipos con recursos limitados donde no se quiere depender de la nube.
- Agricultura de precision: segmentar plantas, frutos o malas hierbas en imagenes de camara a bordo de drones o sensores de campo con chips HiSilicon.
- Evaluacion academica y prototipado: usar los `.om` de aprendizaje para comparar cuantizaciones (A8W8 frente a A16W8 frente a FP16) en la misma placa y medir precision y latencia.
- Sistemas de vision para automocion o logistica en placa: segmentar palets, cajas o marcas de calibracion con entrada fija 640x640 en pipelines de inspeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta mAP de deteccion o segmentacion, FPS, latencia ni comparativas frente a otros modelos en las NPU HiSilicon mencionadas.

## Requisitos de hardware

- Acelerador NPU HiSilicon: Hi3403V100 (variantes NNN y SVP_NNN) e Hi3516CV610.
- Memoria: no se especifica VRAM o RAM requerida en la informacion disponible; el tamano de los binarios `.om` en el repositorio es inferior a 0,1 GB.
- GPU consumer: no aplica, los artefactos `.om` estan compilados para NPU HiSilicon, no para CUDA.
- Despliegue: los artefactos son `.om` ejecutables con el runtime de HiSilicon en OpenHarmony y Linux; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no aplicables a este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Confusiones a evitar: el nombre del repositorio contiene "modelzoo", pero no se trata de un LLM.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / tarea | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|---|
| YOLO11s-seg (este repo, HiSilicon) | 10,123 M | 640x640 | Segmentacion de instancias | Restringida por model card; referencia AGPL-3.0 | `.om` compilado para NPU | Espejo del portal Hisilicon; solo aprendizaje/evaluacion |
| YOLO11s-seg (Ultralytics upstream) | 10,1 M aprox. | 640x640 | Segmentacion de instancias | AGPL-3.0 / licencia comercial Enterprise | `.pt` y exportaciones | Fuente original en PyTorch |
| YOLOv8s-seg | no disponible en la info | 640x640 | Segmentacion de instancias | AGPL-3.0 | `.pt`, `onnx`, etc. | Generacion anterior de Ultralytics |

La comparativa se limita a lo documentado: no hay datos de rendimiento comparados en el repositorio, y los modelos alternativos se citan por proximidad funcional y de generacion, sin cifras de benchmark verificadas en la informacion disponible.

## Limitaciones y advertencias

- Licencia: la model card indica que el modelo es solo para aprendizaje y evaluacion; para integrarlo en un producto hay que contactar con el autor original y obtener licencia comercial. Los archivos llevan en el nombre la advertencia de que el uso comercial exige autorizacion.
- Dependencia de la referencia a Ultralytics (AGPL-3.0): cualquier redistribucion debe revisar las obligaciones de esa licencia.
- Solo se distribuyen binarios `.om` compilados: no hay pesos en formato abierto, factores de calibracion ni scripts de conversion documentados en el repositorio.
- Entrada fija 640x640: no se documenta soporte para otras resoluciones ni para redimensionado dinamico en las NPU objetivo.
- Especifico de hardware HiSilicon: inutilizable tal cual en GPU NVIDIA, AMD o CPU sin reconvertir desde un modelo upstream.
- Sin benchmarks publicados: no hay datos de precision de segmentacion ni de latencia en dispositivo, lo que impide validar la calidad de cada cuantizacion.
- Riesgo de alucinacion o falsos positivos propio de deteccion/segmentacion en imagenes con oclusion, baja luz o dominios no vistos; no hay datos sobre dataset de entrenamiento para evaluar cobertura.
- Metadatos de idioma `zh`: la documentacion de la model card esta en chino y no hay version en castellano.
- Repositorio espejo con 0 descargas y 0 likes en el momento de la consulta; sin historial de uso ni issues publicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolo11s-seg
- Portal HiSilicon (tarjeta del modelo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojfvb4d2000
- Repositorio upstream de ejemplo: https://gitcode.com/Hispark/modelzoo/tree/master/samples/samples_GPL/built-in/yolo11s-seg
- Licencia de referencia Ultralytics: https://github.com/ultralytics/ultralytics/blob/master/LICENSE
- Imagen de portada: 1701430507536385_yolo11s-seg.jpg (citada en la model card)
