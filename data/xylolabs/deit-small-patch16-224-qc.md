# Xylolabs/deit-small-patch16-224-QC

## Resumen

`Xylolabs/deit-small-patch16-224-QC` es una compilación cuantizada del modelo de clasificación de imágenes `facebook/deit-small-patch16-224` (Data-efficient Image Transformer, DeiT-Small) orientada a la NPU Hexagon de Qualcomm. El autor, Xylolabs, distribuye los binarios de contexto QNN (QNN context binaries) en formato ONNX para su ejecución mediante `onnxruntime-qnn`, con una build estática W8A16 y entrada fija de 1x3x224x224 píxeles.

El modelo resuelve clasificación de imágenes sobre ImageNet-1K (1000 clases) en dispositivos edge con acelerador Hexagon HTP, evitando la inferencia en CPU/GPU genérica. Su relevancia radica en que permite desplegar un transformer de visión en hardware Qualcomm de bajo consumo con un throughput medido de 44,12 FPS y 22,664 ms de latencia mediana en un QCS6490 DragonWing (HTP v68), con una similitud coseno de 0,989880 frente al modelo FP32 original.

La arquitectura subyacente es un Vision Transformer (ViT) destilado mediante el esquema de destilación de DeiT, con parches de 16x16 y resolución de 224x224. El repositorio ocupa 0,1 GB e incluye los binarios compilados, un script de ejecución (`run_edge_vision_qc.py`) y un fichero de evaluación (`deit-small-patch16-224_eval.npz`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Small, patch 16x16, resolución 224x224) |
| Parametros totales | no disponible (el modelo base DeiT-Small tiene ~22 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estática (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas ImageNet-1K en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QNN context binary, `_w8a16_htpv68_ctx.onnx`) |

## Arquitectura y entrenamiento

El modelo base es `facebook/deit-small-patch16-224`, un Vision Transformer de la familia DeiT (Data-efficient Image Transformers). DeiT introduce un token de destilación que permite entrenar transformers de visión con menor coste computacional que ViT original, aprovechando la supervisión de un modelo profesor (RegNet) durante el entrenamiento. La entrada se divide en parches de 16x16 píxeles sobre imágenes de 224x224, que se proyectan linealmente y se procesan mediante bloques de self-attention y MLP.

La versión distribuida por Xylolabs no es un reentrenamiento, sino una compilación cuantizada del modelo base para el Hexagon Tensor Processor (HTP v68) de Qualcomm, con cuantización estática W8A16 (pesos en 8 bits, activaciones en 16 bits). El proceso de compilación genera binarios de contexto QNN que se ejecutan a través del backend `onnxruntime-qnn`. No se proporcionan en la información disponible detalles sobre el dataset de calibración usado para la cuantización ni sobre el pipeline exacto de conversión.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K (1000 clases) con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Hexagon HTP v68 mediante `onnxruntime-qnn`.
- Ejecución en modo `burst` en hardware QCS6490 DragonWing.
- Evaluación reproducible mediante el script `run_edge_vision_qc.py` y el fichero `deit-small-patch16-224_eval.npz`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente discriminativo de visión.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el modelo se ejecuta sobre el Hexagon HTP v68 con 44,12 FPS y 22,664 ms de latencia mediana, adecuado para aplicaciones de cámara en tiempo real en hardware QCS6490 o similar.
- Sistemas de visión embebida en robótica o drones: la entrada fija 1x3x224x224 y el bajo consumo del HTP permiten integrar clasificación de escenas o reconocimiento de objetos en plataformas con presupuesto térmico y energético limitado.
- Preprocesado de pipelines de visión en cámaras inteligentes: clasificación previa de fotogramas para filtrar o enrutar imágenes antes de etapas más costosas (detección, segmentación o modelos generativos).
- Prototipado de aplicaciones de clasificación ImageNet en entornos Qualcomm: el repositorio incluye script de evaluación y fichero `.npz` de referencia, lo que facilita validar la precisión (cosine 0,989880 frente a FP32) antes de integrar en producción.
- Control de calidad industrial con cámaras fijas: clasificación de piezas o defectos en líneas de producción donde el hardware disponible es un SoC Qualcomm con NPU Hexagon.
- Investigación en cuantización y despliegue en NPU: el par (modelo FP32 de referencia, build W8A16 QNN) sirve como caso de estudio para medir degradación de precisión y rendimiento en HTP v68.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 43.27 MB | 44.12 FPS | 22.664 ms | 0.989880 |

No se han publicado en la información disponible resultados de benchmarks estándar de ImageNet (top-1/top-5 accuracy) para esta build cuantizada; el único dato de fidelidad numérica es la similitud coseno frente al modelo FP32.

## Requisitos de hardware

- VRAM/memoria: el binario de contexto ocupa 43,27 MB; el repositorio completo, 0,1 GB.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (probado en QCS6490 DragonWing). No está pensado para GPU de escritorio ni para CPU genérica.
- GPU recomendadas: no aplica; el acelerador es la NPU Hexagon, no una GPU NVIDIA/AMD.
- Cabe en hardware consumer/edge: sí, en SoCs Qualcomm con Hexagon HTP v68 (por ejemplo, QCS6490). No se especifican otros SoCs compatibles en la información disponible.
- Opciones de despliegue: `onnxruntime` con backend `onnxruntime-qnn` (instalación vía `pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`), ejecutando `run_edge_vision_qc.py` con el binario `_w8a16_htpv68_ctx.onnx`.
- Latencia y throughput: 22,664 ms de latencia mediana y 44,12 FPS en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/deit-small-patch16-224-QC | no disponible (DeiT-Small ~22 M en el base) | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, ONNX QNN | Build W8A16 para Hexagon HTP v68; 44,12 FPS en QCS6490 |
| facebook/deit-small-patch16-224 | ~22 M (aprox., no confirmado en la información) | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, PyTorch | Modelo base FP32 sin cuantizar; referencia de precisión |
| Otros ViT/DeiT cuantizados para edge | no disponible | 224x224 típicamente | no aplica | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada, más allá de la similitud coseno de 0,989880 frente al modelo FP32 base.

## Limitaciones y advertencias

- Modelo puramente discriminativo de visión: no genera texto, no soporta tool calling, agentes ni capacidades multilingües.
- Entrada fija 1x3x224x224: no admite resoluciones variables ni lotes arbitrarios sin recompilación del binario QNN.
- Dependencia fuerte de hardware: la build está compilada para Hexagon HTP v68 (QCS6490 DragonWing); no se garantiza compatibilidad con otras versiones de HTP u otros SoCs Qualcomm.
- Precisión numérica degradada respecto a FP32 (cosine 0,989880); no se documenta el impacto en top-1/top-5 accuracy de ImageNet en la información disponible.
- Sesgos heredados del modelo base DeiT-Small entrenado en ImageNet-1K: sesgos de representación de clases y dominio limitado a las 1000 categorías de ImageNet.
- Riesgo de clasificación errónea en imágenes fuera de distribución o con clases no presentes en ImageNet-1K.
- Licencia Apache-2.0 heredada de `facebook/deit-small-patch16-224`; se debe consultar el fichero `NOTICE` del repositorio para atribuciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/deit-small-patch16-224-QC
- Modelo base: https://huggingface.co/facebook/deit-small-patch16-224
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/deit-small-patch16-224-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/deit-small-patch16-224-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
