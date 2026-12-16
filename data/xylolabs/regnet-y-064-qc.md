# Xylolabs/regnet-y-064-QC

## Resumen

regnet-y-064-QC es una conversión cuantizada del modelo de clasificación de imágenes facebook/regnet-y-064 (ImageNet-1K) publicada por Xylolabs en formato de binarios de contexto QNN para la NPU Qualcomm Hexagon. El paquete incluye dos variantes de precisión, W8A8 y W8A16, con entrada fija de 1x3x224x224, y se distribuye como repositorio ONNX Runtime listo para ejecutarse mediante el proveedor de ejecución onnxruntime-qnn.

El modelo resuelve el despliegue de clasificación de imágenes en hardware edge con acelerador Hexagon (por ejemplo, la plataforma QCS6490 DragonWing con HTP v68), donde la inferencia en CPU resulta demasiado lenta para aplicaciones en tiempo real. Es relevante porque ofrece métricas medidas de rendimiento y fidelidad numérica frente al modelo FP32 original, lo que permite evaluar el compromiso entre velocidad y precisión antes de integrarlo en producción.

La arquitectura subyacente es RegNetY-064, una red convolucional del espacio de diseño RegNet con bloques residuales y normalización por grupos, entrenada originalmente por Meta en ImageNet-1K. El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY-064 (CNN con bloques residuales y normalizacion por grupos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (pesos y activaciones de 8 bits; activaciones de 16 bits en W8A16) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (.onnx) para onnxruntime-qnn; incluye regnet-y-064_eval.npz y script run_edge_vision_qc.py |

## Arquitectura y entrenamiento

El modelo base facebook/regnet-y-064 es una red neuronal convolucional diseñada mediante el espacio de búsqueda RegNet, con bloques residuales y normalización por grupos. Está entrenada para clasificación de imágenes en ImageNet-1K con entradas de 224x224 píxeles y tres canales RGB. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento ni si se aplicaron técnicas de ajuste fino adicionales.

La variante publicada por Xylolabs no reentrena el modelo: lo convierte y cuantiza para ejecutarse en la NPU Hexagon mediante el backend QNN de ONNX Runtime. Se ofrecen dos builds, W8A8 (pesos y activaciones de 8 bits) y W8A16 (pesos de 8 bits y activaciones de 16 bits), compilados para HTP v68 en modo burst. La fidelidad numérica frente al modelo FP32 se reporta mediante similitud coseno: 0,993618 para W8A8 y 0,999456 para W8A16.

## Capacidades

- Clasificación de imágenes en ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Dos perfiles de precisión intercambiables: W8A8 orientado a máximo throughput y W8A16 orientado a mayor fidelidad numérica.
- Ejecución en dispositivos edge con la plataforma QCS6490 DragonWing.
- Evaluación reproducible mediante el script run_edge_vision_qc.py y el fichero regnet-y-064_eval.npz incluidos en el repositorio.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos edge: con 233,65 FPS en W8A8 sobre QCS6490, el modelo permite procesar vídeo a alta cadencia en cámaras inteligentes o drones sin depender de la nube.
- Control de calidad industrial en línea de producción: la latencia mediana de 4,280 ms en W8A8 encaja en ciclos de inspección por debajo de 10 ms, clasificando piezas o defectos directamente en la NPU del equipo.
- Sistemas de visión para robótica móvil: al ejecutarse en Hexagon con consumo reducido, puede integrarse en robots o AGV que necesitan clasificar objetos del entorno sin GPU dedicada.
- Preprocesado y filtrado en pipelines de cámaras de seguridad: el modelo descarta o etiqueta fotogramas irrelevantes antes de enviarlos a servicios cloud, reduciendo ancho de banda.
- Aplicaciones de realidad aumentada en wearables con SoC Qualcomm: la variante W8A16, con similitud coseno de 0,999456 frente a FP32, es adecuada cuando la fidelidad de clasificación prima sobre la velocidad.
- Prototipado y validación de despliegues QNN: el repositorio incluye script de evaluación y datos de referencia, lo que facilita verificar la integración de onnxruntime-qnn en nuevas placas antes de pasar a modelos propios.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Tamano binario | Throughput | Latencia mediana | Similitud coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 40,86 MB | 233,65 FPS | 4,280 ms | 0,993618 |
| QCS6490 DragonWing | W8A16 | 40,94 MB | 133,56 FPS | 7,487 ms | 0,999456 |

No se han publicado en la información disponible resultados de benchmarks de precisión top-1/top-5 sobre ImageNet-1K para estas variantes cuantizadas.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el modelo se ejecuta en NPU Hexagon. El binario de contexto ocupa aproximadamente 40,9 MB por variante.
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se proporcionan datos para otras GPU.
- Cabe en hardware consumer: sí, en dispositivos con SoC Qualcomm compatibles con HTP v68; no se indica compatibilidad con GPU de consumo convencionales.
- Opciones de despliegue: ONNX Runtime con el proveedor onnxruntime-qnn (pip install onnxruntime onnxruntime-qnn). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 4,280 ms / 233,65 FPS en W8A8 y 7,487 ms / 133,56 FPS en W8A16 sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| regnet-y-064-QC (W8A8/W8A16) | no disponible | 1x3x224x224 | no aplica | 233,65 / 133,56 FPS en QCS6490 | Apache-2.0 | Hugging Face (ONNX QNN) |
| facebook/regnet-y-064 (FP32) | no disponible | 1x3x224x224 | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Otras variantes RegNetY cuantizadas para QNN | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos con alternativas como MobileNet, EfficientNet o ResNet cuantizados para Hexagon.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto ni soporta tareas de lenguaje, agentes o tool calling.
- Entrada fija de 1x3x224x224: no admite resoluciones variables sin recompilación del binario de contexto.
- Los binarios están compilados para HTP v68: no son portables a otras versiones de Hexagon sin regenerar el contexto QNN.
- La cuantización W8A8 reduce la similitud coseno frente a FP32 a 0,993618; en aplicaciones sensibles a precisión conviene evaluar W8A16 (0,999456) o el modelo original.
- No se publican métricas de precisión top-1/top-5 en la información disponible, por lo que la degradación real de exactitud debe medirse en el caso de uso concreto.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del dataset ImageNet-1K del modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o imágenes fuera de dominio.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia y NOTICE.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/regnet-y-064-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-064/tree/b02b9bb9bfad
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio)
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
