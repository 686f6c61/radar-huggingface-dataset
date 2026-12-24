# qualcomm/AG-Pose

## Resumen

AG-Pose es un modelo de estimacion de pose de objetos 6D a nivel de categoria que predice rotacion, traslacion y tamano a partir de entrada RGB-D. Lo publica Qualcomm en su repositorio de modelos optimizados para dispositivos Qualcomm (Qualcomm AI Hub Models) y la implementacion original procede del repositorio de Leeiieeo en GitHub. El modelo combina DINOv2-S (ViT-S/14) como backbone RGB con PointNet++ para procesar la nube de puntos 3D.

La relevancia de esta ficha radica en que no es un checkpoint de entrenamiento al uso, sino un paquete de exportacion listo para desplegar en NPU de chipsets Snapdragon y Dragonwing, con activos ONNX y QNN_DLC en precision float y metricas de latencia medidas por chipset. El modelo tiene 30,4 M de parametros, un checkpoint de unos 116 MB en float y una resolucion de entrada de 1 x 3 x 224 x 224.

Soporta seis categorias de objeto (botella, cuenco, camara, lata, portatil y taza) e incorpora un Instance-Adaptive Keypoint Detector (IAKD) y un Geometric-Aware Feature Aggregator (GAFA) para mejorar la robustez de la estimacion de pose entre categorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: DINOv2-S (ViT-S/14) como backbone RGB + PointNet++ para nube de puntos 3D, con IAKD y GAFA |
| Parametros totales | 30,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Float (activos ONNX y QNN_DLC en precision float); no se documentan otras precisiones |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint epoch_30.pt), ONNX float, QNN_DLC float |
| Resolucion de entrada | 1 x 3 x 224 x 224 |
| Tarea (pipeline) | keypoint-detection / estimacion de pose 6D |
| Categorias soportadas | bottle, bowl, camera, can, laptop, mug |
| Tamano del checkpoint | ~116 MB (float) |

## Arquitectura y entrenamiento

AG-Pose es un modelo de estimacion de pose 6D a nivel de categoria con una arquitectura hibrida 2D/3D. La rama RGB utiliza DINOv2-S, un Vision Transformer de 14x14 de patch (ViT-S/14), mientras que la rama 3D emplea PointNet++ para procesar la nube de puntos procedente de la entrada de profundidad. Sobre esas representaciones actuan dos modulos propios: un Instance-Adaptive Keypoint Detector (IAKD) y un Geometric-Aware Feature Aggregator (GAFA), destinados a hacer la estimacion robusta cuando el objeto pertenece a una categoria pero no es la instancia exacta vista en entrenamiento.

El paquete distribuido por Qualcomm no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF/DPO. Tampoco se detallan innovaciones de decodificacion especulativa ni tecnicas de atencion lineal. El checkpoint citado es epoch_30.pt y la implementacion de referencia se encuentra en el repositorio publico AG-Pose de GitHub.

## Capacidades

- Estimacion de pose 6D a nivel de categoria sobre entrada RGB-D: predice rotacion, traslacion y tamano del objeto.
- Deteccion de keypoints mediante el modulo IAKD, adaptativa a la instancia concreta.
- Agregacion de caracteristicas geometricas mediante GAFA para robustez entre categorias.
- Procesamiento conjunto de imagen RGB (DINOv2-S) y nube de puntos 3D (PointNet++).
- Cobertura de 6 categorias de objeto: botella, cuenco, camara, lata, portatil y taza.
- Exportacion optimizada para NPU de Qualcomm en ONNX y QNN_DLC (float), con compilacion y perfilado mediante Qualcomm AI Hub Workbench.
- Exportacion con configuraciones personalizadas (pesos afinados, formas de entrada, dispositivo y runtime) desde la libreria qai_hub_models.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento.

## Casos de uso

- Robotica de manipulacion: el modelo entrega la pose 6D de objetos cotidianos (botella, taza, lata) para que un brazo robotico planifique agarre y colocacion; la salida de rotacion, traslacion y tamano es directamente utilizable por el modulo de control.
- Realidad aumentada en movil: superposicion de elementos virtuales alineados con el objeto real, ejecutada en la NPU del Snapdragon con latencias de backbone de 52-96 ms segun chipset.
- Automatizacion de almacen y logistica: estimacion de la pose de productos en cinta o estanteria para sistemas de recogida ("pick and place") con camaras RGB-D.
- Vision para automocion y cabina: el chipset Qualcomm SA8295P aparece en la tabla de rendimiento, lo que permite integrar estimacion de pose de objetos en sistemas embebidos de vehiculo.
- Control de calidad industrial: verificacion de orientacion de piezas (por ejemplo latas o botellas) en linea de produccion, con el modelo consolidado en NPU de dispositivos Dragonwing.
- Prototipado en Qualcomm AI Hub: uso del Workbench para compilar, perfilar y comparar latencia y memoria pico por chipset antes de decidir el hardware objetivo.
- Investigacion en pose a nivel de categoria: replicar y extender el modelo con pesos afinados y formas de entrada propias mediante la libreria qai_hub_models.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (por ejemplo ADD/ADD-S) en la informacion disponible. Si se disponen de medidas de latencia y memoria pico por chipset, ejecutando el modulo backbone en ONNX float sobre NPU:

| Chipset | Runtime | Precision | Latencia backbone (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 51,933 | 0 - 346 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 52,73 | 0 - 369 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 53,004 | 1 - 346 |
| Snapdragon X2 Elite | ONNX | float | 58,952 | 2 - 2 |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 85,512 | 1 - 5 |
| Qualcomm Dragonwing QCS8550 (Proxy) | ONNX | float | 89,904 | 1 - 4 |
| Snapdragon X Elite | ONNX | float | 91,449 | 63 - 63 |
| Qualcomm Dragonwing IQ-9075 | ONNX | float | 92,659 | 0 - 4 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 92,749 | 2 - 455 |
| Qualcomm Dragonwing IQ-8275 | QNN_DLC | float | 87,453 | 0 - 3 |
| Qualcomm SA8295P | QNN_DLC | float | 102,536 | 0 - 391 |

En QNN_DLC float los tiempos de backbone se situan entre 52,544 ms (Snapdragon 8 Elite Extreme Gen 6 Mobile) y 102,536 ms (SA8295P). La cabeza de rotacion (rotation_head) presenta latencias muy inferiores, de aproximadamente 0,13 a 0,22 ms en los chipsets listados en ONNX float. La tabla completa por chipset y modulo esta en la seccion de rendimiento de la model card.

## Requisitos de hardware

- Despliegue principal en NPU de chipsets Qualcomm: Snapdragon 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, SA8295P, y Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450.
- Huella de memoria: checkpoint float de ~116 MB y memoria pico observada por modulo de entre 0 MB y 510 MB segun chipset y runtime.
- GPU de escritorio: no se documentan requisitos de VRAM ni GPU recomendadas (A100, H100, RTX 4090) en la informacion disponible; el paquete esta orientado a NPU Qualcomm, aunque los activos ONNX pueden ejecutarse con ONNX Runtime.
- Cabe en dispositivo movil y embebido gracias al tamano de 30,4 M de parametros y a la exportacion ONNX/QNN_DLC.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), Qualcomm AI Hub Workbench y la libreria qai_hub_models para exportacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: 51,9-102,5 ms para el backbone segun chipset; 0,13-0,22 ms para la cabeza de rotacion en los datos publicados. El throughput no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Categorias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AG-Pose (Qualcomm) | 30,4 M | RGB-D 224x224 | 6 | MIT | Pesos ONNX/QNN_DLC y PyTorch |
| Alternativas de pose 6D a nivel de categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de modelos comparables en la informacion disponible; la model card no incluye tabla comparativa con otros metodos de estimacion de pose 6D.

## Limitaciones y advertencias

- Cobertura limitada a 6 categorias (botella, cuenco, camara, lata, portatil y taza); no hay evidencia de generalizacion a otras categorias en la informacion disponible.
- Requiere entrada RGB-D; sin canal de profundidad no se puede construir la nube de puntos que alimenta a PointNet++. La calidad de la estimacion dependera de la precision del sensor de profundidad.
- No se publican metricas de precision (ADD/ADD-S, error de rotacion o traslacion) en esta ficha; la unica evidencia de rendimiento son latencias y memoria en NPU Qualcomm.
- Las latencias reportadas corresponden al modulo backbone y, en el caso de la cabeza de rotacion, a un unico modulo; no representan el tiempo total de extremo a extremo del pipeline de pose.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los componentes subyacentes (DINOv2-S y PointNet++) si se redistribuye el modelo.
- Los activos exportados estan validados con versiones concretas de SDK (QAIRT 2.51, ONNX Runtime 1.30.0); el uso con otras versiones no esta garantizado.
- No es un modelo de lenguaje ni multimodal generativo; no ofrece capacidades de texto, tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de estimaciones de pose erroneas en objetos ocluidos o con iluminacion adversa, sin cuantificacion disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/AG-Pose
- Qualcomm AI Hub, pagina del modelo: https://aihub.qualcomm.com/models/agpose
- Repositorio de la libreria qai_hub_models (AG-Pose): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/agpose
- Implementacion original de AG-Pose: https://github.com/Leeiieeo/AG-Pose
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/agpose/releases/v0.70.0/agpose-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/agpose/releases/v0.70.0/agpose-qnn_dlc-float.zip
- Articulo referenciado en las etiquetas (arXiv 2403.19527): https://arxiv.org/abs/2403.19527
