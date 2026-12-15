# qualcomm/GKT

## Resumen

GKT (Geometry-guided Kernel Transformer) es un modelo de visión por computador desarrollado originalmente por el grupo hustvl y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con chips Snapdragon y Dragonwing. Su tarea consiste en generar una representación de vista de pájaro (birds eye view, BEV) del entorno a partir de las cámaras montadas en un vehículo, lo que lo convierte en una pieza clave para sistemas de percepción en conducción autónoma y asistencia a la conducción.

El repositorio `qualcomm/GKT` no contiene los pesos originales en formato PyTorch, sino artefactos precompilados con Qualcomm AI Hub Workbench (QNN ONNX) listos para ejecutarse en hardware Qualcomm, con versiones en precisión float y en cuantización mixta w8a16. El modelo se distribuye bajo licencia MIT y el repositorio ocupa aproximadamente 0,3 GB.

Su relevancia actual radica en que permite llevar un modelo de percepción BEV a plataformas embebidas de automoción y cómputo en el borde sin necesidad de reentrenar ni reexportar manualmente, siempre que el dispositivo objetivo sea compatible con el runtime QNN de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Geometry-guided Kernel Transformer (transformer con kernel guiado por geometría) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float y w8a16_mixed_fp16 (precompilados QNN ONNX) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PRECOMPILED_QNN_ONNX (artefactos QNN ONNX); implementación de referencia en PyTorch |
| Tamano del repositorio | aproximadamente 0,3 GB |
| Pipeline | other (visión por computador, generación de BEV) |
| Runtime / SDK | QAIRT 2.51 (algunos chipsets 2.50), ONNX Runtime 1.30.0 |

## Arquitectura y entrenamiento

GKT es un transformer de visión diseñado para transformar imágenes de múltiples cámaras en una representación BEV. Su innovación principal es el uso de un kernel guiado por geometría: en lugar de aprender únicamente la atención de forma libre, incorpora la geometría conocida de las cámaras (intrínsecos y extrínsecos) para guiar el muestreo de características, lo que reduce la carga de aprendizaje y mejora la consistencia espacial de la proyección a vista de pájaro. El artículo asociado es arXiv:2206.04584.

Los detalles concretos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO o técnicas de aumento) no están disponibles en la información proporcionada. El repositorio de Qualcomm no incluye la model card original con hiperparámetros de entrenamiento; solo documenta el proceso de exportación y los artefactos precompilados para distintos chipsets.

## Capacidades

- Generación de representación BEV a partir de imágenes de cámaras montadas en vehículo.
- Percepción espacial guiada por geometría de cámara (proyección a vista de pájaro).
- Ejecución optimizada en hardware Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, X Plus, Dragonwing IQ-8275, IQ-9075, QCS8550).
- Soporte de cuantización mixta w8a16 para reducir huella de memoria y latencia en dispositivo.
- Exportación personalizable mediante la librería `qualcomm/ai-hub-models`.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso

- Percepción BEV en vehículos autónomos: el modelo transforma las imágenes de las cámaras del vehículo en una representación cenital unificada que alimenta módulos posteriores de detección, segmentación o planificación de trayectorias.
- Sistemas ADAS embebidos: al estar precompilado para Snapdragon 8 Gen 3, 8 Elite y Dragonwing, puede integrarse directamente en unidades de cómputo de automoción sin reexportar el modelo.
- Robótica móvil en el borde: robots con cámaras y SoC Qualcomm pueden usar GKT para obtener un mapa BEV local del entorno en tiempo real.
- Prototipado rápido en Qualcomm AI Hub: el flujo de descarga y perfilado en dispositivo permite evaluar latencia y precisión antes de comprometerse con un despliegue en producción.
- Investigación en percepción geométrica: el modelo sirve como referencia para estudiar cómo la guía geométrica mejora la proyección BEV frente a transformadores genéricos.
- Sistemas de vigilancia y mapeo con múltiples cámaras: la representación BEV facilita la fusión de vistas y el seguimiento de objetos en un plano común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de Qualcomm no incluye métricas de precisión (mAP, IoU, etc.) ni comparativas numéricas; únicamente remite a la sección de rendimiento de Qualcomm AI Hub para consultar latencias por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,3 GB, por lo que la huella en memoria es reducida y compatible con dispositivos embebidos.
- GPU recomendadas: no aplica GPU de escritorio; el modelo está optimizado para NPU/SoC Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075, QCS8550).
- Cabe en hardware consumer: sí, en dispositivos con los chipsets Qualcomm listados; no está pensado para GPUs NVIDIA/AMD de escritorio.
- Opciones de despliegue: Qualcomm AI Hub Workbench, ONNX Runtime 1.30.0 con QNN Execution Provider, QAIRT 2.50/2.51; la librería `qualcomm/ai-hub-models` permite exportar con configuraciones personalizadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; deben consultarse en la sección de rendimiento de Qualcomm AI Hub.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GKT (qualcomm/GKT) | Transformer BEV guiado por geometría | no disponible | no aplica | MIT | Precompilado QNN ONNX para Qualcomm |
| BEVFormer | Transformer BEV | no disponible | no aplica | MIT (repositorio original) | Pesos PyTorch en repositorios de investigación |
| Lift-Splat-Shoot | Pipeline BEV clásico | no disponible | no aplica | MIT (repositorio original) | Implementaciones de investigación |

La comparativa se limita a familias de modelos BEV de percepción; no se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa. GKT se diferencia por su empaquetado específico para hardware Qualcomm y por la guía geométrica en el kernel de atención.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de percepción, puede heredar sesgos de los datasets de conducción utilizados en su entrenamiento original.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la proyección BEV puede producir artefactos en zonas ocluidas o con geometría de cámara mal calibrada.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; deben respetarse las licencias de los artefactos QNN y del runtime Qualcomm.
- Caveats para producción: los artefactos están ligados a versiones concretas de QAIRT y ONNX Runtime y a chipsets específicos; cambiar de dispositivo o de versión de SDK puede requerir reexportar. La precisión float y w8a16 puede degradar la calidad de la BEV frente al modelo original en PyTorch, por lo que conviene validar métricas en el dispositivo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/GKT
- Implementación original: https://github.com/hustvl/GKT/
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/gkt
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Artículo arXiv: https://arxiv.org/abs/2206.04584
- Demo visual: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/gkt/web-assets/model_demo.png
