# qualcomm/Swin-Small

## Resumen

Swin-Small es un modelo de visión por computador de tipo backbone transformer jerárquico, publicado por Qualcomm en su repositorio de Hugging Face como parte de Qualcomm AI Hub Models. Se trata de una exportación optimizada del Swin-Small original de torchvision (basado en el paper "Swin Transformer: Hierarchical Vision Transformer using Shifted Windows", arXiv:2103.14030), preparada para su despliegue en dispositivos Qualcomm (Snapdragon, Dragonwing y QCS) mediante los runtimes ONNX, QNN_DLC y TFLite.

El modelo clasifica imágenes del dataset ImageNet a resolución 224x224 y también puede emplearse como backbone para tareas visuales más complejas (detección, segmentación, etc.). Su relevancia radica en que ofrece artefactos ya compilados y perfilados para NPU de Qualcomm, con latencias de inferencia de entre 5 y 66 ms según chipset y precisión, lo que facilita la integración en aplicaciones móviles y de borde (edge) sin necesidad de exportar el modelo desde cero.

Cuenta con 50,4 millones de parámetros, un tamaño en float de 193 MB (52,5 MB en cuantización w8a16) y una licencia permisiva BSD-3-Clause, lo que lo hace adecuado tanto para prototipado como para despliegue comercial en Android y dispositivos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (vision transformer jerárquico con shifted windows) |
| Parametros totales | 50,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 224x224 píxeles) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo base), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

Swin-Small es un transformer de visión jerárquico que introduce el mecanismo de "shifted windows": la autoatención se calcula dentro de ventanas locales que se desplazan entre capas, lo que reduce la complejidad computacional respecto a un ViT estándar y permite construir representaciones multiescala. La implementación de referencia procede de `torchvision.models.swin_transformer` y el checkpoint incluido está entrenado sobre ImageNet, según indica la model card.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste fino con RLHF/DPO (no aplica en un modelo de clasificación de imágenes). La innovación destacable de esta publicación concreta no es arquitectónica, sino de despliegue: Qualcomm ha compilado y perfilado el modelo con Qualcomm AI Hub Workbench para ejecutarlo en la NPU de sus chipsets, ofreciendo variantes en float y w8a16 con métricas de latencia y memoria pico por dispositivo.

## Capacidades

- Clasificación de imágenes del dataset ImageNet a 224x224 píxeles.
- Uso como backbone para modelos visuales de mayor complejidad (detección de objetos, segmentación, clasificación fine-tuned).
- Ejecución acelerada en NPU de chipsets Qualcomm (Snapdragon, Dragonwing, QCS) mediante ONNX, QNN_DLC o TFLite.
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada propias, dispositivo y runtime objetivo) usando la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo "thinking", visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en aplicaciones Android: el modelo puede integrarse en apps móviles para etiquetar fotos del usuario (categorías ImageNet) con latencias de 5-23 ms en NPU de Snapdragon 8 Elite o 8 Gen 1, sin depender de la nube.
- Backbone para fine-tuning en tareas de visión específicas: al ser un Swin-Small estándar de torchvision, se puede reentrenar la cabeza de clasificación con un dataset propio (por ejemplo, defectos industriales) y reexportar con Qualcomm AI Hub Models para el dispositivo objetivo.
- Inspección visual en el borde (edge) industrial: sobre chipsets Dragonwing (QCS8550, IQ-8275, IQ-9075) el modelo corre en 11-17 ms en w8a16, lo que permite clasificar piezas en cadenas de producción sin enviar imágenes a un servidor.
- Detección temprana en cámaras inteligentes: usando Swin-Small como extractor de características en un pipeline de detección o segmentación, se aprovecha la NPU del SoC para procesar fotogramas en tiempo real.
- Prototipado rápido en Qualcomm AI Hub Workbench: los artefactos preexportados (ONNX, QNN_DLC, TFLite) permiten validar latencia y memoria en dispositivos reales alojados antes de adquirir hardware.
- Sistemas de recomendación visual o moderación de contenido en dispositivos con Snapdragon X Elite/X2 Elite: con 6-15 ms por inferencia en float, se puede clasificar contenido en portátiles Windows on ARM de forma local.
- Benchmarking de pipelines de cuantización: la disponibilidad de variantes float y w8a16 con métricas publicadas por chipset lo convierte en una referencia útil para comparar el impacto de la cuantización en precisión y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet, MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente incluye métricas de rendimiento de inferencia (latencia y memoria pico) por chipset y precisión. Extracto representativo:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 6,057 | 0 - 300 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 5,335 | 1 - 291 | NPU |
| Snapdragon X2 Elite | ONNX | float | 6,326 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 14,991 | 101 - 101 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 22,586 | 0 - 411 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 15,049 | 1 - 5 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 5,065 | 0 - 344 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 13,118 | 53 - 53 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 27,838 | 1 - 4 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 65,763 | 0 - 538 | NPU |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 193 MB en float y 52,5 MB en w8a16 para los pesos; la memoria pico medida en dispositivo oscila entre 1 MB y 538 MB según chipset y precisión.
- GPU/acceleradores recomendados: NPU integrada en Qualcomm Snapdragon 8 Elite, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550, QCS8450, QCS6490, Q-8750, Q-7790 y Q-6690.
- Cabe en hardware de consumo: sí, en móviles y portátiles con los SoC Qualcomm citados; no se proporcionan datos para GPUs de escritorio (RTX 4090, A100, H100) en la información disponible.
- Opciones de despliegue: ONNX Runtime (con QAIRT 2.51), Qualcomm QNN (QNN_DLC) y TFLite; exportación personalizada mediante la librería `qualcomm/ai-hub-models` (v0.70.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: 5-23 ms por inferencia en float en los chipsets más recientes y 5-66 ms en w8a16, según la tabla de rendimiento publicada; el throughput no se detalla explícitamente, pero a ~5 ms por imagen equivale a unas 200 imágenes por segundo en el chipset más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swin-Small (Qualcomm) | 50,4 M | Imagen 224x224 | Latencia 5-66 ms en NPU Qualcomm (sin métricas de precisión publicadas) | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| Swin-Small (torchvision) | ~50 M | Imagen 224x224 | Precisión ImageNet publicada en torchvision (no incluida aquí) | BSD-3-Clause | torchvision |
| ViT-Base/16 (referencia) | ~86 M | Imagen 224x224 | No disponible en esta ficha | Apache 2.0 (según implementación) | Múltiples |
| ResNet-50 (referencia CNN) | ~25 M | Imagen 224x224 | No disponible en esta ficha | BSD-3-Clause (torchvision) | Múltiples |

La comparativa se limita a alternativas de la misma categoría (backbones de clasificación de imágenes); no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de precisión no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado sobre ImageNet, hereda los sesgos de dicho dataset (clases limitadas a 1.000 categorías, desequilibrios demográficos y de dominio).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas o poco calibradas fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; su entrada está restringida a imágenes de 224x224 píxeles y su salida a las clases de ImageNet salvo fine-tuning.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar los términos de los artefactos preexportados y de Qualcomm AI Hub Workbench, que pueden tener condiciones adicionales de uso.
- Caveats para producción: las métricas publicadas son de latencia y memoria en dispositivos Qualcomm concretos, no de precisión; el repo ocupa 18,7 GB por incluir múltiples artefactos exportados; la versión de QAIRT (2.51) y ONNX Runtime (1.30.0) debe coincidir con la del entorno de despliegue; el modelo no incluye preprocesado de imagen, que debe implementarse aparte (redimensionado, normalización ImageNet).
- El modelo se distribuye como backbone/clasificador, no como solución llave en mano: para casos de uso reales suele requerir fine-tuning o integración en pipelines mayores.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Swin-Small
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/swin_small
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (v0.70.0, Swin-Small): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/swin_small
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer: https://arxiv.org/abs/2103.14030
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
