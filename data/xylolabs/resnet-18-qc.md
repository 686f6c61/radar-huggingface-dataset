# Xylolabs/resnet-18-QC

## Resumen

`Xylolabs/resnet-18-QC` es una redistribución de `microsoft/resnet-18` (clasificación de imágenes ImageNet-1K, entrada 1x3x224x224) convertida a binarios de contexto QNN y compilada para la NPU Qualcomm Hexagon (HTP v68). El autor, Xylolabs, publica dos variantes cuantizadas: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits), ambas con un tamaño de binario de 11,85 MB.

El modelo no introduce arquitectura nueva: es la ResNet-18 clásica de 18 capas convolucionales con conexiones residuales, orientada a inferencia de baja latencia en dispositivos edge con aceleración Hexagon mediante el ejecutor `onnxruntime-qnn`. Su relevancia radica en que ofrece artefactos listos para desplegar en NPU Qualcomm (por ejemplo, QCS6490 DragonWing) con métricas de rendimiento publicadas y una pérdida de precisión medida frente a FP32.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los binarios pueden no estar realmente alojados o que la metadata no está actualizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | W8A8 y W8A16 (QNN context binaries) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX context binary para QNN (Hexagon HTP v68) |
| Entrada | 1x3x224x224 (RGB) |
| Tarea | Clasificación de imágenes ImageNet-1K |
| Tamaño del binario | 11,85 MB (ambas variantes) |
| Runtime | onnxruntime-qnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-18, una red neuronal convolucional de 18 capas con bloques residuales de tipo BasicBlock, diseñada originalmente por Microsoft Research (He et al., 2015) para clasificación de imágenes. El modelo base `microsoft/resnet-18` está entrenado sobre ImageNet-1K (1000 clases) con entrada de 224x224 píxeles.

La contribución de este repositorio no es el entrenamiento, sino la conversión y cuantización para el backend QNN de Qualcomm: se generan binarios de contexto compilados para el Hexagon Tensor Processor (HTP v68) en modo `burst`, con dos esquemas de precisión (W8A8 y W8A16). No se dispone de información sobre el proceso de calibración de la cuantización, el dataset usado para calibrar ni si se aplicó alguna técnica de ajuste fino posterior a la cuantización.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) vía `onnxruntime-qnn`.
- Dos modos de precisión: W8A8 (mayor throughput, menor fidelidad) y W8A16 (menor throughput, mayor fidelidad).
- Ejecución en dispositivos edge con SoC Qualcomm (por ejemplo, QCS6490 DragonWing).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en tiempo real en cámaras edge con SoC Qualcomm: con 637,52 FPS en W8A8 sobre QCS6490, el modelo puede procesar flujos de vídeo a alta cadencia (por ejemplo, 30-60 FPS con margen amplio) para etiquetado de escenas o detección de objetos por clasificación de recortes.
- Control de calidad industrial en línea de producción: integrado en una NPU Hexagon en un dispositivo embebido, clasifica piezas o productos en la banda transportadora con latencia mediana de 1,569 ms (W8A8), adecuado para inspección a velocidad de línea.
- Clasificación de imágenes en dispositivos IoT con presupuesto térmico y energético reducido: el binario de 11,85 MB y la ejecución en NPU permiten despliegue en hardware sin GPU dedicada.
- Preprocesado o filtrado en pipelines de visión: usar el modelo como primera etapa para descartar o priorizar imágenes antes de enviarlas a un modelo mayor en cloud, reduciendo ancho de banda.
- Prototipado de aplicaciones de visión en placas de desarrollo Qualcomm (QCS6490 DragonWing): el repositorio incluye un script `run_edge_vision_qc.py` con evaluación sobre `resnet-18_eval.npz` para validar precisión y latencia antes de integrar en producto.
- Benchmarking de cuantización en NPU: comparar W8A8 frente a W8A16 en términos de throughput, latencia y similitud coseno frente a FP32 (0,997892 y 0,999414 respectivamente) para elegir el compromiso adecuado en una aplicación concreta.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precisión | Binario | Throughput | Latencia mediana | Similitud coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 11,85 MB | 637,52 FPS | 1,569 ms | 0,997892 |
| QCS6490 DragonWing | W8A16 | 11,85 MB | 410,56 FPS | 2,436 ms | 0,999414 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 sobre ImageNet en la información disponible. El autor remite a `BENCHMARKS.md` para el desglose completo.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (por ejemplo, SoC QCS6490 DragonWing). Los binarios de contexto QNN están compilados para esta arquitectura y no son portables a otras NPU sin recompilación.
- VRAM/RAM: no disponible de forma explícita; el binario ocupa 11,85 MB, por lo que el consumo de memoria en el dispositivo es reducido.
- GPU: no aplica; el modelo está orientado a NPU Hexagon. No se proporcionan datos para ejecución en GPU NVIDIA o AMD.
- Cabe en hardware edge con SoC Qualcomm; no se indica compatibilidad con GPUs de consumo tipo RTX 4090.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`; el repositorio incluye el script `run_edge_vision_qc.py` para ejecución y evaluación.
- Latencia y throughput: 1,569 ms / 637,52 FPS (W8A8) y 2,436 ms / 410,56 FPS (W8A16) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/resnet-18-QC | no disponible (ResNet-18 base) | no aplica | 637,52 FPS W8A8 / 410,56 FPS W8A16 en QCS6490 | Apache-2.0 | Hugging Face (0 descargas) |
| microsoft/resnet-18 | ~11,7 M (ResNet-18 estándar) | no aplica | no disponible en la información | Apache-2.0 | Hugging Face |
| Otras variantes cuantizadas de ResNet-18 para QNN | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas más allá del modelo base `microsoft/resnet-18`.

## Limitaciones y advertencias

- El modelo está compilado específicamente para Hexagon HTP v68; no es ejecutable en otras NPU o GPUs sin recompilación del grafo QNN.
- La cuantización W8A8 introduce una pérdida de fidelidad frente a FP32 (similitud coseno 0,997892), mayor que W8A16 (0,999414); en aplicaciones sensibles a precisión conviene validar el impacto en top-1/top-5.
- No se han publicado métricas de precisión top-1/top-5 en la información disponible; solo similitud coseno frente a FP32.
- El repositorio figura con 0 descargas, 0 likes y tamaño 0.0 GB, lo que puede indicar que los artefactos no están efectivamente alojados o que la metadata está incompleta; conviene verificar antes de depender de él en producción.
- Licencia Apache-2.0 heredada de `microsoft/resnet-18`; se recomienda revisar el archivo `NOTICE` para obligaciones de atribución.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Modelo de clasificación de imágenes: no apto para tareas de texto, razonamiento, agentes ni generación.
- No se dispone de información sobre sesgos del dataset ImageNet-1K ni sobre el proceso de calibración de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/resnet-18-QC
- Modelo base: https://huggingface.co/microsoft/resnet-18
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia y avisos: NOTICE (referenciado en la model card, sin URL directa disponible)
