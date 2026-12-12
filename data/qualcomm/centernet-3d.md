# qualcomm/CenterNet-3D

## Resumen

CenterNet-3D es un modelo de visión por computador desarrollado originalmente por Xingyi Zhou y colaboradores (paper arXiv:1904.07850) y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con aceleradores Hexagon y GPUs Adreno. A diferencia de los modelos de lenguaje, no genera texto: su cometido es producir una representación en vista de pájaro (birds eye view) a partir de las cámaras montadas en un vehículo, estimando la posición y orientación de objetos en el espacio tridimensional. Es, por tanto, un componente típico de pipelines de percepción para conducción autónoma y asistencia a la conducción (ADAS).

El repositorio de Qualcomm no contiene los pesos originales en formato de entrenamiento, sino artefactos precompilados y preexportados (QNN ONNX y QNN Context Binary) con cuantización mixta w8a16, listos para ejecutarse en chipsets Snapdragon de las familias 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X Plus, X2 Elite y en los SoC Dragonwing IQ-8275, IQ-9075 y QCS8550. La relevancia actual radica en que permite ejecutar un detector 3D en el propio dispositivo (edge), sin depender de la nube, con el consiguiente ahorro de latencia, ancho de banda y privacidad.

La licencia es MIT y el tamaño del repositorio es de aproximadamente 2,2 GB, correspondiente a los distintos artefactos compilados por chipset. No se trata de un modelo generativo ni conversacional: no dispone de ventana de contexto, no soporta tool calling ni razonamiento multi-paso, y su ámbito de aplicación está acotado a la percepción visual 3D en entornos de automoción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet (detector de objetos basado en puntos clave, sin anchors), extendido a estimación 3D para vista de pájaro |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | w8a16_mixed_fp16 (pesos a 8 bits, activaciones mixtas a 16 bits) |
| Idiomas soportados | no aplica (modelo de visión; no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | QNN ONNX precompilado y QNN Context Binary; exportación adicional vía Qualcomm AI Hub Models |
| Tamano del repositorio | ~2,2 GB |
| Runtime | QAIRT 2.50 / 2.51, ONNX Runtime 1.30.0 |
| Chipsets soportados | Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, 8 Elite Extreme Gen 6, X Elite, X Plus 8-Core, X2 Elite; Dragonwing IQ-8275, IQ-9075, QCS8550 (proxy) |
| Pipeline | other (visión por computador, no generativa) |

## Arquitectura y entrenamiento

CenterNet-3D sigue la estela del detector CenterNet original, que modela los objetos como puntos clave (centros) en un mapa de calor y regresiona a partir de ellos las dimensiones del bounding box. La extensión 3D añade cabezas de regresión para profundidad, dimensiones físicas del objeto y ángulo de orientación (yaw), de modo que la salida permite reconstruir la posición tridimensional de cada objeto detectado en el espacio viario y proyectarla en una vista de pájaro. La arquitectura es un transformer no; se trata de una red convolucional con backbone de extracción de características y cabezas de predicción densas, típica de la familia de detectores de una sola etapa.

Qualcomm no publica en esta model card el número de parámetros, el volumen de tokens de entrenamiento ni la composición exacta del dataset, ya que el modelo se distribuye como artefacto de despliegue y no como checkpoint de investigación. La innovación técnica destacable no reside en el entrenamiento, sino en el proceso de despliegue: compilación con Qualcomm AI Hub Workbench, cuantización mixta w8a16 para reducir el coste computacional y de memoria, y generación de binarios específicos por chipset que aprovechan los aceleradores Hexagon y la GPU Adreno. Se ofrecen dos formatos de artefacto: QNN ONNX (portable entre runtimes con ONNX Runtime) y QNN Context Binary (binario precompilado de menor sobrecarga en tiempo de ejecución).

## Capacidades

- Detección de objetos 3D en escenas viarias a partir de cámaras montadas en vehículo.
- Estimación de posición tridimensional, dimensiones físicas y orientación (yaw) de cada objeto.
- Generación de representación en vista de pájaro (birds eye view) del entorno.
- Inferencia en el dispositivo (edge) sobre aceleradores Qualcomm Hexagon y GPU Adreno.
- Ejecución con cuantización w8a16_mixed_fp16 para reducir huella de memoria y latencia.
- Soporte de exportación con configuraciones personalizadas mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Percepción ADAS en vehículo: el modelo se ejecuta en el SoC del vehículo para detectar y localizar obstáculos en 3D, alimentando sistemas de aviso de colisión o frenada autónoma de emergencia sin enviar vídeo a la nube.
- Aparcamiento automático: la vista de pájaro generada permite al sistema estimar la posición relativa de otros vehículos y bordillos, planificando la trayectoria de estacionamiento en el propio vehículo.
- Robots móviles y AGV industriales: integrado en plataformas con Snapdragon o Dragonwing, proporciona percepción 3D de bajo consumo para navegación en almacenes.
- Drones y vehículos no tripulados: al ejecutarse en chipsets de bajo consumo (QCS8550, IQ-8275), permite percepción 3D a bordo con autonomía energética limitada.
- Prototipado rápido de pipelines de percepción: los artefactos preexportados y la librería AI Hub Models permiten validar un detector 3D en hardware real en cuestión de minutos, sin entrenar ni exportar manualmente.
- Evaluación comparativa de hardware: los binarios por chipset permiten medir latencia y throughput de un mismo modelo en distintas generaciones de Snapdragon, útil para selección de plataforma en diseño de producto.
- Sistemas de grabación y análisis de flotas: procesamiento a bordo de vídeo de cámaras para extraer trayectorias 3D de objetos, reduciendo el ancho de banda necesario para telemetría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una sección de "performance summary" y a Qualcomm AI Hub Workbench para consultar métricas de latencia y throughput por dispositivo, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- El modelo está diseñado para ejecutarse en aceleradores Qualcomm integrados, no en GPU de escritorio convencionales.
- Chipsets móviles soportados: Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, 8 Elite Extreme Gen 6.
- Chipsets de portátil/PC: Snapdragon X Elite, X Plus 8-Core, X2 Elite.
- Chipsets industriales/IoT: Dragonwing IQ-8275, IQ-9075 y QCS8550 (proxy).
- VRAM estimada: no disponible; el modelo se ejecuta sobre memoria unificada del SoC, no sobre VRAM dedicada.
- No cabe en GPU consumer tipo RTX 4090 mediante los artefactos publicados; para uso en GPU convencional habría que exportar el modelo desde el repositorio original de CenterNet-3D.
- Opciones de despliegue: QNN ONNX Runtime 1.30.0, QNN Context Binary con QAIRT 2.50/2.51, y exportación personalizada vía Qualcomm AI Hub Models.
- Latencia y throughput: no disponibles en la información proporcionada; deben consultarse en Qualcomm AI Hub Workbench por chipset.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| CenterNet-3D (Qualcomm) | Detector 3D en vista de pájaro | no disponible | no aplica | MIT | Edge Qualcomm (QNN) |
| CenterNet original (Xingyi Zhou) | Detector 2D/3D | no disponible | no aplica | MIT (repo original) | GPU convencional (PyTorch) |
| Modelos de percepción 3D tipo BEVFormer | Detector BEV basado en transformer | no disponible | no aplica | no disponible | GPU (CUDA) |
| Detectors 3D tipo PointPillars | Detector 3D sobre nube de puntos LiDAR | no disponible | no aplica | no disponible | GPU (CUDA) |

La comparación con alternativas es limitada porque la información proporcionada no incluye métricas de precisión ni latencia de los modelos competidores. La diferencia principal de esta ficha frente a otras alternativas es su orientación explícita al despliegue en hardware Qualcomm con artefactos precompilados, algo que no ofrecen los repositorios de investigación originales.

## Limitaciones y advertencias

- Modelo puramente perceptivo: no genera texto, no razona y no mantiene conversaciones; no debe evaluarse con métricas de LLM.
- Dependencia de hardware Qualcomm: los artefactos publicados solo se ejecutan en chipsets Snapdragon y Dragonwing; no hay binarios para GPU NVIDIA o AMD.
- Sesgos del dataset de entrenamiento original: al no documentarse la composición del dataset en esta model card, no es posible evaluar sesgos demográficos, geográficos o de condiciones de iluminación.
- Riesgo de fallo en condiciones adversas: como todo detector basado en cámara, puede degradarse con lluvia, nieve, deslumbramiento o escenas nocturnas; no se documentan métricas de robustez.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las licencias de las dependencias (QAIRT, ONNX Runtime) y del modelo original de CenterNet.
- Ausencia de métricas publicadas: no se ofrecen cifras de precisión (mAP 3D), latencia ni consumo energético en la información disponible, lo que dificulta una evaluación cuantitativa previa al despliegue.
- Requiere registro en Qualcomm AI Hub Workbench para reproducir la compilación y el perfilado, lo que añade una dependencia de cuenta corporativa.
- No apto para uso crítico de seguridad sin validación adicional: un sistema ADAS basado en este modelo debe someterse a certificación funcional independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/CenterNet-3D
- Repositorio original de CenterNet-3D: https://github.com/xingyizhou/CenterNet
- Paper de referencia (arXiv:1904.07850): https://arxiv.org/abs/1904.07850
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/centernet_3d
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
- Página corporativa de Qualcomm: https://www.qualcomm.com/
- Catálogo de productos y plataformas Qualcomm: https://www.qualcomm.com/products
