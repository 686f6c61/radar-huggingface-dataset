# qualcomm/GKT

## Resumen
GKT (Geometry-guided Kernel Transformer) es un modelo de visión por computador desarrollado originalmente por el grupo hustvl y empaquetado por Qualcomm para su despliegue en dispositivos con chips Snapdragon y Dragonwing. Su tarea es generar una representación en vista de pájaro (bird's eye view, BEV) a partir de las cámaras montadas en un vehículo, un paso clave en sistemas de percepción para conducción autónoma y asistencia a la conducción.

Este repositorio de Qualcomm no contiene los pesos de entrenamiento originales en formato estándar, sino artefactos preexportados y precompilados para el runtime QNN de Qualcomm (formato ONNX precompilado), listos para ejecutarse en NPU de dispositivos móviles y de borde. La precisión disponible es float y w8a16_mixed_fp16, y el tamaño total del repositorio es de 0,3 GB.

Su relevancia radica en que permite ejecutar un modelo de percepción BEV en hardware de bajo consumo energético (móvil, automoción embebida y PC con Snapdragon X), algo poco habitual en modelos de esta categoría, que suelen requerir GPU de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer guiado por geometría (Geometry-guided Kernel Transformer) para proyección a vista de pájaro (BEV) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float y w8a16_mixed_fp16 (artefactos precompilados QNN) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX precompilado para QNN (PRECOMPILED_QNN_ONNX); librería PyTorch para exportación |

## Arquitectura y entrenamiento
GKT es un transformer diseñado específicamente para la tarea de transformar características extraídas de múltiples cámaras en una representación BEV coherente. La innovación principal del trabajo original (arXiv:2206.04584) es el uso de kernels guiados por geometría: en lugar de aprender implícitamente la proyección perspectiva a BEV, el modelo incorpora la geometría de la cámara en el mecanismo de atención, lo que reduce la ambigüedad de la proyección y mejora la precisión de la representación resultante.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset (habitualmente nuScenes en este tipo de modelos, aunque no se confirma aquí), ni si se emplearon técnicas de ajuste fino o RLHF. El repositorio de Qualcomm se limita a los artefactos de exportación y compilación para el runtime QNN (QAIRT 2.51, ONNX Runtime 1.30.0), sin documentar el proceso de entrenamiento.

## Capacidades
- Generación de representación en vista de pájaro (BEV) a partir de entradas de múltiples cámaras de vehículo.
- Percepción espacial para conducción autónoma y sistemas ADAS.
- Ejecución optimizada en NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, X Plus, Dragonwing IQ-8275, IQ-9075, QCS8550).
- Soporte de dos precisiones: float y w8a16_mixed_fp16.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso
- Percepción BEV en vehículos autónomos: el modelo transforma las imágenes de las cámaras del vehículo en una representación unificada del entorno vista desde arriba, adecuada para planificación de trayectorias y detección de obstáculos.
- Sistemas ADAS embebidos en automoción: al ejecutarse en NPU Qualcomm con precisión w8a16, permite integrar percepción BEV en unidades de control con presupuesto térmico y energético reducido.
- Prototipado en PC con Snapdragon X: los artefactos para Snapdragon X Elite y X2 Elite permiten desarrollar y validar pipelines de percepción en portátiles con NPU, sin GPU dedicada.
- Investigación en percepción multi-cámara: el modelo sirve como referencia reproducible para comparar métodos de proyección BEV guiada por geometría frente a enfoques aprendidos.
- Robótica móvil y vehículos de interior: la representación BEV es útil para robots con múltiples cámaras que necesitan un mapa egocéntrico del entorno.
- Evaluación de rendimiento en dispositivos Qualcomm: el repositorio incluye artefactos compilados para múltiples chipsets, lo que facilita benchmarks comparativos de latencia y precisión entre plataformas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "performance summary" en el repositorio de Qualcomm AI Hub Models, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,3 GB, lo que sugiere un modelo compacto apto para NPU móvil.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075, QCS8550).
- Cabe en dispositivos consumer: sí, en móviles y portátiles con los chipsets Snapdragon/Dragonwing listados.
- Opciones de despliegue: runtime QNN de Qualcomm (QAIRT 2.51) con ONNX Runtime 1.30.0; exportación personalizada mediante la librería Qualcomm AI Hub Models (v0.70.0).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| GKT (Qualcomm) | Transformer BEV guiado por geometría | Multi-cámara | MIT | Artefactos QNN precompilados |
| BEVFormer | Transformer BEV | Multi-cámara | No disponible en la información | Repositorio público de investigación |
| Lift-Splat-Shoot | Pipeline BEV clásico | Multi-cámara | No disponible en la información | Repositorio público de investigación |
| BEVDet | Transformer BEV | Multi-cámara | No disponible en la información | Repositorio público de investigación |

La comparativa se limita a alternativas conocidas de la categoría BEV; no se dispone de datos de parámetros, contexto ni rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- El repositorio no incluye los pesos de entrenamiento originales en formato estándar (safetensors/PyTorch), sino artefactos precompilados para QNN, lo que limita su uso fuera del ecosistema Qualcomm.
- No se documentan sesgos, composición del dataset ni riesgos de alucinación (no aplica en sentido estricto al ser un modelo de visión, pero sí existe riesgo de predicciones erróneas en condiciones de iluminación o clima adversos, no cuantificado aquí).
- La licencia MIT permite uso comercial, pero los artefactos precompilados dependen de QAIRT 2.51 y ONNX Runtime 1.30.0, lo que introduce dependencias de versión.
- No se proporcionan métricas de precisión ni latencia en la información disponible, por lo que no es posible evaluar su rendimiento real en producción sin ejecutar los benchmarks en el dispositivo objetivo.
- El modelo está orientado exclusivamente a la tarea BEV; no es un modelo de propósito general.

## Enlaces
- Hugging Face: https://huggingface.co/qualcomm/GKT
- Repositorio original de GKT: https://github.com/hustvl/GKT/
- Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/gkt
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper (arXiv): https://arxiv.org/abs/2206.04584
- Web de Qualcomm: https://www.qualcomm.com/
