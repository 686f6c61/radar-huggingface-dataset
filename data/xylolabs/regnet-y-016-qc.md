# Xylolabs/regnet-y-016-QC

## Resumen

regnet-y-016-QC es una redistribución cuantizada del modelo de clasificación de imágenes facebook/regnet-y-016 (ImageNet-1K, entrada 1x3x224x224), empaquetada como context binaries QNN para la NPU Hexagon de Qualcomm. El autor, Xylolabs, no entrena un modelo nuevo: convierte los pesos originales de RegNetY en binarios ejecutables por el backend onnxruntime-qnn, con dos variantes de precisión (W8A8 y W8A16).

El interés práctico está en el despliegue en el borde: el modelo ocupa unos 14 MB por binario y alcanza 496,40 FPS en un QCS6490 DragonWing (Hexagon HTP v68) en modo burst con W8A8, con una latencia mediana de 2,014 ms y una similitud coseno de 0,994630 frente a FP32. La variante W8A16 baja a 333,72 FPS pero sube la fidelidad numérica a 0,999354 de coseno.

RegNetY es una familia de redes convolucionales con diseño de espacio de búsqueda parametrizado (ancho y profundidad escalados de forma regular); la variante 016 corresponde a un modelo pequeño de la familia, adecuado para inferencia de baja latencia en dispositivos con NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional, familia RegNet de Facebook) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (context binaries QNN para Hexagon HTP v68) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de facebook/regnet-y-016) |
| Formato de pesos | ONNX context binary (.onnx) para onnxruntime-qnn; incluye regnet-y-016_eval.npz y run_edge_vision_qc.py |

## Arquitectura y entrenamiento

El modelo base es facebook/regnet-y-016, una red convolucional de la familia RegNetY. RegNet se caracteriza por un diseño sistemático del espacio de arquitecturas: en lugar de buscar topologías arbitrarias, se parametriza el ancho y la profundidad de los bloques con reglas simples, lo que produce redes con buen compromiso entre precisión y coste computacional. La variante "016" es la de menor escala dentro de la familia publicada por Facebook.

Xylolabs no documenta en la model card ningún entrenamiento adicional, destilación ni ajuste: el trabajo consiste en exportar el modelo a ONNX, cuantizar los pesos y activaciones a enteros de 8 bits y compilar los grafos a context binaries QNN específicos para el HTP v68 de Qualcomm. Se ofrecen dos configuraciones: W8A8 (8 bits en pesos y activaciones, máxima velocidad) y W8A16 (8 bits en pesos, 16 bits en activaciones, mayor fidelidad). No se detalla en la información disponible el método exacto de calibración ni el conjunto de datos usado para cuantizar.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K con entrada fija de 1x3x224x224 píxeles.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante el backend onnxruntime-qnn.
- Dos perfiles de precisión intercambiables: W8A8 orientado a throughput y W8A16 orientado a fidelidad numérica.
- Ejecución local en dispositivos de borde (edge vision) sin dependencia de la nube.
- Evaluación reproducible mediante el script run_edge_vision_qc.py y el archivo regnet-y-016_eval.npz incluidos en el repositorio.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos con SoC Qualcomm: el modelo procesa 496,40 FPS en W8A8 sobre un QCS6490, lo que permite clasificar vídeo a 30 o 60 FPS con margen sobrado y sin saturar la CPU.
- Cámaras inteligentes y sistemas de vigilancia en el borde: al ocupar unos 14 MB y ejecutarse en la NPU, puede integrarse en firmware de dispositivos con memoria limitada para etiquetar escenas localmente y enviar solo metadatos.
- Preprocesado de pipelines de visión en robótica o drones: clasificación rápida de fotogramas para filtrar o priorizar imágenes antes de enviarlas a modelos mayores o a la nube.
- Control de calidad industrial: clasificación de piezas o productos en cadenas de montaje con latencia de 2 ms por imagen, compatible con requisitos de línea en tiempo real.
- Aplicaciones móviles de reconocimiento de objetos: integración mediante onnxruntime-qnn en apps Android que aprovechen la NPU Hexagon, reduciendo consumo energético frente a inferencia en CPU o GPU.
- Prototipado e investigación en edge AI: el repositorio incluye script de evaluación y archivo de referencia, lo que facilita medir exactitud y rendimiento antes de desplegar en un dispositivo concreto.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224) según la model card:

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A8 | 13.96 MB | 496.40 FPS | 2.014 ms | 0.994630 |
| QCS6490 DragonWing | W8A16 | 13.98 MB | 333.72 FPS | 2.997 ms | 0.999354 |

No se han publicado en la información disponible resultados de exactitud (top-1/top-5 en ImageNet-1K) ni comparativas con otros modelos.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (el binario está compilado específicamente para esta arquitectura; no es portable a otras NPU sin recompilación).
- Dispositivo de referencia: QCS6490 DragonWing, con modo burst activado.
- Tamaño en almacenamiento: 13,96 MB (W8A8) y 13,98 MB (W8A16).
- No cabe ni está pensado para GPU de consumo (RTX 4090, A100, H100): el formato es un context binary QNN, no un checkpoint estándar.
- Despliegue: onnxruntime con el paquete onnxruntime-qnn, más numpy y huggingface-hub para la descarga. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,014 ms / 496,40 FPS en W8A8 y 2,997 ms / 333,72 FPS en W8A16 sobre el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-y-016-QC | no disponible | 1x3x224x224 | ONNX QNN context binary (W8A8/W8A16) | Apache-2.0 | Hugging Face, Xylolabs |
| facebook/regnet-y-016 | no disponible | 1x3x224x224 | PyTorch / safetensors (modelo original) | Apache-2.0 | Hugging Face, Facebook |
| Otras variantes RegNetY cuantizadas para Hexagon | no disponible | 1x3x224x224 | ONNX QNN | Apache-2.0 (si derivan del original) | no disponible |

La comparación relevante es frente al modelo original facebook/regnet-y-016: misma tarea y licencia, pero el original no está compilado para NPU Hexagon y requiere conversión propia. No se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El binario está compilado para Hexagon HTP v68; no funcionará en otras generaciones de NPU Qualcomm sin recompilación.
- La cuantización introduce pérdida de fidelidad: la similitud coseno frente a FP32 es 0,994630 en W8A8 y 0,999354 en W8A16, por lo que W8A8 puede degradar ligeramente la exactitud de clasificación.
- No se publican métricas de exactitud top-1/top-5 en ImageNet-1K en la información disponible; conviene validar en el dominio de aplicación antes de producción.
- El modelo solo clasifica imágenes en las clases de ImageNet-1K; no es un modelo generativo ni multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el archivo NOTICE y las atribuciones del modelo original.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB, lo que sugiere que los binarios pueden no estar completamente subidos o indexados; verificar antes de depender de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-y-016-QC
- Modelo original: https://huggingface.co/facebook/regnet-y-016/tree/5f453e35ddd0
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia y avisos: NOTICE dentro del repositorio de Hugging Face
