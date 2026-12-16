# Xylolabs/efficientnet-b6-QC

## Resumen

Efficientnet-b6-QC es una compilación cuantizada del modelo de clasificación de imágenes google/efficientnet-b6, empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El proyecto lo mantiene Xylolabs como contribución comunitaria independiente y no está afiliado a Qualcomm Incorporated. El modelo resuelve clasificación de imágenes sobre ImageNet-1K con entrada fija de 1x3x528x528 píxeles, y su interés radica en que permite desplegar una EfficientNet-B6 en hardware de borde con NPU dedicada en lugar de GPU o CPU.

La versión publicada es un build estático W8A16 (pesos en 8 bits, activaciones en 16 bits) compilado para Hexagon HTP v68. El repositorio ocupa aproximadamente 0,1 GB y el binario principal mide 81,80 MB. Es relevante ahora porque los flujos de despliegue en dispositivos con Snapdragon y QCS6490 necesitan artefactos precompilados que eviten al desarrollador tener que ejecutar el pipeline de calibración y compilación de QNN por su cuenta.

Se distribuye bajo licencia Apache-2.0, heredada del modelo original de Google, y se ejecuta mediante onnxruntime-qnn. No se publican datos de parámetros totales ni de longitud de contexto, ya que es un modelo de visión por clasificación y no un modelo generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B6 (clasificación de imágenes, entrada fija 1x3x528x528) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | W8A16 estático (pesos INT8, activaciones INT16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX QNN context binary (HTP v68), con script de evaluación y NPZ de evaluación incluidos |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNet-B6 de Google, una red convolucional de la familia EfficientNet que escala profundidad, anchura y resolución de forma compuesta. La entrada está fijada a 528x528 píxeles con 3 canales, que es la resolución nativa de B6 en la configuración estándar de EfficientNet. No se dispone de información sobre el número exacto de capas, canales o parámetros en la documentación proporcionada.

El artefacto distribuido no es el modelo original en float, sino una compilación cuantizada a W8A16 para la NPU Hexagon HTP v68 mediante el stack QNN de Qualcomm y onnxruntime-qnn. El proceso de cuantización es estático, lo que implica que los rangos de calibración se fijaron durante la compilación y no se adaptan en tiempo de ejecución. La fidelidad numérica frente al modelo FP32 se reporta con una similitud coseno de 0,999063, medida sobre las salidas del clasificador. No se documentan en la información disponible detalles sobre el dataset de calibración, el número de muestras usadas ni si se aplicó algún ajuste posterior a la cuantización.

## Capacidades

- Clasificación de imágenes sobre las 1.000 clases de ImageNet-1K con entrada fija de 1x3x528x528.
- Inferencia acelerada en NPU Hexagon HTP v68 mediante context binaries QNN.
- Ejecución en modo `burst` sobre QCS6490 DragonWing, con throughput medido de 12,47 FPS y latencia mediana de 80,208 ms.
- Integración con onnxruntime-qnn para despliegue en dispositivos con Snapdragon y plataformas QCS.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje natural.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Qualcomm: el modelo se ejecuta sobre Hexagon HTP v68 con 80 ms de latencia mediana, adecuado para aplicaciones de inspección visual en tiempo casi real donde no hay GPU disponible.
- Inspección de calidad en línea de producción: con 12,47 FPS sostenidos en QCS6490, permite clasificar piezas o productos en cintas transportadoras a velocidad moderada sin depender de un servidor central.
- Cámaras inteligentes y videovigilancia con procesamiento local: al ejecutarse íntegramente en la NPU del dispositivo, evita enviar imágenes a la nube y reduce el consumo energético frente a inferencia en CPU.
- Sistemas de robótica móvil o drones con Snapdragon: la entrada fija de 528x528 y el binario de 81,80 MB encajan en presupuestos de memoria y cómputo de plataformas embebidas.
- Prototipado de pipelines de visión con onnxruntime-qnn: el repositorio incluye el script `run_edge_vision_qc.py` y un NPZ de evaluación, lo que facilita validar la precisión del binario cuantizado antes de integrarlo en producción.
- Clasificación de imágenes en entornos con conectividad intermitente: al ser un artefacto autocontenido y estático, puede desplegarse en campo sin necesidad de recalibrar ni recompilar el modelo.
- Evaluación comparativa de cuantización W8A16 frente a FP32: la métrica de similitud coseno de 0,999063 permite verificar si la pérdida de precisión es aceptable para una tarea concreta antes de sustituir el modelo original.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los medidos sobre QCS6490 DragonWing con Hexagon HTP v68 en modo `burst` y entrada 1x3x528x528:

| Hardware | Precisión | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 81,80 MB | 12,47 FPS | 80,208 ms | 0,999063 |

No se han publicado resultados de benchmarks de precisión top-1 o top-5 sobre ImageNet-1K en la información disponible. El autor remite a un archivo BENCHMARKS.md para el desglose completo de precisión y detalles, pero su contenido no está incluido en la documentación proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario ocupa 81,80 MB, por lo que el requisito de memoria es del orden de cientos de megabytes incluyendo buffers de activación y el runtime de onnxruntime-qnn; no se especifica una cifra exacta.
- GPU recomendadas: no aplica; el artefacto está compilado específicamente para la NPU Hexagon HTP v68 de Qualcomm.
- Compatibilidad con GPU de consumo: no aplica, ya que el binario QNN no está pensado para ejecutarse en GPU NVIDIA o AMD.
- Plataforma de referencia: QCS6490 DragonWing con Hexagon HTP v68, modo `burst`.
- Opciones de despliegue: onnxruntime con el proveedor de ejecución onnxruntime-qnn; el repositorio incluye el script `run_edge_vision_qc.py` para ejecución y evaluación.
- Latencia y throughput estimados: 80,208 ms de latencia mediana y 12,47 FPS en la plataforma de referencia; no hay datos para otras plataformas.
- Dependencias de software: onnxruntime, onnxruntime-qnn, numpy y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Cuantización | Plataforma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Efficientnet-b6-QC (este) | no disponible | 1x3x528x528 | W8A16 estático | Hexagon HTP v68 (QNN) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| google/efficientnet-b6 | no disponible en la información | 1x3x528x528 | FP32 (original) | GPU/CPU genérica | Apache-2.0 | Hugging Face, modelo base |
| Otras variantes cuantizadas de EfficientNet | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base de Google, ya que no se dispone de información sobre otras compilaciones QNN de EfficientNet-B6 ni sobre alternativas cuantizadas equivalentes en la documentación proporcionada.

## Limitaciones y advertencias

- El binario está compilado exclusivamente para Hexagon HTP v68; no funcionará en otras versiones de HTP sin recompilación.
- La cuantización W8A16 es estática, por lo que la precisión puede degradarse en distribuciones de entrada alejadas de las usadas durante la calibración.
- No se publican métricas de precisión top-1 o top-5 sobre ImageNet-1K; solo se ofrece similitud coseno frente a FP32, que no equivale a exactitud de clasificación.
- La entrada está fijada a 1x3x528x528; no admite resoluciones variables sin recompilar el modelo.
- El modelo es de clasificación de imágenes y no tiene capacidades de generación de texto, razonamiento ni diálogo.
- El proyecto es una contribución comunitaria independiente y no está respaldado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE incluido en el repositorio para conocer las atribuciones requeridas.
- No se documenta el dataset de calibración ni el proceso de compilación, lo que dificulta reproducir el artefacto o auditar su fidelidad numérica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b6-QC
- Modelo base google/efficientnet-b6: https://huggingface.co/google/efficientnet-b6/tree/df799fc5f545
- Repositorio de assets de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de onnxruntime-qnn: no disponible en la información proporcionada
- Archivo BENCHMARKS.md mencionado en la model card: no disponible como enlace directo en la información proporcionada
