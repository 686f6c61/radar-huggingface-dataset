# Xylolabs/efficientnet-b5-QC

## Resumen

EfficientNet-B5-QC es una compilación cuantizada del modelo de clasificación de imágenes google/efficientnet-b5, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y está pensado para ejecutar inferencia de visión por computador directamente sobre aceleradores Hexagon mediante ONNX Runtime con el proveedor de ejecución QNN.

El modelo resuelve la clasificación de imágenes en ImageNet-1K con una entrada fija de 1x3x456x456 píxeles. La build estática W8A16 (pesos en 8 bits, activaciones en 16 bits) ocupa 57,32 MB y alcanza 21,85 FPS con una latencia mediana de 45,759 ms en un QCS6490 DragonWing (Hexagon HTP v68, modo burst), manteniendo una similitud coseno de 0,999660 frente a la referencia FP32. Es relevante para desarrolladores que despliegan visión en dispositivos edge con SoC Qualcomm, donde la NPU ofrece un consumo y una latencia muy inferiores a los de la CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B5 (red convolucional con escalado compuesto), compilada para Hexagon HTP v68 |
| Parámetros totales | no disponible (el repo ocupa 0,1 GB; el binario W8A16 pesa 57,32 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 1x3x456x456) |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX Runtime con binarios de contexto QNN (.onnx ctx para Hexagon) |

## Arquitectura y entrenamiento

El modelo subyacente es google/efficientnet-b5, una red convolucional de la familia EfficientNet que escala profundidad, anchura y resolución de entrada de forma compuesta. La entrada esperada es 1x3x456x456 píxeles y la salida es una distribución sobre las 1000 clases de ImageNet-1K. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens (no aplica) ni procesos de RLHF/DPO en la información proporcionada.

La innovación de esta publicación es el empaquetado para hardware: los pesos se han cuantizado a W8A16 y compilado como binarios de contexto QNN estáticos para Hexagon HTP v68, de modo que la inferencia se ejecuta en la NPU en modo burst. La fidelidad numérica frente a FP32 es alta (coseno 0,999660), lo que indica que la cuantización introduce una degradación mínima en las representaciones.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1000 clases) con entrada fija 1x3x456x456.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN.
- Ejecución en modo burst sobre HTP v68, optimizada para dispositivos edge con SoC Qualcomm.
- No incluye generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni de otras capacidades especiales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con SoC Qualcomm: el modelo se ejecuta en la NPU Hexagon a 21,85 FPS con 45,759 ms de latencia mediana, adecuado para cámaras industriales o domóticas que necesitan clasificar frames en tiempo real sin depender de la nube.
- Control de calidad en línea de producción: con 57,32 MB de binario y una entrada fija de 456x456, se puede desplegar en un QCS6490 para inspeccionar piezas y clasificar defectos en la propia línea, reduciendo el ancho de banda frente a enviar vídeo a un servidor.
- Vigilancia y análisis de vídeo en el borde: la inferencia a más de 20 FPS permite procesar flujos de cámara y etiquetar escenas localmente, con la privacidad de no exportar imágenes fuera del dispositivo.
- Clasificación de productos en comercio minorista: integrado en terminales o cámaras de tienda para reconocer artículos y automatizar inventario o cobro asistido.
- Automatización agrícola: clasificación de cultivos, plagas o estados de maduración en equipos de campo con SoC Qualcomm, donde el consumo y la latencia de la NPU son críticos.
- Prototipado de pipelines de visión en ONNX Runtime: el script run_edge_vision_qc.py y el archivo de evaluación efficientnet-b5_eval.npz permiten validar la precisión del binario cuantizado frente a la referencia antes de integrarlo en producción.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x456x456):

| Hardware | Precisión | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 57,32 MB | 21,85 FPS | 45,759 ms | 0,999660 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 (Qualcomm), validado en QCS6490 DragonWing.
- VRAM/RAM estimada: el binario de contexto ocupa 57,32 MB; el repo completo ocupa 0,1 GB.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Hexagon, no para GPU NVIDIA/AMD.
- Cabe en hardware consumer: sí, en dispositivos con SoC Qualcomm que incluyan Hexagon HTP v68 (por ejemplo, QCS6490).
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (paquetes onnxruntime y onnxruntime-qnn), mediante el script run_edge_vision_qc.py incluido en el repo.
- Latencia y throughput: 45,759 ms de latencia mediana y 21,85 FPS en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/efficientnet-b5-QC | no disponible (binario W8A16 de 57,32 MB) | Imagen 1x3x456x456 | 21,85 FPS, 45,759 ms en QCS6490; coseno 0,999660 vs FP32 | Apache-2.0 | Hugging Face |
| google/efficientnet-b5 | no disponible en la información proporcionada | Imagen 1x3x456x456 | no disponible | Apache-2.0 | Hugging Face |
| Otras builds QNN de EfficientNet | no disponible | Imagen | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes; no soporta texto, código, razonamiento ni otras modalidades.
- Entrada fija de 1x3x456x456: cualquier imagen debe redimensionarse y normalizarse a ese formato antes de la inferencia.
- Dependencia estricta de hardware Qualcomm Hexagon HTP v68; no es ejecutable en GPU o CPU genéricas sin recompilar el modelo.
- La cuantización W8A16 introduce una pequeña desviación frente a FP32 (coseno 0,999660), aceptable en la mayoría de casos pero a validar en aplicaciones sensibles.
- Sesgos conocidos: no se detallan en la información proporcionada; hereda los sesgos del dataset ImageNet-1K de google/efficientnet-b5.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas en imágenes fuera de distribución.
- Licencia Apache-2.0, permisiva para uso comercial; se recomienda revisar el archivo NOTICE del repo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b5-QC
- Modelo base: https://huggingface.co/google/efficientnet-b5
- BENCHMARKS.md: https://huggingface.co/Xylolabs/efficientnet-b5-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/efficientnet-b5-QC/blob/main/NOTICE
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
