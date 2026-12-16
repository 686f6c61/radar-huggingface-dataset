# Xylolabs/efficientnet-b1-QC

## Resumen

efficientnet-b1-QC es un paquete de binarios de contexto QNN cuantizados de google/efficientnet-b1, un modelo de clasificacion de imagenes entrenado sobre ImageNet-1K con entrada fija de 1x3x240x240. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y esta empaquetado para ejecutarse sobre la NPU Hexagon mediante onnxruntime-qnn.

El artefacto principal es una compilacion estatica W8A16 (pesos en 8 bits, activaciones en 16 bits) dirigida a Hexagon HTP v68, el objetivo presente en el SoC QCS6490 DragonWing. El modelo no es un transformer generativo: es una red convolucional EfficientNet-B1 de la familia original de Google, aqui convertida a ONNX y compilada para aceleracion en el NPU.

Su relevancia es de despliegue en el borde: permite clasificacion de imagenes a ~210 FPS con 4,758 ms de latencia mediana en un SoC de bajo consumo, con una perdida de fidelidad frente a FP32 muy pequena (coseno 0,998453). El repositorio ocupa practicamente 0 GB, y la licencia Apache-2.0 se hereda de google/efficientnet-b1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B1 (red convolucional, familia EfficientNet de Google) |
| Parametros totales | no disponible (heredados del EfficientNet-B1 original; el binario compilado pesa 16,21 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x240x240) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), compilacion estatica para QNN |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario de contexto QNN en ONNX (onnxruntime-qnn); paquete con script de ejecucion y NPZ de evaluacion |

## Arquitectura y entrenamiento

La arquitectura subyacente es EfficientNet-B1, una CNN de la familia EfficientNet que escala de forma compuesta profundidad, anchura y resolucion mediante bloques MBConv con atencion squeeze-and-excitation. El modelo original fue entrenado por Google sobre ImageNet-1K para clasificacion de imagenes en 1000 clases, con entrada de 240x240 píxeles y 3 canales.

No se dispone de informacion sobre el proceso de entrenamiento especifico (numero de tokens o imagenes, composicion del dataset, tecnicas de regularizacion o destilacion) en la informacion proporcionada. La innovacion tecnica de este paquete no esta en el entrenamiento, sino en la cadena de despliegue: exportacion a ONNX, cuantizacion W8A16 y compilacion estatica a un binario de contexto QNN para el Hexagon Tensor Processor v68 del QCS6490 DragonWing, ejecutado en modo burst. El resultado es un artefacto de 16,21 MB con fidelidad numerica cercana a FP32 (coseno 0,998453).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija RGB 1x3x240x240.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Ejecucion en modo burst sobre QCS6490 DragonWing, con throughput medido de 210,19 FPS y latencia mediana de 4,758 ms.
- Cuantizacion W8A16 que reduce el tamano del binario a 16,21 MB manteniendo un coseno de 0,998453 frente a FP32.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- Incluye un script de ejecucion (run_edge_vision_qc.py) y un archivo de evaluacion (efficientnet-b1_eval.npz) para validar la inferencia.

## Casos de uso

- Clasificacion de imagenes en camaras de borde: el modelo procesa fotogramas 240x240 a 210 FPS en el QCS6490, lo que permite etiquetar en tiempo real flujos de video en dispositivos IoT o camaras industriales sin enviar datos a la nube.
- Control de calidad en linea de produccion: integrado en una linea de fabricacion con un SoC DragonWing, clasifica piezas en 1000 categorias con 4,758 ms de latencia mediana, suficiente para inspeccion a alta velocidad.
- Filtrado y organizacion de fototecas en dispositivos moviles: al ejecutarse en NPU con 16,21 MB de huella, permite autotagging de imagenes localmente sin conexion ni consumo de red.
- Vision para robots de bajo consumo: como componente de percepcion en robots moviles o drones con QCS6490, aporta clasificacion continua con presupuesto energetico reducido.
- Preprocesado en pipelines de analitica de video: clasifica y descarta fotogramas irrelevantes antes de enviar solo los relevantes a un modelo mayor en servidor, reduciendo ancho de banda y coste de computo.
- Validacion de despliegue en NPU: el paquete incluye script y NPZ de evaluacion, por lo que sirve como referencia para verificar la cadena onnxruntime-qnn en HTP v68 antes de portar modelos propios.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x240x240):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 16,21 MB | 210,19 FPS | 4,758 ms | 0,998453 |

No se han publicado resultados de benchmarks de precision (top-1/top-5 en ImageNet-1K) en la informacion disponible. La model card remite a BENCHMARKS.md para el desglose completo de precisiones y detalles.

## Requisitos de hardware

- VRAM/RAM: el binario compilado ocupa 16,21 MB; el modelo se ejecuta en la NPU Hexagon, no en GPU convencional, por lo que no aplica VRAM de GPU.
- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing con Hexagon HTP v68; la compilacion es estatica para esa arquitectura y no es portable a otras NPU sin recompilacion.
- GPU de consumo: no aplica; el artefacto esta compilado para QNN/Hexagon, no para CUDA ni ROCm.
- Despliegue: onnxruntime con el proveedor onnxruntime-qnn (pip install onnxruntime onnxruntime-qnn), mas numpy y huggingface-hub para descarga y evaluacion.
- Latencia y throughput medidos: 4,758 ms de latencia mediana y 210,19 FPS en QCS6490 DragonWing en modo burst.
- No se dispone de datos de consumo energetico ni de rendimiento en otros SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| efficientnet-b1-QC (este) | no disponible (binario 16,21 MB) | 1x3x240x240 | no aplica | Apache-2.0 | Hugging Face, onnxruntime-qnn | Compilado W8A16 para Hexagon HTP v68; 210 FPS en QCS6490 |
| google/efficientnet-b1 | no disponible | 1x3x240x240 | no aplica | Apache-2.0 | Hugging Face | Modelo original en FP32, sin compilacion NPU |
| Otras variantes EfficientNet-B1 cuantizadas | no disponible | 1x3x240x240 | no aplica | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de precision para comparar frente a alternativas; la unica comparativa cuantitativa disponible es la fidelidad frente a FP32 (coseno 0,998453) y el rendimiento en el SoC objetivo.

## Limitaciones y advertencias

- Es un clasificador de vision puro: no genera texto, no soporta tool calling ni razonamiento, y no debe evaluarse como modelo de lenguaje.
- La compilacion es estatica para Hexagon HTP v68 (QCS6490 DragonWing); no funcionara en otras NPU o GPU sin recompilar el contexto QNN.
- La cuantizacion W8A16 introduce una desviacion frente a FP32 (coseno 0,998453); en clases cercanas o imagenes ambiguas puede degradar la precision respecto al modelo original.
- No se han publicado metricas de precision top-1/top-5 en la informacion disponible, por lo que no se puede cuantificar la perdida de exactitud frente a google/efficientnet-b1.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada de google/efficientnet-b1; se debe revisar el archivo NOTICE para obligaciones de atribucion.
- Sin datos de sesgos: el modelo hereda los sesgos de ImageNet-1K en cuanto a clases y distribucion de imagenes.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de la distribucion de ImageNet-1K.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b1-QC
- Modelo base: https://huggingface.co/google/efficientnet-b1
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card del repositorio)
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
