# qualcomm/RepViT

## Resumen

RepViT es un backbone CNN puro orientado a vision por computador en dispositivos moviles, desarrollado originalmente por el grupo THU-MIG (Tsinghua University) y distribuido en este repositorio por Qualcomm como paquete optimizado para sus chips (Snapdragon, Dragonwing, QCS y SA). Su tesis principal es incorporar disenos eficientes propios de los Vision Transformers (bloques con atencion estructural reparametrizable en inferencia) dentro de una arquitectura convolucional pura, logrando mas del 80 % de top-1 en ImageNet con 1 ms de latencia en un iPhone 12 segun la model card.

El repositorio de Qualcomm no publica pesos en formato estandar de PyTorch, sino artefactos pre-exportados para los runtimes de Qualcomm (ONNX, QNN_DLC y TFLITE) compilados y perfilados mediante Qualcomm AI Hub Workbench. El modelo ocupa 91 MB en precision float y tiene 22,9 M de parametros, con una entrada fija de 224x224.

Es relevante para desarrolladores que necesiten clasificacion de imagenes de baja latencia en NPU de telefono, portatil ARM o plataformas embebidas de Qualcomm, con la opcion de reexportar pesos personalizados mediante la libreria `qai-hub-models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura (RepViT, bloques reparametrizables inspirados en ViT) |
| Parametros totales | 22,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | float (artefactos ONNX, QNN_DLC y TFLITE en precision float); no se listan variantes cuantizadas |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC (Qualcomm AI Engine Direct), TFLITE; tamano en float 91 MB |

## Arquitectura y entrenamiento

RepViT es una red convolucional pura disenada para movil. Toma prestados de los Vision Transformers el diseno de bloques con atencion estructural y separacion de ramas, y los reparametriza para que en inferencia se fusionen en convoluciones simples. El resultado es un backbone con la eficiencia de una CNN y la capacidad expresiva de un bloque tipo ViT, sin operaciones de atencion cuadratica.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste con RLHF o DPO (no aplica en un clasificador). El checkpoint publicado por Qualcomm esta entrenado con el conjunto ImageNet y exportado desde la implementacion de referencia de THU-MIG, sin modificaciones de arquitectura indicadas. Las unicas innovaciones documentadas en la informacion disponible son el diseno de bloques reparametrizables y la exportacion optimizada para NPU de Qualcomm.

## Capacidades

- Clasificacion de imagenes en 224x224 con etiquetas de ImageNet (1000 clases).
- Backbone de vision: puede usarse como extractor de caracteristicas para tareas descendentes (deteccion, segmentacion, recuperacion), aunque el repositorio no incluye cabezas para esas tareas.
- Inferencia en NPU de Qualcomm con latencias de 1 a 14 ms segun chipset.
- Exportacion con formas de entrada personalizadas y pesos ajustados mediante `qai-hub-models`.
- No soporta generacion de texto, tool calling, agentes, vision-language ni capacidades multilingues (es un clasificador de vision).
- No dispone de modo de razonamiento (sin etiquetas think).

## Casos de uso

- Clasificacion de imagenes en tiempo real en movil: con 1,3-1,8 ms por inferencia en Snapdragon 8 Elite, el modelo puede procesar mas de 500 imagenes por segundo en NPU, suficiente para clasificar fotogramas de camara a 60 fps en tareas de etiquetado de escenas o filtrado automatizado.
- Moderacion de contenido en dispositivo: detectar categorias visuales sensibles antes de subir una imagen a la nube evita enviar datos personales y reduce coste de servidor, gracias a los 91 MB de huella en memoria.
- Clasificador auxiliar en aplicaciones de galeria: agrupar fotos por categoria (comida, mascotas, documentos) en el propio telefono sin conexion, usando el NPU y un consumo de memoria inferior a 192 MB.
- Vision en vehiculos y plataformas embebidas: los chips SA8295P (9,4 ms), SA8650P y SA8775P (4,6 ms) incluyen soporte; el modelo puede hacer clasificacion rapida en sistemas de cabina o ADAS auxiliar.
- Backbone para ajuste fino en tareas de dominio: partir del checkpoint ImageNet y reentrenar con datos propios (por ejemplo, inspeccion industrial) y reexportar con formas personalizadas mediante `qai-hub-models`.
- Clasificacion en dispositivos IoT con Qualcomm Dragonwing (IQ-8275, IQ-9075, IQ-X7181): latencias de 3,3-4,4 ms y rangos de memoria de 1-47 MB permiten clasificacion continua en camaras de bajo consumo conectadas.
- Procesado de lotes en portatiles ARM con Snapdragon X Elite y X2 Elite: 2,0-3,7 ms en QNN_DLC, util para preetiquetado offline de datasets en el propio portatil.

## Benchmarks y rendimiento

La model card afirma mas del 80 % de top-1 en ImageNet, pero no publica una tabla de benchmarks (MMLU, HumanEval, etc. no aplican). Los datos de rendimiento disponibles son de latencia y memoria por chipset y runtime:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,257 | 0-114 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,307 | 0-114 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 1,451 | 0-115 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 1,756 | 0-113 | NPU |
| Snapdragon X2 Elite | ONNX | float | 1,683 | 2-2 | NPU |
| Snapdragon X Elite | ONNX | float | 3,301 | 47-47 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 11,077 | 0-192 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 3,186 | 0-50 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 4,398 | 1-5 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 4,177 | 0-4 | NPU |
| Dragonwing IQ-X7181 | ONNX | float | 3,301 | 47-47 | NPU |
| SA8295P | QNN_DLC | float | 9,385 | 0-104 | NPU |
| SA7255P | QNN_DLC | float | 14,155 | 0-102 | NPU |

No se han publicado resultados de benchmarks comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia en NPU de Qualcomm: es el camino recomendado; los artefactos QNN_DLC y TFLITE estan compilados para QAIRT 2.51.
- Memoria: huella de hasta 115-192 MB en moviles con ONNX; en Snapdragon X2 Elite baja a 2 MB y en Dragonwing IQ-9075 a 4 MB, lo que refleja el peso del runtime mas que del modelo.
- GPU/CPU consumer: el modelo tiene 22,9 M de parametros y 91 MB en float, por lo que cabe sin problemas en cualquier GPU consumer (RTX 3060, 4090) e incluso en CPU; no se publican latencias en esas configuraciones.
- No cabe en microcontroladores: 91 MB excede la memoria de MCU tipicas.
- Despliegue: ONNX Runtime 1.30.0, Qualcomm AI Engine Direct (QAIRT 2.51) y TFLite. No se publican artefactos GGUF, llama.cpp, vLLM, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 1,26 ms en Snapdragon 8 Elite Extreme Gen 6 y 14,16 ms en SA7255P (TFLITE/QNN segun runtime); el throughput se puede inferir pero no se publica explicitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RepViT (Qualcomm) | 22,9 M | 224x224 | Apache 2.0 | ONNX/QNN_DLC/TFLITE pre-exportados | >80 % top-1 ImageNet segun model card; optimizado para NPU Qualcomm |
| MobileNetV3 | no disponible en esta ficha | 224x224 | Apache 2.0 | ampliamente disponible | Referencia clasica de CNN movil; no se dispone de cifras para comparar |
| EfficientFormer / EdgeViT | no disponible en esta ficha | 224x224 | apache-2.0 / otras | no disponible | Alternativas hibridas CNN-ViT; sin datos en la informacion proporcionada |

No se dispone de comparativas numericas publicadas en la informacion proporcionada, por lo que la comparacion se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Es un clasificador de ImageNet: no genera texto, no responde a prompts y no admite razonamiento ni tool calling.
- Sesgos heredados del dataset ImageNet (representacion de clases, sesgos culturales y de genero en etiquetas como personas o oficios); no se documenta analisis de sesgo.
- Riesgo de alucinacion de etiquetas: con softmax sobre 1000 clases, imagenes fuera de distribucion pueden asignarse a clases irrelevantes con alta confianza.
- Resolucion de entrada fija de 224x224 en los artefactos pre-exportados; otras resoluciones requieren reexportar con `qai-hub-models`.
- No hay variantes cuantizadas publicadas en este repositorio (solo float); para INT8/INT16 hay que compilar con la libreria.
- Licencia Apache 2.0 permite uso comercial, pero la implementacion de referencia de THU-MIG debe verificarse por si tuviera terminos adicionales (no se documentan en la informacion disponible).
- Los tiempos de latencia corresponden a un runtime y entorno concretos; no se garantizan en produccion sin medir en el dispositivo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en agosto de 2026, por lo que la comunidad de soporte puede ser escasa.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RepViT
- Implementacion de referencia (THU-MIG): https://github.com/THU-MIG/RepViT
- Qualcomm AI Hub Models (libreria): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/repvit
- Qualcomm AI Hub (modelo RepViT): https://aihub.qualcomm.com/models/repvit
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro Qualcomm: https://myaccount.qualcomm.com/signup
- Paper: https://arxiv.org/abs/2307.09283
- Descargas: ONNX float (https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/repvit/releases/v0.70.0/repvit-onnx-float.zip), QNN_DLC float (https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/repvit/releases/v0.70.0/repvit-qnn_dlc-float.zip), TFLITE float (https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/repvit/releases/v0.70.0/repvit-tflite-float.zip)
- Web Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
