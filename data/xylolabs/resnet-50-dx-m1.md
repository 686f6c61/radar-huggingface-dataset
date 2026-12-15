# Xylolabs/ResNet-50-DX-M1

## Resumen

ResNet-50-DX-M1 es un binario DXNN v9 en precisión INT8 del modelo de clasificación de imágenes TorchVision ResNet-50 (entrenado sobre ImageNet-1K con entradas de 224x224), empaquetado por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: es una conversión y compilación de los pesos preentrenados de ResNet-50 a un grafo único que corre íntegramente en la NPU, con normalización RGB fusionada y salida de 1.000 logits de clase.

El interés práctico reside en que permite desplegar clasificación de imágenes a 464 FPS en una tarjeta M.2 DX-M1 (PCIe Gen3 x4), con 25,91 MB de binario y una latencia de 2,155 ms por fotograma en un solo flujo, lo que lo hace adecuado para inferencia de borde de alta cadencia. La paridad numérica frente a FP32 es moderada: coseno de 0,982725 sobre 40 imágenes, con coincidencia en la etiqueta ImageNet en 34 de 40 casos.

El proyecto es una iniciativa comunitaria independiente, no afiliada a DEEPX Co., Ltd., y se distribuye bajo licencia BSD-3-Clause heredada de TorchVision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual, TorchVision) compilada a grafo DXNN v9 |
| Parametros totales | no disponible (los pesos originales de ResNet-50 son ~25,6 M, dato no explicitado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (binario DXNN v9 ya cuantizado) |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause (TorchVision); los pesos preentrenados pueden estar sujetos a términos adicionales del dataset |
| Formato de pesos | DXNN v9 (binario propietario para NPU DX-M1); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-50, una red convolucional residual de 50 capas con bloques bottleneck, diseñada para clasificación de imágenes. Los pesos proceden del modelo preentrenado de TorchVision entrenado sobre ImageNet-1K a resolución 224x224. Xylolabs no ha realizado un entrenamiento nuevo: ha convertido y cuantizado esos pesos a INT8 y los ha compilado en un único grafo DXNN v9 ejecutable en la NPU DX-M1.

El grafo integra la normalización RGB dentro del propio modelo, de modo que la entrada es directamente la imagen en formato esperado por el runtime y la salida son 1.000 logits de clase. No se documenta en la información disponible el esquema de cuantización (calibración, rangos por tensor), ni datos de entrenamiento adicionales, ni técnicas de aumento o regularización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Inferencia exclusivamente en NPU DEEPX DX-M1 mediante dx-open-runtime y el driver dx-open-driver.
- Ejecución en un único grafo con normalización RGB fusionada, sin pasos de preprocesado numérico intermedios en el grafo.
- Salida de logits por clase, apta para postprocesado externo (softmax, top-k, umbrales).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de visión generativo ni de salida estructurada más allá de los logits.

## Casos de uso

- Inspección visual en línea de producción: el modelo clasifica cada pieza a 464 FPS en un solo flujo sobre una tarjeta M.2 DX-M1, lo que permite descartar defectos o categorizar producto en cintas transportadoras de alta velocidad sin saturar la CPU del host.
- Clasificación de imágenes en dispositivos de borde con presupuesto térmico y de potencia reducido: al ejecutarse íntegramente en la NPU con un binario de 25,91 MB, encaja en equipos embebidos donde no es viable una GPU.
- Filtrado y triaje de grandes volúmenes de imágenes: la latencia de 2,155 ms por fotograma permite procesar lotes masivos de capturas (vigilancia, inventario, archivo documental) y etiquetar previamente antes de un análisis más costoso.
- Automatización de inventario y logística: clasificación de productos o paquetes en cámaras de almacén, con la salida de logits integrada en un pipeline de conteo y verificación.
- Clasificación de fauna o flora en estaciones de campo: el bajo consumo de la NPU y el tamaño reducido del modelo permiten desplegar reconocimiento de especies en dispositivos alimentados por batería o panel solar.
- Control de calidad en cámaras de tráfico o aforo: categorización rápida de escenas y objetos en flujos de vídeo, con el runtime gestionando la inferencia por fotograma y el host ocupándose solo de la lógica de negocio.
- Prototipado de pipelines de visión sobre hardware DEEPX: sirve como referencia de integración de dx-open-runtime (preparación de entradas, ejecución de dx_open_rt y postprocesado con vision.py) para validar el flujo antes de portar modelos propios.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con dx_open_rt sobre dxm1-open 3.0.0, un solo flujo, 10 calentamientos y 100 ejecuciones del fotograma cero, excluyendo decodificación de imagen y postprocesado:

| Metrica | Valor |
|---|---:|
| Tamano del binario | 25,91 MB (1 grafo) |
| Throughput (un flujo) | 464,04 FPS (2,155 ms por fotograma) |
| Tiempo de firmware NPU | 1,998 ms por fotograma |
| Coseno de salida frente a FP32 (40 imagenes) | 0,982725 (34/40 etiquetas ImageNet correctas) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, top-1/top-5 sobre ImageNet completo) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 obligatoria; el binario DXNN v9 no es ejecutable en GPU, CPU ni en otras NPU.
- Tarjeta DX-M1 en formato M.2 con enlace PCIe Gen3 x4 (configuración medida en los benchmarks).
- Firmware de NPU 2.7.6 y runtime dxm1-open 3.0.0 con dx_open_rt para reproducir las cifras publicadas.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en aceleradores convencionales: el formato DXNN es específico del hardware DEEPX.
- Opciones de despliegue: dx-open-runtime con dx-open-driver; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,155 ms por fotograma y 464,04 FPS en un solo flujo según la medición del autor; no se documenta escalado multi-flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| ResNet-50-DX-M1 | no disponible (~25,6 M en el original) | 224x224 RGB | DXNN v9 INT8 | BSD-3-Clause | NPU DEEPX DX-M1 |
| TorchVision ResNet-50 (FP32) | ~25,6 M | 224x224 RGB | PyTorch / safetensors | BSD-3-Clause | GPU/CPU genéricos |
| ResNet-50 ONNX / TensorRT INT8 | ~25,6 M | 224x224 RGB | ONNX / engine | BSD-3-Clause | GPU NVIDIA |
| MobileNetV3 (referencia de borde) | ~5,4 M | 224x224 RGB | múltiples | BSD-3-Clause | CPU/GPU/NPU |

La comparativa se limita a la familia ResNet-50 y alternativas de clasificación de borde; no hay datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que no se incluyen cifras comparativas de latencia o precisión.

## Limitaciones y advertencias

- Dependencia total del hardware DEEPX DX-M1 y del runtime dx-open-runtime: no hay portabilidad a otros aceleradores.
- Precisión INT8 con paridad parcial frente a FP32 (coseno 0,982725 y 34/40 etiquetas correctas en la muestra de 40 imágenes); puede degradar en clases difíciles o dominios alejados de ImageNet.
- Sesgos heredados del entrenamiento en ImageNet-1K: sesgo de dominio, clases desbalanceadas y rendimiento inferior en imágenes fuera de distribución.
- Riesgo de clasificación errónea en escenas con oclusión, baja iluminación o resoluciones muy distintas de 224x224.
- Los pesos preentrenados de TorchVision pueden estar sujetos a términos adicionales del dataset (ver NOTICE y la licencia de TorchVision v0.29.2); revisar antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- No se documentan métricas de calibración, ni evaluación sobre ImageNet completo, ni comportamiento en multi-flujo.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo de 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los artefactos pueden no estar realmente alojados o que los metadatos están incompletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ResNet-50-DX-M1
- TorchVision ResNet-50: https://docs.pytorch.org/vision/main/models/generated/torchvision.models.resnet50.html
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia de modelos preentrenados de TorchVision: https://github.com/pytorch/vision/blob/v0.29.2/README.md#pre-trained-model-license
- BENCHMARKS.md y NOTICE: referenciados en la model card, sin URL directa disponible en la información proporcionada.
