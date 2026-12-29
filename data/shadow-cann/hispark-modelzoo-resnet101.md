# shadow-cann/hispark-modelzoo-resnet101

## Resumen

ResNet101 es una red neuronal convolucional de la familia ResNet, publicada en este repositorio como un paquete de modelos precompilados para las unidades de procesamiento neuronal (NPU) HiSilicon Hi3403V100. El modelo se distribuye en formato `.om` (modelo compilado de HiSilicon) en dos variantes: una cuantizada en A8W8 para el bloque SVP_NNN y otra en FP16 para el bloque NNN. Resuelve tareas de clasificación de imágenes con una entrada fija de 224x224 píxeles.

La relevancia de este repositorio no está en la arquitectura en sí, sino en su empaquetado: permite desplegar un clasificador de imágenes sobre placas con NPU Hi3403V100 bajo OpenHarmony y Linux sin necesidad de recompilar el modelo. El repositorio ocupa 0,5 GB y no presenta descargas ni valoraciones en el momento de la consulta.

El modelo cuenta con 44,496 millones de parámetros y un coste de 15,686 GFLOPs por inferencia, según los datos de la model card. La documentación del autor indica explícitamente que el paquete es solo para aprendizaje y evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con aprendizaje residual (ResNet101, 101 capas) |
| Parametros totales | 44,496 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224x224) |
| Tipos de cuantizacion | A8W8 y FP16 |
| Idiomas soportados | zh (etiqueta del repositorio) |
| Licencia | no disponible (referencia a la licencia de torchvision v0.14.0) |
| Formato de pesos | .om (modelo compilado HiSilicon), etiqueta ONNX en el repositorio |
| Entrada | 224x224 |
| Cómputo por inferencia | 15,686 GFLOPs |
| Plataformas | OpenHarmony, Linux |
| Aceleradores objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN |
| Framework de origen | PyTorch |

## Arquitectura y entrenamiento

ResNet101 es una red convolucional profunda que introduce conexiones residuales directas para evitar la pérdida de información y mitigar el desvanecimiento y la explosión del gradiente, lo que permite entrenar redes de más de 100 capas. La familia ResNet incluye variantes de 18, 34, 50, 101 y 152 capas; esta ficha corresponde a la de 101 capas, con 44,496 M de parámetros y 15,686 GFLOPs para una entrada de 224x224.

No se indica en la información disponible el conjunto de datos concreto de entrenamiento, el número de tokens o épocas, ni si hubo etapas de ajuste fino. La model card remite al repositorio upstream de HiSpark modelzoo y a la licencia de torchvision v0.14.0 como referencia de origen. La innovación técnica del paquete reside en la compilación del grafo a `.om` para los bloques NNN y SVP_NNN del Hi3403V100, con dos precisiones de ejecución: A8W8 (activaciones y pesos de 8 bits) y FP16.

## Capacidades

- Clasificación de imágenes con entrada de 224x224 píxeles.
- Ejecución sobre NPU Hi3403V100 en los modos NNN y SVP_NNN.
- Dos precisiones de inferencia intercambiables (A8W8 y FP16) según el compromiso entre coste y precisión.
- Despliegue en OpenHarmony y Linux.
- Generación de texto: no disponible.
- Tool calling o function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no aplica más allá de la etiqueta de idioma `zh` del repositorio.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Clasificación de imágenes en dispositivos OpenHarmony: el modelo se ejecuta como `.om` directamente sobre la NPU Hi3403V100, por lo que puede integrarse en aplicaciones de placa sin añadir un runtime de PyTorch.
- Control de calidad en línea de fabricación: con una entrada fija de 224x224 y 15,686 GFLOPs por inferencia, es viable clasificar piezas en cámara industrial a ritmo constante.
- Clasificación de documentos escaneados: uso de la variante FP16 para preservar precisión en un escenario donde la latencia no es crítica.
- Prototipado sobre placa: la variante A8W8 reduce el coste de memoria y cómputo para validar pipelines de visión en entornos con recursos limitados.
- Evaluación de la NPU Hi3403V100: el par de modelos A8W8 y FP16 sirve para medir la degradación de precisión introducida por la cuantización de 8 bits.
- Base para transferencia de aprendizaje: aunque el paquete está orientado a inferencia, la referencia a torchvision v0.14.0 permite reconstruir el modelo con la librería `torchvision.models.resnet101` para entrenar o ajustar sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador obligatorio: NPU HiSilicon Hi3403V100, en los bloques SVP_NNN o NNN según la variante.
- VRAM estimada: no disponible; el despliegue se realiza sobre NPU, no sobre GPU, y la tarjeta no informa del consumo de memoria.
- GPU recomendadas: no aplica para el artefacto `.om`; para la versión PyTorch de origen (ResNet101) los 44,496 M de parámetros implican del orden de 178 MB en FP32 y unos 89 MB en FP16 solo para pesos.
- Compatibilidad con GPU de consumo: el artefacto publicado no está destinado a GPU; la versión PyTorch equivalente sí cabe con holgura en cualquier tarjeta de consumo moderna.
- Opciones de despliegue: runtime de HiSilicon para `.om` sobre OpenHarmony y Linux; para la versión PyTorch, vLLM, llama.cpp, Ollama o TGI no son aplicables a un modelo de visión de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet101 (este paquete) | 44,496 M | 224x224 fija | .om | no disponible (ref. torchvision v0.14.0) | Hugging Face y HiSpark modelzoo |
| ResNet50 | no disponible en la información | 224x224 fija | no disponible | no disponible | no disponible |
| ResNet18 | no disponible en la información | 224x224 fija | no disponible | no disponible | no disponible |
| ResNet152 | no disponible en la información | 224x224 fija | no disponible | no disponible | no disponible |

La model card únicamente menciona las variantes de 18, 34, 50, 101 y 152 capas de la familia ResNet. No se dispone de datos de parámetros, licencia ni rendimiento de las otras variantes en la información proporcionada.

## Limitaciones y advertencias

- Uso comercial: la model card indica que el paquete es solo para aprendizaje y evaluación ("仅供学习评估"), por lo que no está autorizado para producción sin confirmación del titular.
- Licencia: no está declarada en el repositorio; la única referencia es la licencia de torchvision v0.14.0, cuyo alcance sobre este empaquetado no se especifica.
- Alcance de tarea: el modelo cubre únicamente clasificación de imágenes con entrada de 224x224; no soporta texto, audio, detección sobre resolución arbitraria ni tareas generativas.
- Dependencia de hardware: los artefactos `.om` solo son ejecutables en NPU Hi3403V100; no funcionan en GPU genérica ni en CPU sin recompilación.
- Sesgos y alucinación: no hay evaluación publicada en la información disponible; cabe esperar los sesgos propios de un clasificador entrenado sobre un dataset de clasificación genérico no documentado en este repositorio.
- Datos ausentes: no se documentan el dataset de entrenamiento, las métricas de precisión ni la degradación exacta introducida por A8W8.
- El repositorio tiene 0 descargas y 0 valoraciones, sin evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-resnet101
- Model card del portal HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lunk8m5ogk00
- Repositorio upstream HiSpark modelzoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/ResNet101
- Referencia de licencia (torchvision v0.14.0): https://github.com/pytorch/vision/blob/v0.14.0/LICENSE
