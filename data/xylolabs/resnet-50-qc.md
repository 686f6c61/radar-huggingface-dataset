# Xylolabs/ResNet-50-QC

## Resumen

ResNet-50-QC es un paquete de binarios de contexto QNN precompilados para el NPU Hexagon HTP v68 de Qualcomm, derivados del modelo ResNet-50 de torchvision entrenado sobre ImageNet-1K para clasificación de imágenes. Lo publica Xylolabs y su propósito es ofrecer una variante de ResNet-50 cuantizada en enteros de 8 bits (pesos QInt8 simétricos por canal) que se ejecuta íntegramente en el NPU Hexagon, sin recurrir al CPU, mediante ONNX Runtime con el execution provider QNN.

El repositorio incluye dos variantes de precisión: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). Ambas ocupan unos 26 MB por binario y están pensadas para despliegue en dispositivos edge con QCS6490, donde el modelo alcanza cientos de imágenes por segundo con latencias de pocos milisegundos. Es relevante porque demuestra un flujo completo de calibración, cuantización y compilación para NPU de Qualcomm con métricas de paridad frente a FP32 publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con bloques residuales, torchvision ImageNet-1K) |
| Parametros totales | no disponible (ResNet-50 estándar: ~25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada [1, 3, 224, 224]) |
| Tipos de cuantizacion | QInt8 simétrico por canal; variantes W8A8 y W8A16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68, ejecutados con ONNX Runtime QNN |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-50, una red convolucional con conexiones residuales de 50 capas, en su versión de torchvision entrenada sobre ImageNet-1K para clasificación en 1.000 clases. Xylolabs no ha reentrenado el modelo: ha calibrado, cuantizado y compilado los pesos originales a formato QNN para el Hexagon HTP v68.

La cuantización es de tipo QInt8 simétrico por canal, con dos configuraciones: W8A8 (8 bits en pesos y activaciones) y W8A16 (8 bits en pesos, 16 bits en activaciones). Los binarios se ejecutan al 100 % en el NPU Hexagon con `session.disable_cpu_ep_fallback=1`, usando `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`. No se detallan en la información disponible el dataset de calibración, el número de muestras ni hiperparámetros del proceso.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K con entrada RGB de 224×224 píxeles.
- Inferencia acelerada en NPU Hexagon HTP v68 mediante el execution provider QNN de ONNX Runtime.
- Ejecución completa en NPU sin fallback a CPU, lo que reduce consumo y latencia en dispositivos edge.
- Dos modos de precisión intercambiables: W8A8 (máximo rendimiento) y W8A16 (mayor paridad con FP32).
- Integración con el ecosistema ONNX Runtime y el runner de ejemplo `run_edge_vision_qc.py`.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos edge con QCS6490: el modelo procesa hasta 346 FPS en W8A8 con latencia mediana de 2,884 ms, adecuado para cámaras industriales o de vigilancia que requieren inferencia local sin nube.
- Inspección visual en líneas de producción: con 25,93 MB de binario y ejecución íntegra en NPU, se puede desplegar en controladores embebidos para detectar defectos por categoría de objeto.
- Clasificación de residuos o materiales en dispositivos autónomos: la baja latencia y el consumo contenido permiten integrarlo en robots o estaciones de reciclaje con alimentación limitada.
- Prototipado de pipelines de visión con ONNX Runtime QNN: el repositorio incluye runner y benchmarks que sirven como plantilla para compilar y evaluar otros modelos en Hexagon HTP v68.
- Monitorización ambiental con cámaras de bajo consumo: el modelo puede clasificar escenas localmente y enviar solo metadatos, reduciendo ancho de banda y coste de nube.
- Evaluación comparativa entre W8A8 y W8A16 en hardware Qualcomm: los datos de paridad (15/16 frente a 16/16 top-1 respecto a FP32) permiten elegir la variante según tolerancia a error y requisitos de throughput.
- Clasificación offline en dispositivos sin conectividad: al ejecutarse completamente en NPU local, funciona en entornos aislados donde no hay acceso a servicios externos.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, kernel `6.18.2-3-qcom`, modo QNN `burst`, entrada [1, 3, 224, 224]):

| Precision | Binario | Single FPS | Latencia mediana | Coseno vs FP32 | Paridad top-1 | RSS host | Temp. pico |
|---|---:|---:|---:|---:|---|---:|---:|
| W8A8 | 25,93 MB | 346,72 | 2,884 ms | 0,987328 | 15/16 vs FP32 | 75,5 MB | 59,0 °C |
| W8A16 | 25,96 MB | 216,66 | 4,615 ms | 0,995487 | 16/16 vs FP32 | 75,5 MB | 61,4 °C |

No se han publicado resultados de benchmarks adicionales (por ejemplo, precisión top-1/top-5 absoluta sobre ImageNet) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 obligatorio: los binarios son específicos de esa arquitectura y no se ejecutan en otras NPU ni en CPU/GPU convencionales.
- Dispositivo de referencia: QCS6490 DragonWing (Radxa Dragon Q6A) con 12 GB de RAM.
- VRAM/RAM: el binario ocupa unos 26 MB y el proceso usa 75,5 MB de RSS en host según las mediciones publicadas.
- No cabe en GPU de consumo estándar (RTX, A100, H100) porque el formato es QNN para Hexagon; no hay variante ONNX genérica publicada.
- Despliegue mediante ONNX Runtime 1.27.0 con `onnxruntime-qnn==2.9.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Throughput y latencia medidos: 346,72 FPS / 2,884 ms en W8A8 y 216,66 FPS / 4,615 ms en W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-50-QC (W8A8/W8A16) | ~25,6 M (no confirmado en card) | [1, 3, 224, 224] | QNN HTP v68 | BSD-3-Clause | Hugging Face (Xylolabs) |
| ResNet-50 torchvision (FP32) | ~25,6 M | [1, 3, 224, 224] | PyTorch / ONNX | BSD-3-Clause | torchvision |
| MobileNetV3 (referencia edge) | ~5,4 M (Large) | [1, 3, 224, 224] | PyTorch / ONNX / TFLite | BSD-3-Clause | torchvision, TF Hub |

No se dispone de datos de rendimiento de las alternativas en el mismo hardware HTP v68 dentro de la información proporcionada, por lo que la comparación cuantitativa queda limitada a las métricas del propio ResNet-50-QC.

## Limitaciones y advertencias

- Dependencia estricta de hardware: los binarios solo funcionan en Hexagon HTP v68 con las versiones exactas de ONNX Runtime y QNN indicadas; no son portables a otras NPU o GPU.
- La variante W8A8 pierde paridad top-1 en 1 de cada 16 muestras frente a FP32; para aplicaciones sensibles a precisión conviene W8A16.
- No se publican métricas absolutas de precisión (top-1/top-5) sobre ImageNet en la información disponible, solo paridad relativa frente a FP32.
- Modelo de visión sin capacidades de texto, agentes ni tool calling; no es adecuado para tareas fuera de clasificación de imágenes.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar NOTICE y LICENSE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- El proceso de calibración y cuantización no está documentado en detalle, lo que dificulta reproducir los binarios para otros modelos o versiones de QNN.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ResNet-50-QC
- Benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repositorio
- Manifest (referenciado en la model card): MANIFEST dentro del repositorio
- Cross-NPU data: https://github.com/XylolabsInc/npu-benchmarks
- ResNet-50 torchvision: https://pytorch.org/vision/stable/models/resnet.html
