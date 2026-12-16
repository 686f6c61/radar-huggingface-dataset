# Xylolabs/efficientnet-b4-QC

## Resumen

efficientnet-b4-QC es una compilación cuantizada del modelo de clasificación de imágenes google/efficientnet-b4, empaquetada como context binaries de QNN para ejecutarse en la NPU Hexagon de Qualcomm. El modelo mantiene la tarea original de EfficientNet-B4: clasificación de imágenes de ImageNet-1K con entrada fija de 1x3x380x380. La build publicada es estática en precisión W8A16 (pesos de 8 bits, activaciones de 16 bits).

Lo relevante es el formato de despliegue: no es un checkpoint entrenable en PyTorch, sino un artefacto precompilado para el runtime onnxruntime-qnn, orientado a inferencia en el borde sobre hardware Qualcomm (por ejemplo, el SoC QCS6490 con Hexagon HTP v68). El repositorio ocupa aproximadamente 0,1 GB e incluye el binario de contexto, un archivo de evaluación y un script de ejecución.

La licencia es Apache-2.0, heredada de google/efficientnet-b4, y el proyecto se declara independiente y no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B4 (red convolucional con compound scaling) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x380x380) |
| Tipos de cuantizacion | W8A16 (build estatico) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binary (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNet-B4, una red convolucional de la familia EfficientNet que aplica compound scaling para equilibrar profundidad, anchura y resolucion de entrada. La entrada es una imagen RGB de 380x380 píxeles en formato 1x3x380x380, y la salida corresponde a las 1000 clases de ImageNet-1K.

Esta ficha no documenta el entrenamiento del modelo base (datos, número de tokens o épocas, técnicas de aumento de datos) porque la información proporcionada no lo incluye. Lo que sí se documenta es el proceso de compilación: el checkpoint google/efficientnet-b4 se convierte a ONNX y se compila como context binary de QNN para el Hexagon Tensor Processor (HTP) v68, con cuantización estática W8A16. El binario resultante pesa 38,69 MB. La fidelidad numérica frente al modelo FP32 se mide con similitud coseno de 0,999579.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1K.
- Entrada fija de 1x3x380x380; no admite resoluciones arbitrarias sin recompilación.
- Inferencia acelerada en NPU Hexagon mediante onnxruntime-qnn.
- Ejecución en el borde (edge) sobre SoCs Qualcomm compatibles con HTP v68.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni capacidades de visión más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos: el binario se ejecuta sobre la NPU Hexagon de un QCS6490, liberando la CPU y reduciendo el consumo energético en cámaras o sensores industriales.
- Control de calidad en línea de producción: con 43,20 FPS y 23,146 ms de latencia mediana en QCS6490, el modelo puede clasificar piezas o productos en una cinta transportadora en tiempo real.
- Sistemas de visión para robótica móvil: la inferencia en NPU permite procesar frames de cámara a bordo sin depender de la nube.
- Clasificación de contenido en gateways de borde: filtrado previo de imágenes antes de enviarlas a un servidor, reduciendo ancho de banda.
- Prototipado de pipelines de visión con ONNX Runtime: el repo incluye un script (`run_edge_vision_qc.py`) y un archivo de evaluación (`efficientnet-b4_eval.npz`) para validar precisión y latencia antes de integrar en producción.
- Evaluación de cuantización W8A16 en hardware Qualcomm: útil para investigadores que comparan la pérdida de fidelidad (coseno 0,999579 frente a FP32) con otras estrategias de cuantización.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x380x380):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 38.69 MB | 43.20 FPS | 23.146 ms | 0.999579 |

No se han publicado en la información disponible resultados de benchmarks de precisión top-1/top-5 sobre ImageNet para esta build cuantizada.

## Requisitos de hardware

- Hardware objetivo: SoCs Qualcomm con Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing). No está pensado para GPU de escritorio ni para CPU genérica.
- VRAM: no aplica; el modelo se ejecuta en la NPU Hexagon con memoria compartida del SoC.
- GPU recomendadas: no aplica. El binario QNN no se ejecuta en A100, H100 ni RTX 4090.
- Cabe en hardware de borde Qualcomm; no requiere GPU consumer.
- Despliegue: onnxruntime con el proveedor de ejecución onnxruntime-qnn. Dependencias indicadas: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `huggingface-hub`.
- Latencia y throughput estimados: 23,146 ms de latencia mediana y 43,20 FPS en QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet-b4-QC (esta ficha) | no disponible | 1x3x380x380 | ONNX / QNN context binary | Apache-2.0 | Hugging Face |
| google/efficientnet-b4 | no disponible | 1x3x380x380 | checkpoint original (PyTorch/TF) | Apache-2.0 | Hugging Face |
| Otras builds QNN de EfficientNet | no disponible | no disponible | QNN context binary | depende del autor | no disponible en la informacion proporcionada |

La comparación directa con alternativas cuantizadas para NPU Hexagon no está disponible en la información proporcionada. Frente al modelo base google/efficientnet-b4, la diferencia principal es el formato: la build QC está precompilada para HTP v68 y cuantizada a W8A16, mientras que el original es un checkpoint entrenable sin cuantizar.

## Limitaciones y advertencias

- El binario está compilado específicamente para Hexagon HTP v68; no es portable a otras versiones de HTP ni a otras arquitecturas sin recompilación.
- La entrada está fija en 1x3x380x380; no admite resoluciones dinámicas.
- La cuantización W8A16 introduce una pérdida de fidelidad frente a FP32 (coseno 0,999579), que puede afectar a clases difíciles de distinguir.
- No se han publicado métricas de precisión top-1/top-5 sobre ImageNet para esta build; conviene validar con el archivo de evaluación incluido antes de usar en producción.
- El modelo solo realiza clasificación de imágenes; no soporta texto, detección, segmentación ni otras tareas.
- Sesgos conocidos: los heredados de ImageNet-1K y del modelo base; no se documentan en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en clases ambiguas.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE incluido.
- Proyecto independiente no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b4-QC
- Modelo base: https://huggingface.co/google/efficientnet-b4
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
