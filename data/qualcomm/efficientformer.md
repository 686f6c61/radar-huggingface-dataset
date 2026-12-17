# qualcomm/EfficientFormer

## Resumen

EfficientFormer es un modelo de clasificación de imágenes basado en vision transformer, desarrollado originalmente por Snap Research y redistribuido por Qualcomm como parte de su catálogo Qualcomm AI Hub Models. El modelo clasifica imágenes del conjunto ImageNet con una resolución de entrada de 224x224 y se distribuye como checkpoint `efficientformer_l1_300d` con 12,3 millones de parámetros.

El interés de esta ficha radica en que no es un lanzamiento de pesos original, sino un paquete de artefactos pre-exportados y optimizados para dispositivos Qualcomm (Snapdragon y Dragonwing), compilados con QAIRT 2.51. Incluye variantes en ONNX, QNN_DLC y TFLITE, en precisión float y cuantización w8a16, con tiempos de inferencia medidos en NPU que van de 0,458 ms a 4,979 ms según el chipset.

Es relevante porque ilustra el flujo de despliegue en el borde (edge) de modelos de visión: un modelo de 46,9 MB en float que se reduce a 12,2 MB con w8a16 y que ejecuta clasificación en menos de un milisegundo en NPU de gama alta. No es un modelo de propósito general ni un LLM; es un componente de visión para pipelines embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (EfficientFormer, variante L1) |
| Parametros totales | 12,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 224x224 |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (tambien checkpoint PyTorch `efficientformer_l1_300d`) |

## Arquitectura y entrenamiento

EfficientFormer es una familia de vision transformers disenada para reducir el coste computacional en dispositivos moviles. La implementacion de referencia procede del repositorio de Snap Research (`snap-research/EfficientFormer`), y la variante incluida en este repositorio es `efficientformer_l1_300d`, con 12,3 M de parametros y una entrada fija de 224x224 píxeles. El modelo se entrena para clasificacion de imagenes sobre ImageNet.

Qualcomm no publica en esta ficha el numero de tokens de vision ni la composicion del dataset de entrenamiento, ni si hubo etapas de ajuste fino adicional. La innovacion relevante de este repositorio no esta en el entrenamiento, sino en el pipeline de exportacion: los pesos se compilan con Qualcomm AI Hub Workbench y QAIRT 2.51 para ejecutarse en NPU, con soporte de cuantizacion w8a16 y de formas de entrada personalizadas mediante la libreria `ai-hub-models`.

## Capacidades

- Clasificacion de imagenes de ImageNet a 224x224 con un checkpoint de 12,3 M de parametros.
- Inferencia en NPU de chipsets Qualcomm Snapdragon y Dragonwing, con tiempos medidos entre 0,458 ms y 4,979 ms según el dispositivo y la precision.
- Ejecucion en precision float y en cuantizacion w8a16, esta ultima con un tamano de modelo de 12,2 MB frente a 46,9 MB en float.
- Exportacion a ONNX, QNN_DLC y TFLITE, con compatibilidad declarada con QAIRT 2.51 y ONNX Runtime 1.30.0.
- Soporte de exportacion con pesos personalizados (checkpoints ajustados), formas de entrada personalizadas y configuraciones de dispositivo y runtime a medida.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni modos de vision generativa.

## Casos de uso

- Clasificacion de imagenes en tiempo real en movil: con 0,458 ms por inferencia en w8a16 sobre Snapdragon 8 Elite Gen 5 for Galaxy, el modelo puede procesar fotogramas de camara a 60 fps o mas sin saturar la NPU.
- Preetiquetado en pipelines de datos: usar el modelo en lote sobre ONNX Runtime para asignar clases ImageNet preliminares a grandes colecciones de imagenes antes de una revision humana.
- Filtrado en el dispositivo de galerias fotograficas: clasificar imagenes localmente para agrupar o descartar contenido sin enviar datos a la nube, aprovechando el tamano de 12,2 MB en w8a16.
- Clasificacion en wearables y dispositivos IoT: los chipsets Dragonwing (QCS6490, QCS8550, IQ-8275) ejecutan el modelo en 1,088-2,968 ms con w8a16, lo que permite integrarlo en dispositivos con presupuesto de memoria de decenas de MB.
- Vision en robots y drones: la combinacion de baja latencia (0,5-1,5 ms en NPU) y bajo consumo permite clasificacion de escena en bucles de control donde no cabe un modelo mayor.
- Punto de partida para ajuste fino en dominios especificos: la opcion de exportar con pesos personalizados permite reentrenar el checkpoint L1 sobre un dataset propio y volver a compilarlo para NPU con la libreria `ai-hub-models`.
- Evaluacion comparativa de runtimes: los artefactos ONNX, QNN_DLC y TFLITE del mismo modelo permiten medir diferencias de latencia y memoria entre runtimes en un chipset concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1/top-5 en ImageNet) en la informacion disponible. La model card solo aporta metricas de rendimiento de inferencia por dispositivo:

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,599 | 1 - 45 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,51 | 1 - 44 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,574 | 0 - 46 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 0,642 | 0 - 49 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,551 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 1,209 | 25 - 25 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,831 | 0 - 81 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 4,979 | 1 - 83 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 1,434 | 1 - 5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 1,158 | 0 - 29 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 1,446 | 1 - 4 | NPU |
| Dragonwing Q-8750 | ONNX | float | 0,642 | 0 - 49 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 0,458 | 0 - 68 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a16 | 0,534 | 0 - 63 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 0,477 | 1 - 1 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 1,262 | 12 - 12 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 0,825 | 0 - 87 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 1,503 | 0 - 92 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 2,968 | 0 - 4 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 1,088 | 0 - 5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 1,213 | 0 - 16 | NPU |
| Dragonwing IQ-9075 | ONNX | w8a16 | 1,285 | 0 - 4 | NPU |

## Requisitos de hardware

- VRAM o memoria de trabajo: 46,9 MB para el modelo en float y 12,2 MB en w8a16; la memoria pico medida en dispositivo oscila entre 1 MB y 92 MB según chipset y precision.
- GPU recomendadas: no aplica en el sentido habitual; el destino son NPU de Qualcomm. Para ejecucion fuera de NPU, el artefacto ONNX puede correr en CPU o GPU con ONNX Runtime 1.30.0, aunque no se publican metricas para esos casos.
- Cabe en hardware de consumo: si, en cualquier dispositivo con Snapdragon 8 Gen 1 o superior y en los chipsets Dragonwing listados; el modelo es demasiado pequeno para requerir una GPU de escritorio.
- Opciones de despliegue: QAIRT 2.51 con QNN_DLC, ONNX Runtime 1.30.0 con ONNX, y TFLITE; la libreria `ai-hub-models` (v0.69.0) permite compilar y exportar con configuraciones propias. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: 0,458-4,979 ms por inferencia en float y 0,477-2,968 ms en w8a16 según el chipset; no se publica throughput agregado ni latencia en CPU/GPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de precision que permitan comparar rendimiento con alternativas. A nivel de especificaciones, la comparacion cualitativa es la siguiente:

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientFormer L1 (este repo) | 12,3 M | 224x224 | Apache 2.0 | ONNX, QNN_DLC, TFLITE, PyTorch |
| EfficientFormer (Snap Research, implementacion original) | no disponible en esta ficha | 224x224 | no disponible en esta ficha | repositorio GitHub |
| MobileNetV2 | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion de imagenes de ImageNet; no genera texto, no razona y no soporta tool calling ni agentes.
- No se publican metricas de precision (top-1/top-5) en esta ficha, por lo que no se puede evaluar su calidad predictiva a partir de la informacion disponible.
- La entrada esta fijada a 224x224 en la configuracion por defecto; otras resoluciones requieren reexportar con formas personalizadas.
- Las metricas de latencia y memoria corresponden exclusivamente a NPU de chipsets Qualcomm; el comportamiento en CPU, GPU o hardware de otros fabricantes no esta documentado.
- El riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si el riesgo de clasificaciones erroneas en clases fuera de la distribucion de ImageNet.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de Snap Research y la redistribucion de Qualcomm anade dependencias de QAIRT y del ecosistema AI Hub que conviene revisar antes de produccion.
- El repositorio tiene un tamano de 1,3 GB, muy superior al peso del modelo, debido a los multiples artefactos exportados; conviene descargar solo la variante necesaria.
- No se documentan sesgos conocidos ni cobertura de idiomas, al no ser un modelo linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientFormer
- Qualcomm AI Hub, ficha del modelo: https://aihub.qualcomm.com/models/efficientformer
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (v0.69.0): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/efficientformer
- Implementacion original de EfficientFormer (Snap Research): https://github.com/snap-research/EfficientFormer
- Paper (arXiv:2212.08059): https://arxiv.org/abs/2212.08059
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.69.0/efficientformer-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.69.0/efficientformer-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.69.0/efficientformer-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.69.0/efficientformer-qnn_dlc-w8a16.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.69.0/efficientformer-tflite-float.zip
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Web de Qualcomm: https://www.qualcomm.com/
