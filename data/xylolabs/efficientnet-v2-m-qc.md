# Xylolabs/efficientnet-v2-m-QC

## Resumen

efficientnet-v2-m-QC es una compilación de binarios de contexto QNN (Qualcomm Neural Network) del modelo torchvision EfficientNetV2-M, orientada a clasificación de imágenes ImageNet-1K con entrada fija de 1x3x480x480. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y está empaquetado para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend onnxruntime-qnn.

El modelo no es un entrenamiento nuevo: es una cuantización estática W8A16 del EfficientNetV2-M de torchvision, compilada para el Hexagon HTP v68 presente en el SoC QCS6490 DragonWing. El repositorio ocupa aproximadamente 0,1 GB e incluye el binario de contexto ONNX, un fichero de evaluación y un script de ejecución.

Su relevancia radica en que ofrece una referencia reproducible de despliegue de visión por computador en hardware edge de Qualcomm, con métricas medidas (24,58 FPS, latencia mediana de 40,681 ms y similitud coseno de 0,994498 frente a FP32) que permiten evaluar el compromiso entre precisión y rendimiento en NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-M (red convolucional con bloques MBConv y Fused-MBConv, según torchvision) |
| Parametros totales | no disponible en la información proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, entrada fija 1x3x480x480) |
| Tipos de cuantizacion | W8A16 estática (pesos en 8 bits, activaciones en 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX QNN context binary (fichero `efficientnet_v2_m_w8a16_htpv68_ctx.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNetV2-M de torchvision, una red neuronal convolucional diseñada mediante búsqueda neural de arquitectura y escalado compuesto. EfficientNetV2 combina bloques Fused-MBConv en las primeras etapas y MBConv con atención squeeze-and-excitation en las posteriores, e incorpora entrenamiento con regularización progresiva. En esta publicación no se ha entrenado ningún modelo nuevo: se parte de los pesos preentrenados en ImageNet-1K de torchvision y se aplica una cuantización estática W8A16 seguida de compilación a un binario de contexto QNN para el Hexagon HTP v68.

La innovación técnica destacable es el propio pipeline de compilación: el binario resultante (79,38 MB) se ejecuta en modo `burst` sobre la NPU Hexagon del QCS6490 DragonWing, con una similitud coseno de 0,994498 respecto a la referencia FP32, lo que indica una degradación numérica muy contenida tras la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1K ni sobre etapas de RLHF o DPO, que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes ImageNet-1K con entrada fija de 1x3x480x480 píxeles.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Ejecución en modo `burst`, orientado a maximizar el rendimiento en el SoC QCS6490 DragonWing.
- Evaluación reproducible incluida en el repositorio (fichero `efficientnet_v2_m_eval.npz` y script `run_edge_vision_qc.py`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el modelo se ejecuta a 24,58 FPS sobre el QCS6490 DragonWing, lo que permite procesar vídeo o ráfagas de imágenes en tiempo casi real sin depender de la nube.
- Inspección visual en cámaras industriales o domóticas: con 40,681 ms de latencia mediana por inferencia, es adecuado para detectar categorías de objetos o defectos en líneas de producción con requisitos de baja latencia.
- Clasificación de contenido en dispositivos móviles o embebidos: al ocupar 79,38 MB el binario cuantizado, cabe en memoria de sistemas con recursos limitados y evita el envío de imágenes a servidores externos.
- Prototipado de pipelines de visión en hardware Qualcomm: el repositorio incluye script de ejecución y fichero de evaluación, lo que facilita validar el flujo onnxruntime-qnn antes de integrar modelos propios.
- Benchmarking de cuantización W8A16 en NPU: la métrica de similitud coseno (0,994498 frente a FP32) sirve como referencia para comparar el impacto de distintas estrategias de cuantización en el mismo SoC.
- Sistemas de vigilancia o conteo de objetos en cámaras IP con SoC QCS6490: la combinación de 24,58 FPS y bajo consumo de la NPU permite desplegar clasificación continua en dispositivos alimentados por batería o PoE.
- Filtrado previo en pipelines de visión más complejos: usar el clasificador como etapa rápida en NPU para descartar o priorizar imágenes antes de enviarlas a modelos más costosos.

## Benchmarks y rendimiento

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 79.38 MB | 24.58 FPS | 40.681 ms | 0.994498 |

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x480x480). No se han publicado en la información disponible resultados de benchmarks estándar como ImageNet top-1/top-5 accuracy.

## Requisitos de hardware

- VRAM/memoria: el binario de contexto ocupa 79,38 MB; el repositorio completo, aproximadamente 0,1 GB.
- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para ejecución en CPU genérica: el binario es un contexto QNN específico para Hexagon.
- Despliegue: onnxruntime con el proveedor onnxruntime-qnn; el script de ejemplo usa `hf download` para obtener el repositorio y `run_edge_vision_qc.py` para la inferencia.
- Latencia y throughput medidos: 40,681 ms de latencia mediana y 24,58 FPS en el hardware indicado, en modo `burst`.
- No se dispone de datos de consumo energético ni de rendimiento en otros SoC Qualcomm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet-v2-m-QC (este) | no disponible | 1x3x480x480 | 24,58 FPS, 40,681 ms en QCS6490; coseno 0,994498 vs FP32 | BSD-3-Clause | Hugging Face (Xylolabs/efficientnet-v2-m-QC) |
| EfficientNetV2-M (torchvision, FP32) | no disponible en la información | 1x3x480x480 | no disponible | BSD-3-Clause | torchvision |
| Otras cuantizaciones QNN de clasificadores de imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento de alternativas comparables en el mismo hardware, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de visión exclusivamente: no procesa texto ni tiene capacidades lingüísticas, de razonamiento o de tool calling.
- Entrada fija de 1x3x480x480: no admite resoluciones arbitrarias sin recompilar o redimensionar previamente.
- Binario específico para Hexagon HTP v68 (QCS6490 DragonWing): no es portable a otras NPU, GPU o CPU sin un nuevo proceso de compilación QNN.
- La cuantización W8A16 introduce una degradación numérica frente a FP32 (similitud coseno de 0,994498), que puede afectar a clases difíciles o poco representadas.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que no se puede evaluar el impacto real en accuracy.
- Sesgos: al derivar de EfficientNetV2-M entrenado en ImageNet-1K, hereda los sesgos de dicho dataset (clases sesgadas hacia categorías occidentales y objetos cotidianos).
- Riesgo de clasificación errónea en dominios fuera de distribución (imágenes médicas, industriales específicas, etc.) sin fine-tuning previo.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; debe conservarse el aviso de copyright y el fichero NOTICE.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-v2-m-QC
- EfficientNetV2-M en torchvision: https://pytorch.org/vision/stable/models/efficientnetv2.html
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la información proporcionada
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
