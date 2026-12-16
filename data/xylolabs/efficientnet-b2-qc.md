# Xylolabs/efficientnet-b2-QC

## Resumen

EfficientNet-B2-QC es una compilación de binarios de contexto QNN del modelo EfficientNet-B2 original de Google, orientada a la clasificación de imágenes ImageNet-1K con entrada fija de 1x3x260x260 píxeles. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y está pensado específicamente para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend `onnxruntime-qnn`.

El modelo se distribuye como un build estático cuantizado W8A16 (pesos en 8 bits, activaciones en 16 bits), con un binario de 18,52 MB, lo que reduce de forma sustancial el peso del EfficientNet-B2 original en FP32. Su relevancia radica en que permite desplegar un clasificador de imágenes maduro en hardware de borde con NPU (por ejemplo, la plataforma QCS6490 DragonWing), alcanzando 127,40 FPS con una latencia mediana de 7,849 ms y una similitud coseno de 0,998727 frente a la versión FP32.

Al tratarse de un artefacto de despliegue derivado, la arquitectura subyacente es la de EfficientNet-B2 (familia EfficientNet, redes convolucionales con escalado compuesto) y la licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B2 (CNN con escalado compuesto), compilada como binario de contexto QNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija 1x3x260x260) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estático |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 (heredada de google/efficientnet-b2) |
| Formato de pesos | ONNX / binario de contexto QNN (`_htpv68_ctx.onnx`), 18,52 MB |

## Arquitectura y entrenamiento

El modelo base es EfficientNet-B2 de Google, una red convolucional de la familia EfficientNet que aplica escalado compuesto de profundidad, anchura y resolución. La variante B2 opera con resolución de entrada 260x260 y clasifica sobre ImageNet-1K (1000 clases). Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no se documentan en la información proporcionada y no aplican a un clasificador de imágenes supervisado.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la compilación y cuantización para NPU: se genera un binario de contexto QNN estático con cuantización W8A16 dirigido al Hexagon HTP v68, ejecutable en modo `burst`. El paquete incluye un script de evaluación (`run_edge_vision_qc.py`) y un fichero de evaluación (`efficientnet-b2_eval.npz`) para validar el binario sobre el hardware objetivo.

## Capacidades

- Clasificación de imágenes ImageNet-1K (1000 clases) con entrada fija 1x3x260x260.
- Inferencia acelerada en NPU Hexagon mediante el backend `onnxruntime-qnn`.
- Ejecución en hardware de borde Qualcomm (validado en QCS6490 DragonWing, HTP v68).
- Build estático W8A16 con alta fidelidad numérica frente a FP32 (coseno 0,998727).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think (no aplica).

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Qualcomm: el binario QNN se ejecuta directamente sobre el Hexagon HTP v68, logrando 127,40 FPS y 7,849 ms de latencia mediana, adecuado para cámaras industriales o domóticas con presupuesto de cómputo limitado.
- Inspección visual en línea de producción: con entrada fija 260x260 y baja latencia, el modelo puede clasificar piezas o defectos en cadenas de fabricación conectadas a SoCs Qualcomm.
- Vigilancia y análisis de vídeo en el borde: al procesar a más de 100 FPS, permite clasificar fotogramas en tiempo real sin enviar datos a la nube, reduciendo latencia y coste de ancho de banda.
- Clasificación de productos en retail o logística: integrado en terminales con NPU, permite categorizar artículos capturados por cámara en puntos de venta o almacenes.
- Prototipado de aplicaciones de visión en robótica móvil: el modelo sirve como clasificador ligero embebido en robots o drones con plataformas Qualcomm para tareas de reconocimiento de escena.
- Validación y benchmarking de pipelines QNN: el paquete incluye script de evaluación y fichero NPZ, útil para verificar el rendimiento y la fidelidad de la cuantización W8A16 en un HTP concreto antes de desplegar en producción.
- Educación e investigación en despliegue en NPU: como ejemplo reproducible de compilación de un EfficientNet a binario de contexto QNN con métricas de latencia y similitud coseno.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x260x260):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 18.52 MB | 127.40 FPS | 7.849 ms | 0.998727 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 en la información disponible; solo se reporta la similitud coseno frente a FP32.

## Requisitos de hardware

- VRAM/RAM estimada: el binario pesa 18,52 MB; el consumo de memoria en inferencia no está detallado en la información disponible.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Hexagon (HTP v68), no para GPU convencional.
- Hardware validado: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Cabe en hardware de borde con NPU Qualcomm; no está pensado para GPU de consumo (RTX 4090, etc.) ni para CPU como destino principal.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (backend QNN), mediante el script `run_edge_vision_qc.py` incluido en el repo.
- Latencia y throughput: 7,849 ms de latencia mediana y 127,40 FPS en el hardware validado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/efficientnet-b2-QC | no disponible (binario 18,52 MB W8A16) | 1x3x260x260 | 127,40 FPS, 7,849 ms en QCS6490 (HTP v68) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| google/efficientnet-b2 | no disponible en la información | 260x260 | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Otras variantes EfficientNet-B2 cuantizadas para NPU | no disponible | 260x260 | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a señalar el modelo base y la ausencia de métricas de alternativas.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no genera texto ni soporta tareas de lenguaje, agentes o tool calling.
- Entrada fija 1x3x260x260: no admite resoluciones arbitrarias sin recompilación o preprocesado específico.
- Dependencia estricta de hardware Qualcomm Hexagon HTP v68: el binario de contexto QNN no es portable a GPU, CPU u otras NPU sin recompilación.
- La cuantización W8A16 introduce una desviación numérica frente a FP32 (coseno 0,998727); conviene validar la precisión top-1/top-5 en el dominio de aplicación, dato no publicado.
- Sesgos conocidos: hereda los sesgos del dataset ImageNet-1K del modelo base; no se documentan análisis específicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en clases poco representadas o dominios fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; se debe conservar el fichero NOTICE.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b2-QC
- Modelo base: https://huggingface.co/google/efficientnet-b2
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/efficientnet-b2-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/efficientnet-b2-QC/blob/main/NOTICE
- Script de evaluación (referenciado en la model card): https://huggingface.co/Xylolabs/efficientnet-b2-QC/blob/main/run_edge_vision_qc.py
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
