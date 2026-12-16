# salmanid/woundvision-ai

## Resumen

WoundVision AI es un conjunto de modelos experimentales de segmentación de tejido en heridas, desarrollado por el usuario salmanid y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje, sino un sistema de visión por computador compuesto por dos arquitecturas U-Net con backbones ResNet18 y ResNet34, exportadas a ONNX FP32 (opset 17) para inferencia ligera en CPU con ONNX Runtime. El objetivo es segmentar imágenes de heridas (úlceras) en clases de tejido (esfacelo, granulación, necrosis, epitelio) y detectar la región de la herida de forma binaria.

El paquete incluye dos variantes: V6-TwoStage, un pipeline en dos etapas (detector binario de herida de 54,66 MB y segmentador de 6 clases de tejido de 93,22 MB, ambos a 320×320), y V5-Augmented, un modelo de una sola etapa de 93,22 MB entrenado únicamente con el dataset LUTSeg. La relevancia actual radica en su enfoque de bajo coste computacional (inferencia en CPU) y en el uso de un pipeline en dos etapas que mejora las métricas de segmentación respecto a la versión de una etapa, con una tasa de falsos positivos en piel normal reportada del 0,0 %.

El modelo está orientado a investigación y demostración, no a uso clínico. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone ResNet18 (etapa 1) y ResNet34 (etapa 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 320×320) |
| Tipos de cuantizacion | FP32 (exportación ONNX opset 17); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32, opset 17) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica de segmentación semántica con backbones ResNet. En la variante V6-TwoStage, la primera etapa es una U-Net ResNet18 que realiza detección binaria de la herida a resolución 320×320 (54,66 MB); la segunda etapa es una U-Net ResNet34 que segmenta la región de interés (ROI) en 6 clases de tejido a la misma resolución (93,22 MB). La variante V5-Augmented es una U-Net ResNet34 de una sola etapa (93,22 MB). Ambos artefactos se exportaron a ONNX FP32 con opset 17 para ejecución en CPU mediante ONNX Runtime.

El entrenamiento se apoya en el dataset LUTSeg (segmentación multi-experto de tejido de úlceras, CC BY 4.0), cuyas imágenes provienen de CO2Wounds. La etapa 1 de V6 incorpora además datasets auxiliares: praveen202/DFU_Datasets (cohortes de referencia FUSeg 2021 y DFUC2022, para investigación y demo no comercial) y rupeshsah/wound (imágenes de piel sana como negativos duros, Apache 2.0). No se documentan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de segmentación). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación binaria de herida (detección de la región de la herida) mediante la etapa 1 de V6.
- Segmentación multclase de tejido en 6 clases, incluyendo esfacelo, granulación, necrosis y epitelio, mediante la etapa 2 de V6 o la etapa única de V5.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Entrada de imagen a resolución 320×320.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión general más allá de la segmentación de heridas.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Investigación en segmentación de tejido de úlceras: el pipeline V6-TwoStage permite obtener máscaras binarias de herida y mapas de tejido para estudios comparativos, con métricas de Dice reportadas sobre LUTSeg (Wound Dice 85,94 %, Macro Tissue Dice 47,04 %).
- Demostración educativa de pipelines de visión médica en dos etapas: sirve para ilustrar cómo un detector binario seguido de un segmentador de ROI reduce falsos positivos (0,0 % en piel normal según la model card).
- Prototipado de aplicaciones de bajo coste en CPU: al ser ONNX FP32 y no requerir GPU, se puede integrar en entornos con recursos limitados para pruebas de concepto.
- Evaluación de modelos de segmentación en cohortes de referencia: el uso de DFU_Datasets (FUSeg 2021, DFUC2022) permite comparar el comportamiento en datos de referencia de úlceras del pie diabético.
- Análisis de falsos positivos en piel sana: las imágenes de piel normal de rupeshsah/wound permiten validar la especificidad del detector binario en escenarios con negativos duros.
- Integración en pipelines de investigación reproducibles: al estar exportado a ONNX, se puede cargar en scripts de Python con ONNX Runtime para experimentos repetibles y comparables con V5-Augmented.

## Benchmarks y rendimiento

Resultados de validación sobre LUTSeg (30 imágenes, partición a nivel de paciente):

| Metrica | V5-Augmented | V6-TwoStage | Delta |
|---|---|---|---|
| Pixel Accuracy | 90,54 % | 92,19 % | +1,65 % |
| Wound Dice (binario) | 81,18 % | 85,94 % | +4,76 % |
| Clinical-3 Macro Dice (Slough / Granulation / Necrotic) | 59,45 % | 64,04 % | +4,59 % |
| Macro Tissue Dice (5 clases) | 43,16 % | 47,04 % | +3,88 % |
| Granulation Dice | 74,89 % | 78,02 % | +3,13 % |
| Necrotic Dice | 60,91 % | 65,91 % | +5,00 % |
| Slough Dice | 42,54 % | 48,18 % | +5,64 % |
| Epithelial Dice | 37,43 % | 43,09 % | +5,66 % |
| Normal Skin False Positive Rate | — | 0,0 % | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de segmentación de imágenes y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser ONNX FP32 y ejecutarse en CPU, no requiere VRAM dedicada. Los tamaños de los artefactos son 54,66 MB (etapa 1), 93,22 MB (etapa 2) y 93,22 MB (V5).
- GPU recomendadas: no se especifican; el diseño está orientado a inferencia en CPU con ONNX Runtime.
- Cabe en GPU consumer: sí, por tamaño de los artefactos (inferiores a 100 MB cada uno), aunque no se documenta soporte específico de GPU.
- Opciones de despliegue: ONNX Runtime (CPU); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa interna entre variantes del propio proyecto se recoge en la tabla de benchmarks anterior (V5-Augmented frente a V6-TwoStage). No se han identificado alternativas externas de segmentación de heridas con datos verificables en la información disponible.

## Limitaciones y advertencias

- Prototipo de investigación experimental: no está validado clínicamente, no es un dispositivo médico y no debe usarse para diagnóstico ni para decisiones de tratamiento clínico.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se basa en datasets específicos (LUTSeg, DFU_Datasets, rupeshsah/wound) que pueden no representar la diversidad de piel, iluminación o tipos de herida.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de segmentaciones erróneas en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está restringida a imágenes de 320×320, lo que puede limitar la resolución de detalles finos.
- Restricciones de licencia: el modelo se publica bajo MIT, pero los datasets auxiliares tienen condiciones propias (DFU_Datasets para investigación y demo no comercial; rupeshsah/wound Apache 2.0; LUTSeg CC BY 4.0). El uso comercial debe revisar estas restricciones.
- Caveat para producción: la validación se realizó sobre solo 30 imágenes con partición a nivel de paciente, lo que supone una muestra pequeña; las métricas de clases minoritarias (Epithelial Dice 43,09 %, Slough Dice 48,18 %) son bajas y limitan su uso en escenarios exigentes.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/salmanid/woundvision-ai
- Dataset LUTSeg: https://huggingface.co/datasets/ksanchez84/LUTSeg
- Dataset DFU_Datasets: https://huggingface.co/datasets/praveen202/DFU_Datasets
- Dataset rupeshsah/wound: https://huggingface.co/datasets/rupeshsah/wound
- Paper LUTSeg: https://huggingface.co/papers/2608.25866
- Dataset CO2Wounds: https://data.mendeley.com/datasets/nkw5gx57hw/1
- DOI CO2Wounds: https://doi.org/10.1016/j.compbiomed.2023.107753
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
