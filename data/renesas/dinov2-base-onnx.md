# Renesas/DINOv2-Base-ONNX

## Resumen

DINOv2-Base-ONNX es una exportación del backbone auto-supervisado DINOv2 (ViT-Base) de Meta AI, publicada por Renesas para su despliegue sobre la plataforma embebida R-Car X5H con acelerador NPU NPX6. El repositorio no contiene un clasificador: el modelo emite un tensor `last_hidden_state` de embeddings de imagen, pensado como entrada para cabezas de clasificación, segmentación, recuperación o agrupamiento ajustadas aguas abajo.

El modelo conserva la arquitectura ViT-Base original de 86 millones de parámetros y se distribuye como un único artefacto ONNX en FP32 que la cadena de herramientas MWMX de Renesas convierte automáticamente a INT8 en tiempo de compilación. La resolución de entrada configurada en el subgrafo es 518×518 píxeles, coherente con el preentrenamiento de DINOv2.

Su relevancia es fundamentalmente de despliegue: demuestra la viabilidad de ejecutar un transformer de visión auto-supervisado en silicio automotriz de bajo consumo, con latencias medidas en hardware real (entre 271 y 451 ms según el número de núcleos de IA), lo que lo convierte en una referencia útil para quien planifique inferencia de embeddings visuales en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base), auto-supervisado DINOv2 |
| Parametros totales | 86M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3×518×518) |
| Tipos de cuantizacion | FP32 en el ONNX publicado; INT8 por auto-cast de la toolchain MWMX en compilación |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32), archivo `fp32/dinov2_base_model_int8_fromHF_fp32.onnx` |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tamaño Base (ViT-Base), heredado de `facebook/dinov2-base`. DINOv2 se entrena de forma auto-supervisada combinando destilación de un modelo profesor con pérdidas de auto-destilación e imágenes aumentadas, sin etiquetas de clase. El resultado es un extractor de características genérico cuyos embeddings lineales funcionan bien en tareas visuales diversas sin ajuste fino extenso. Renesas no ha reentrenado ni modificado los pesos: la aportación del repositorio es la conversión a ONNX y la validación sobre su NPU.

El pipeline de despliegue es el elemento técnico diferencial. El ONNX en FP32 se compila con la herramienta MWMX, que inserta nodos de cuantización y descuantización (Q/DQ) y convierte a INT8 automáticamente; no se publica un archivo INT8 separado. En la partición de grafo reportada, 318 de 320 nodos se ejecutan en la NPU (99,4 %) y solo 2 caen a la CPU. La configuración del subgrafo fija `input_resolution: [1, 3, 518, 518]` y lote de tamaño 1.

## Capacidades

- Extracción de embeddings de imagen: produce un tensor `last_hidden_state` a partir de una imagen de entrada.
- Base para clasificación lineal o k-NN sobre características congeladas.
- Base para cabezas de segmentación semántica o de profundidad ajustadas aguas abajo.
- Recuperación visual (image retrieval) y búsqueda por similitud en espacios de embeddings.
- Agrupamiento (clustering) y deduplicación de imágenes.
- Detección de anomalías visuales mediante distancia al centroide de embeddings de referencia.
- Inferencia en el borde sobre NPU NPX6 del SoC R-Car X5H, con ejecución INT8.
- No soporta tool calling, agentes, generación de texto ni entrada multimodal de lenguaje.

## Casos de uso

- Control de calidad industrial en línea de producción: el modelo genera embeddings de cada pieza captada por cámara y un clasificador ligero compara la distancia al centroide de piezas correctas para detectar defectos; encaja porque la inferencia corre en el propio SoC del equipo, sin enviar imágenes a la nube.
- Recuperación de imágenes en archivos locales: se indexan embeddings de una fototeca y se responde a consultas por similitud visual; la ventana fija de 518×518 y el lote 1 simplifican el despliegue en dispositivos con memoria limitada.
- Segmentación asistida en sistemas de asistencia a la conducción: los embeddings del backbone alimentan una cabeza de segmentación ajustada para carril y obstáculos, aprovechando la validación del modelo sobre silicio automotriz R-Car X5H.
- Deduplicación de datasets visuales: se calculan embeddings de un corpus de imágenes y se agrupan por similitud para eliminar duplicados antes del entrenamiento de otros modelos.
- Detección de anomalías en inspección de paneles o PCB: se entrena un modelo de una clase sobre embeddings normales y se marca como anomalía lo que se aleja del manifold aprendido.
- Indexación visual en dispositivos de vigilancia: el modelo embebe fotogramas clave en el propio dispositivo y solo transmite vectores, reduciendo ancho de banda y preservando privacidad.
- Prototipado de pipelines de visión en embebido: sirve como referencia reproducible para medir latencia y partición NPU/CPU antes de portar modelos propios a la plataforma.

## Benchmarks y rendimiento

Rendimiento medido en hardware R-Car X5H con el runtime MWMX (lote 1, precisión INT8 auto-cast):

| Runtime | Núcleos IA | Latencia (ms) | Throughput (fps) |
|---|---|---|---|
| MWMX | 1 | 530,035 | no disponible |
| MWMX | 12 | 321,912 | no disponible |
| ONNX Runtime + Renesas EP | 1 | 451,443 | 2,2 |
| ONNX Runtime + Renesas EP | 12 | 271,338 | 3,7 |

Desglose de ONNX Runtime + Renesas EP (informe de pruebas del 30-09-2026):

| Núcleos IA | Inferencia NPU (ms) | NPU % | CPU + overhead % | Paquete portable solo NPU (ms) |
|---|---|---|---|---|
| 1 | 449,585 | 99,6 % | 0,4 % | 528,402 |
| 12 | 268,613 | 99,0 % | 1,0 % | 260,76 |

Partición de grafo: 320 nodos totales, 318 en NPU y 2 en CPU con Q/DQ insertados (99,4 % / 0,6 %). No se han publicado resultados de precisión (exactitud) en la información disponible; la propia model card indica que la calidad de un backbone de embeddings debería medirse con tareas aguas abajo (k-NN, retrieval) o por similitud con la referencia FP32, y que esto aún no se ha medido. Tampoco se han publicado resultados de benchmarks estándar (ImageNet k-NN, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: placa Renesas R-Car X5H con NPU NPX6-48K; el modelo no está pensado para GPU de propósito general.
- Software imprescindible: runtime MWMX de Renesas (o ONNX Runtime con el Execution Provider de Renesas v2.1.0 / MWMX 2.2 ENG4).
- Memoria: el repositorio ocupa 0,3 GB; el ONNX FP32 de 86M parámetros ronda los 350 MB, y la ejecución INT8 reduce la huella de pesos a aproximadamente un cuarto.
- VRAM en GPU: no disponible; no se han publicado requisitos para CUDA. Al ser un ONNX estándar, podría ejecutarse en GPU mediante ONNX Runtime, pero no hay cifras publicadas.
- Opciones de despliegue alternativas: llama.cpp y Ollama no aplican (no es un modelo de lenguaje); vLLM y TGI tampoco. ONNX Runtime es la vía portable fuera de la NPU.
- Latencia: 271 ms por inferencia con 12 núcleos de IA y 451 ms con 1 núcleo en ONNX Runtime; con MWMX, 322 ms y 530 ms respectivamente. La model card advierte que 12 núcleos no siempre baten a 1 en modelos pequeños, porque el overhead de CPU domina.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Renesas/DINOv2-Base-ONNX | 86M | 3×518×518 | ONNX FP32 (INT8 en compilación) | Apache 2.0 | NPU NPX6 (R-Car X5H), ONNX Runtime |
| facebook/dinov2-base | 86M | 3×518×518 | PyTorch (safetensors) | Apache 2.0 | GPU/CPU vía PyTorch |
| facebook/dinov2-small | 22M | 3×518×518 | PyTorch | Apache 2.0 | GPU/CPU vía PyTorch |
| facebook/dinov2-large | 300M | 3×518×518 | PyTorch | Apache 2.0 | GPU/CPU vía PyTorch |

La diferencia frente a los pesos originales de Meta no está en la arquitectura ni en la calidad esperada, sino en el empaquetado ONNX y la validación sobre NPU automotriz. Los datos de precisión comparativa entre esta exportación y el original FP32 no están publicados.

## Limitaciones y advertencias

- No es un clasificador: no devuelve logits de clase; usarlo como tal produce resultados incorrectos.
- No se han publicado métricas de exactitud ni comparación de embeddings contra la referencia FP32, por lo que el impacto de la cuantización INT8 en la calidad no está cuantificado.
- La resolución de entrada está fijada a 518×518 y el lote a 1; no se documenta soporte de otras resoluciones o lotes mayores.
- El rendimiento reportado es específico de R-Car X5H y del runtime MWMX; extrapolar esas cifras a otro hardware no es válido.
- DINOv2 puede heredar sesgos presentes en los datos de preentrenamiento de Meta AI; no se documenta ningún análisis de sesgo en este repositorio.
- Sin capacidades lingüísticas ni multimodales de texto; el campo de idiomas no aplica.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de las dependencias del runtime de Renesas, que no se detallan en la model card.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/DINOv2-Base-ONNX
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Renesas (sitio corporativo): https://www.renesas.com/en
- Renesas, productos: https://www.renesas.com/en/products
- Renesas Electronics en Wikipedia: https://en.wikipedia.org/wiki/Renesas_Electronics
