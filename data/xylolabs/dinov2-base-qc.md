# Xylolabs/dinov2-base-QC

## Resumen

dinov2-base-QC es una versión cuantizada del modelo de visión auto-supervisado facebook/dinov2-base, empaquetada como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, con licencia Apache-2.0 heredada del modelo base, y está orientado a la extracción de características de imagen (image-feature-extraction) en dispositivos con aceleración Hexagon HTP.

El modelo es un backbone ViT-B/14 de 12 capas que procesa entradas RGB de 224x224 y produce representaciones vectoriales de imagen (token CLS y tokens de parche). La cuantización empleada es W8A16 (pesos en 8 bits, activaciones en 16 bits), lo que reduce el tamaño del binario a 163,7 MB y permite inferencia en NPU con una latencia medida de 106,4 ms por imagen (9,4 imágenes por segundo) en un QCS6490 DragonWing con Hexagon HTP v68 en modo burst.

Su relevancia radica en que permite desplegar un backbone de visión auto-supervisado de referencia en hardware Qualcomm de bajo consumo sin necesidad de GPU, manteniendo una paridad de coseno de 0,9770 en el token CLS y 0,9790 en tokens de parche respecto al modelo original. No es un modelo generativo: no produce texto ni responde instrucciones, sino embeddings de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (Vision Transformer, 12 capas, parches de 14x14) |
| Parámetros totales | no disponible (el modelo base facebook/dinov2-base es ViT-B, ~86M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224x224 RGB) |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en (etiqueta de la model card; el modelo es de visión, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (tamaño del repo 0,2 GB; binario 163,7 MB) |

## Arquitectura y entrenamiento

El modelo base facebook/dinov2-base es un Vision Transformer (ViT-B/14) de 12 capas entrenado de forma auto-supervisada con el método DINOv2, que combina destilación auto-supervisada y objetivos de discriminación de instancias para aprender representaciones visuales sin etiquetas. Procesa imágenes RGB de 224x224 divididas en parches de 14x14 y devuelve un token CLS global más un conjunto de tokens de parche.

La versión dinov2-base-QC no reentrena el modelo: cuantiza los pesos a 8 bits con activaciones en 16 bits (W8A16) y los compila en binarios de contexto QNN para la NPU Hexagon de Qualcomm, ejecutables mediante onnxruntime-qnn. La model card no detalla el dataset de entrenamiento del modelo base ni el proceso exacto de calibración de la cuantización; esa información no está disponible en la documentación proporcionada.

## Capacidades

- Extracción de características de imagen: genera embeddings de imagen (token CLS y tokens de parche) para tareas de visión por computador.
- Procesamiento de entradas RGB de 224x224 con parches de 14x14.
- Ejecución en NPU Qualcomm Hexagon mediante onnxruntime-qnn (tags qualcomm, hexagon, qnn).
- Inferencia en modo burst en Hexagon HTP v68.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un backbone de visión, no un modelo de lenguaje.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la codificación de imágenes.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar los embeddings del token CLS como vectores para indexar un catálogo de imágenes y recuperar las más similares mediante búsqueda por similitud coseno en un dispositivo Qualcomm.
- Clasificación de imágenes con cabezas ligeras: congelar el backbone y entrenar un clasificador lineal o MLP sobre los embeddings extraídos para tareas de clasificación en el borde, aprovechando que el modelo ya está cuantizado para NPU.
- Detección y segmentación con adaptadores: emplear los tokens de parche como entrada de cabezas de detección o segmentación (por ejemplo, DPT) en pipelines de visión en dispositivos con Hexagon HTP.
- Control de calidad visual en línea de producción: ejecutar la extracción de características a 9,4 imágenes por segundo en un QCS6490 para comparar cada pieza contra una referencia y detectar anomalías por distancia en el espacio de embeddings.
- Indexación de imágenes en el borde: procesar lotes de imágenes localmente en hardware Qualcomm de bajo consumo antes de enviar solo los vectores al servidor, reduciendo el ancho de banda.
- Prototipado de aplicaciones de visión en robótica o drones: integrar el backbone cuantizado en un sistema embebido con NPU Hexagon para tareas de percepción que requieran representaciones visuales densas sin GPU.
- Evaluación comparativa de cuantización: usar los binarios QNN y el script de ejecución incluido para medir latencia y paridad frente al modelo original en hardware Qualcomm concreto.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precisión | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| ViT-B/14 (224x224) | QCS6490 DragonWing | W8A16 | 163,7 MB | 106,4 ms (9,4 img/s) | 0,9770 CLS / 0,9790 tok cos |

La paridad se expresa como similitud coseno entre las salidas del modelo cuantizado y las del modelo original. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, ImageNet top-1 o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de VRAM de GPU; el modelo se ejecuta en NPU Hexagon. El binario cuantizado ocupa 163,7 MB.
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon (HTP v68 en el QCS6490 DragonWing medido).
- Compatibilidad con GPU de consumo: no está documentada en la información disponible; el paquete está orientado a onnxruntime-qnn y binarios QNN.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye el script run_dinov2_qc.py para ejecución directa.
- Latencia y throughput estimados: 106,4 ms por imagen y 9,4 imágenes por segundo en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2-base-QC | ViT-B/14 cuantizado W8A16 para QNN | no disponible (base ViT-B, ~86M) | Imagen 224x224 | Apache-2.0 | Hugging Face (Xylolabs) |
| facebook/dinov2-base | ViT-B/14 auto-supervisado | ~86M | Imagen 224x224 | Apache-2.0 | Hugging Face |
| facebook/dinov2-small | ViT-S/14 auto-supervisado | ~22M | Imagen 224x224 | Apache-2.0 | Hugging Face |
| facebook/dinov2-large | ViT-L/14 auto-supervisado | ~300M | Imagen 224x224 | Apache-2.0 | Hugging Face |

La comparativa con modelos de la misma categoría (backbones de visión auto-supervisados) se limita a la familia DINOv2; no se dispone de datos de rendimiento de alternativas cuantizadas para QNN en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde instrucciones y no admite tool calling ni agentes.
- La cuantización W8A16 introduce una pérdida de fidelidad medida en 0,9770 de similitud coseno en el token CLS y 0,9790 en tokens de parche; para tareas sensibles a pequeñas diferencias en embeddings conviene validar el impacto.
- La ejecución está ligada a hardware Qualcomm Hexagon; no se documenta compatibilidad con GPU de consumo ni con CPU genérica en la información disponible.
- El modelo base está entrenado con datos de imágenes no especificados en la model card; pueden existir sesgos de representación heredados del dataset de entrenamiento de DINOv2.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente y no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan límites de tamaño de lote ni comportamiento en entradas distintas de 224x224 RGB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/dinov2-base-QC
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
