# qualcomm/BEVFormer

## Resumen

BEVFormer es un modelo de percepción para conducción autónoma que construye una representación unificada del entorno en vista de pájaro (bird's-eye view, BEV) a partir de seis cámaras. Esta ficha corresponde a la versión publicada por Qualcomm en Hugging Face, que no es el modelo original de investigación sino una exportación optimizada para ejecutarse en los aceleradores NPU de los chipsets Snapdragon y Dragonwing. El modelo original procede del trabajo académico "BEVFormer: Learning Bird's-Eye-View Representation from Multi-Camera Images via Spatiotemporal Transformers" (arXiv:2203.17270), cuya implementación de referencia mantiene el repositorio fundamentalvision/BEVFormer.

La variante exportada es el checkpoint `bevformer_tiny_deformable_optimized_exp_86_epoch_24.pth`, con 27 millones de parámetros y un tamaño de 120 MB. Recibe un tensor de 6 x 3 x 480 x 800 (seis cámaras, tres canales, 480 x 800 píxeles) y produce la representación BEV y las salidas de detección asociadas. Su relevancia actual radica en que demuestra el despliegue de un transformer espaciotemporal de percepción automovilística sobre NPU móvil con latencias del orden de 0,6 a 2 segundos según el chipset.

Qualcomm publica los artefactos en dos formatos (ONNX en precisión float y QNN_DLC, el formato de contexto de su SDK QAIRT) junto con métricas de inferencia medidas en más de una treintena de combinaciones de chipset y runtime. No se trata, por tanto, de un modelo de lenguaje: no genera texto ni mantiene conversaciones, sino que resuelve una tarea de visión por computador orientada a asistencia a la conducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espaciotemporal con atención deformable para fusión multi-cámara y proyección a vista de pájaro (BEVFormer) |
| Parametros totales | 27 M (checkpoint `bevformer_tiny_deformable_optimized_exp_86_epoch_24.pth`) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 6 x 3 x 480 x 800) |
| Tipos de cuantizacion | float (ONNX y QNN_DLC); no se documentan variantes int8/int16 en la información disponible |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (la implementación original de BEVFormer tiene su propia licencia, enlazada en la model card) |
| Formato de pesos | ONNX (float) y QNN_DLC (float); checkpoint original en PyTorch (.pth) |
| Tipo de tarea | Percepción BEV multi-cámara para asistencia a la conducción (`Model_use_case.driver_assistance`) |
| Resolución de entrada | 6 x 3 x 480 x 800 |
| Preprocesado | Normalización ImageNet mean/std externa; el modelo no normaliza internamente |
| Tamaño del artefacto | 120 MB |
| SDK requerido | QAIRT 2.51; ONNX Runtime 1.30.0 para la variante ONNX |

## Arquitectura y entrenamiento

BEVFormer es un transformer que combina atención espacial (entre las seis vistas de cámara en un mismo instante) y atención temporal (entre fotogramas consecutivos) para agregar información en una rejilla BEV. La innovación central es el módulo de atención deformable, que muestrea únicamente un conjunto reducido de puntos de referencia en lugar de atender densamente a todos los píxeles, lo que reduce el coste computacional y permite proyectar características de imágenes 2D a un espacio 3D unificado. La variante "tiny" emplea una columna vertebral ResNet-50 y una configuración reducida del codificador BEV, de ahí sus 27 M de parámetros.

La model card no detalla el dataset de entrenamiento, el número de tokens ni si hubo ajuste por refuerzo; únicamente identifica el checkpoint concreto (`exp_86_epoch_24`) y remite a la implementación original para los detalles de entrenamiento. La versión de Qualcomm añade el trabajo de exportación y compilación: conversión a ONNX, compilación a QNN_DLC mediante QAIRT y perfilado en dispositivo con Qualcomm AI Hub Workbench. No se documentan técnicas de decodificación especulativa ni de atención lineal adicionales más allá de la atención deformable propia del modelo.

## Capacidades

- Percepción BEV multi-cámara: fusiona seis imágenes simultáneas en una representación unificada del entorno en vista de pájaro.
- Detección de objetos 3D en el espacio BEV, orientada a asistencia a la conducción.
- Modelado temporal: la atención entre fotogramas permite agregar información a lo largo del tiempo y mejorar la coherencia de las detecciones.
- Ejecución en NPU: los artefactos ONNX y QNN_DLC están compilados para los aceleradores Hexagon de Qualcomm.
- Despliegue en dispositivo: soporta exportación con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo mediante la librería ai-hub-models.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Asistencia a la conducción en vehículo: el modelo transforma las seis cámaras del vehículo en una representación BEV que alimenta módulos posteriores de detección y planificación; encaja en sistemas empotrados porque se ejecuta en NPU con un consumo energético contenido.
- Detección de obstáculos en tiempo real: con latencias de 0,6 a 1,9 s según chipset, es adecuado para tareas de percepción de baja frecuencia o para prototipado, no para control reactivo de alta frecuencia.
- Prototipado en móvil y plataformas Snapdragon: permite validar pipelines de percepción BEV en teléfonos de gama alta (Snapdragon 8 Gen 1/3/Elite) sin necesidad de GPU de escritorio.
- Evaluación en plataformas automovilísticas: los artefactos QNN_DLC cubren chipsets SA8295P, SA8255P y SA8650P, lo que facilita la validación en unidades de infoentretenimiento y dominio de conducción.
- Investigación académica reproducible: al estar el checkpoint y los scripts de exportación disponibles, sirve para comparar variantes de atención deformable y estudiar el efecto de la cuantización en la precisión de la percepción.
- Integración en pipelines de Qualcomm AI Hub: la librería ai-hub-models permite compilar y perfilar el modelo con configuraciones propias, útil para equipos que necesitan medir latencia y memoria en un chipset concreto antes de comprometerse con un diseño de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, NDS, etc.) en la información disponible. La model card únicamente aporta métricas de inferencia medidas en dispositivo. Se recogen a continuación las más representativas:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | QNN_DLC | float | 676,5 | 0 - 744 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | QNN_DLC | float | 628,7 | 0 - 737 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 746,7 | 32 - 759 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 919,4 | 1 - 729 |
| Snapdragon 8 Elite For Galaxy Mobile | QNN_DLC | float | 953,4 | 0 - 733 |
| Snapdragon 8 Gen 3 Mobile | QNN_DLC | float | 1342,8 | 27 - 1002 |
| Snapdragon 8 Gen 1 Mobile | QNN_DLC | float | 1869,9 | 1 - 925 |
| Snapdragon X Elite | QNN_DLC | float | 1724,1 | 0 - 0 |
| Qualcomm SA8650P | QNN_DLC | float | 2012,0 | 26 - 863 |
| Qualcomm SA8255P | QNN_DLC | float | 2012,0 | 26 - 863 |

En todos los casos la unidad de cómputo principal es la NPU. El rango de latencia observado va de 628,7 ms (Snapdragon 8 Elite Extreme Gen 6, QNN_DLC) a 2012,0 ms (SA8650P y SA8255P, QNN_DLC). La memoria pico reportada oscila entre 0 y 1002 MB según la combinación. No se dispone de datos de throughput ni de comparación de precisión con el modelo original sin optimizar.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVFormer (esta ficha, Qualcomm) | 27 M | 6 x 3 x 480 x 800 | Atención temporal entre fotogramas | Apache 2.0 | ONNX y QNN_DLC en Hugging Face |
| BEVFormer original (fundamentalvision) | no disponible en la información | Configurable | Atención temporal entre fotogramas | Licencia propia del repositorio | PyTorch en GitHub |
| BEVFormer tiny sin optimizar | no disponible en la información | Configurable | Atención temporal entre fotogramas | Licencia propia del repositorio | PyTorch en GitHub |

No se dispone de información sobre modelos alternativos de percepción BEV (por ejemplo, BEVDet, PETR o BEVFormer v2) en el material proporcionado, por lo que no se incluyen comparaciones de rendimiento ni de precisión.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a instrucciones y no admite tool calling ni razonamiento multi-paso.
- La model card no documenta sesgos, pero al ser un modelo de percepción entrenado con datos de conducción, puede presentar un rendimiento desigual según condiciones de iluminación, climatología, geografía y tipo de vía.
- Riesgo de fallo en condiciones fuera de distribución: la representación BEV depende de la calibración de las cámaras y de la geometría de montaje; variaciones en la instalación pueden degradar las detecciones.
- El preprocesado es responsabilidad del usuario: las imágenes deben normalizarse con media y desviación estándar de ImageNet antes de la inferencia, ya que el modelo no lo hace internamente.
- Latencias de 0,6 a 2 s según chipset: insuficientes para control reactivo de alta frecuencia; adecuadas para percepción de baja cadencia o para prototipado.
- La memoria pico reportada llega a 1002 MB en algunos chipsets, lo que puede ser limitante en plataformas con restricciones de memoria.
- La licencia Apache 2.0 cubre esta exportación, pero la implementación original de BEVFormer tiene su propia licencia, enlazada en la model card, que debe revisarse antes de un uso comercial.
- No se han publicado métricas de precisión (mAP, NDS) para esta variante optimizada, por lo que no puede garantizarse que la compilación a QNN_DLC preserve la precisión del modelo original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/BEVFormer
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/bevformer
- Librería ai-hub-models (BEVFormer): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/bevformer
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original de BEVFormer: https://github.com/fundamentalvision/BEVFormer/
- Paper de BEVFormer: https://arxiv.org/abs/2203.17270
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevformer/releases/v0.68.0/bevformer-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevformer/releases/v0.68.0/bevformer-qnn_dlc-float.zip
