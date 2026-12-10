# qualcomm/BEVDet

## Resumen

BEVDet es un modelo de visión por computador para conducción autónoma que genera una representación en vista de pájaro (bird's eye view, BEV) a partir de las cámaras montadas en un vehículo. Lo desarrolla Qualcomm, que publica en este repositorio una versión preexportada y optimizada para ejecutarse en dispositivos con aceleradores Qualcomm (Snapdragon y Dragonwing), basada en la implementación original de BEVDet de HuangJunJie2017.

El modelo resuelve el problema de transformar seis imágenes de cámara en una rejilla BEV unificada, que es la representación habitual para tareas de percepción en conducción autónoma (detección de obstáculos, segmentación de carril, planificación). La versión publicada emplea un backbone ResNet-50 (checkpoint bevdet-r50.pth), tiene 44 millones de parámetros y un tamano de checkpoint de 171 MB, con una entrada de 1 x 6 x 3 x 256 x 704.

Es relevante ahora porque Qualcomm distribuye artefactos ya compilados (ONNX, QNN_DLC y TFLITE) que se ejecutan en la NPU de chipsets móviles y de automoción, con tiempos de inferencia del orden de 2 a 26 ms según el chipset. Esto permite desplegar percepción BEV en hardware embebido de bajo consumo, algo que con los checkpoints originales en PyTorch requeriría GPU de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEVDet con backbone ResNet-50 (checkpoint bevdet-r50.pth) |
| Parametros totales | 44M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float y mixed_with_float (artefactos ONNX, QNN_DLC y TFLITE) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

BEVDet es una arquitectura de percepción basada en cámaras que transforma las imágenes de múltiples cámaras en una representación BEV. El checkpoint publicado utiliza un backbone ResNet-50 y procesa una entrada de 1 x 6 x 3 x 256 x 704 (un lote, seis cámaras, tres canales, 256 x 704 píxeles). La implementación de referencia está en el repositorio de HuangJunJie2017 y el artículo asociado es arXiv:2112.11790.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicaron técnicas de ajuste fino adicionales. Qualcomm no documenta en esta model card el proceso de entrenamiento original, sino únicamente el proceso de exportación, compilación y perfilado mediante Qualcomm AI Hub Workbench. La innovación destacable de esta publicación es la cadena de herramientas de despliegue: exportación a ONNX, compilación a QNN_DLC y TFLITE, y ejecución en la NPU de los chipsets Snapdragon y Dragonwing.

## Capacidades

- Generación de una representación en vista de pájaro (BEV) a partir de seis cámaras de un vehículo.
- Percepción para asistencia a la conducción (categoría driver_assistance según la model card).
- Ejecución en NPU de chipsets Qualcomm con latencias de milisegundos.
- Exportación con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente perceptivo.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode).

## Casos de uso

- Asistencia a la conducción en vehículo: el modelo transforma las seis cámaras en una rejilla BEV que alimenta módulos posteriores de detección de obstáculos y planificación de trayectoria, con latencias de 2 a 26 ms en NPU.
- Sistemas ADAS embebidos en automoción: los artefactos QNN_DLC y TFLITE permiten integrar la percepción BEV en plataformas Dragonwing (QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750) sin GPU dedicada.
- Prototipado rápido en móvil: con Snapdragon 8 Elite o 8 Gen 3 se puede validar el pipeline BEV en un teléfono antes de portarlo a la unidad de automoción, con tiempos de 2,5 a 9 ms.
- Investigación en percepción BEV: el checkpoint ResNet-50 de 44M parámetros sirve como línea base reproducible para comparar variantes de backbone o de transformación de vista.
- Ajuste fino con pesos propios: la opción de exportación personalizada permite recompilar el modelo con checkpoints afinados y formas de entrada propias.
- Evaluación comparativa de hardware: la tabla de rendimiento por chipset permite medir el coste de la percepción BEV en distintos SoC antes de decidir la plataforma de producción.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (mAP, NDS ni similares). Sí publica tiempos de inferencia del decodificador por chipset, en precisión float y mixed_with_float, con ejecución en NPU:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | mixed_with_float | 2,486 | 4 - 156 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | mixed_with_float | 2,640 | 3 - 153 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | mixed_with_float | 2,853 | 4 - 157 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | mixed_with_float | 3,812 | 0 - 151 |
| Snapdragon X2 Elite | ONNX | mixed_with_float | 3,720 | 8 - 8 |
| Snapdragon 8 Gen 3 Mobile | ONNX | mixed_with_float | 4,661 | 7 - 201 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 4,426 | 3 - 147 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 5,121 | 3 - 149 |
| Snapdragon X Elite | ONNX | float | 11,946 | 34 - 34 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 22,424 | 0 - 166 |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 25,892 | 4 - 12 |
| Qualcomm QCS8450 | ONNX | float | 22,424 | 0 - 166 |

No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el checkpoint pesa 171 MB y los artefactos compilados se ejecutan en NPU. La memoria pico medida oscila entre 0 y 201 MB según chipset y precisión.
- GPU recomendadas: no requiere GPU; la ejecución objetivo es la NPU de los chipsets Qualcomm listados (Snapdragon 8 Elite, 8 Gen 3, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Cabe en hardware de consumo: sí, en móviles y portátiles con Snapdragon; no está pensado para GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (versión 1.28.0 y 1.30.0 según artefacto), QAIRT 2.51 para QNN_DLC y TFLITE, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput: inferencia del decodificador entre 2,486 ms (8 Elite Extreme Gen 6, mixed_with_float) y 25,892 ms (Dragonwing IQ-8275, float). No se documenta throughput agregado ni latencia del codificador.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos BEV comparables (parámetros, contexto, rendimiento o licencia), por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio repositorio enlaza la implementación original de BEVDet (HuangJunJie2017), que constituye la alternativa directa, pero sin datos de rendimiento comparables en esta ficha.

## Limitaciones y advertencias

- Modelo puramente perceptivo: no genera texto, no razona y no soporta tool calling ni agentes.
- No se publican métricas de precisión (mAP, NDS) en la model card; no se puede evaluar la calidad de la representación BEV solo con los datos de latencia.
- Los tiempos de inferencia corresponden únicamente al decodificador; el coste del codificador y del backbone no se detalla en la tabla.
- Dependencia de hardware Qualcomm: los artefactos QNN_DLC y TFLITE están compilados para NPU Qualcomm y no son portables a otras plataformas sin reexportación.
- La forma de entrada está fijada a 1 x 6 x 3 x 256 x 704; cambiarla requiere recompilar con la librería de AI Hub Models.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los componentes originales de BEVDet y de los pesos preentrenados en los que se basa el checkpoint.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y negativos en la percepción, con implicaciones de seguridad en conducción.
- No se documentan sesgos demográficos ni condiciones de iluminación o meteorología en las que el modelo pueda degradarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/BEVDet
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/bevdet
- Librería Qualcomm AI Hub Models (BEVDet): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/bevdet
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Implementación original de BEVDet: https://github.com/HuangJunJie2017/BEVDet/
- Artículo de referencia: https://arxiv.org/abs/2112.11790
- Web de Qualcomm: https://www.qualcomm.com/
