# shadow-cann/hispark-modelzoo-shufflenetv2

## Resumen

ShuffleNetV2 es una red neuronal convolucional ligera para clasificación de imágenes, aquí distribuida como espejo del catálogo HiSpark ModelZoo de HiSilicon y publicada bajo el identificador `shadow-cann/hispark-modelzoo-shufflenetv2`. El modelo está orientado a despliegue en NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) sobre OpenHarmony y Linux, con artefactos ya compilados en formato `.om` en lugar de pesos en PyTorch o ONNX pese a que el repositorio lo etiqueta como framework PyTorch.

Se trata de un clasificador de 2,271 M de parámetros y 0,298 GFLOPs con entrada de 224x224, lo que lo sitúa en la gama de modelos de visión muy ligeros aptos para dispositivos con recursos limitados. El repositorio ocupa 0,1 GB y fue creado el 27 de marzo de 2026, actualizándose por última vez el 29 de diciembre de 2026.

Su relevancia es acotada: la propia model card indica que el modelo "solo es para estudio" (学习), por lo que funciona como referencia de compilación y evaluación en el ecosistema HiSilicon más que como un modelo listo para producción. No hay evidencia de licencia explícita para el modelo envasado, aunque se enlaza la licencia de PyTorch Vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera ShuffleNetV2 (canal shuffle + convoluciones 1x1, sin cuellos de botella de coste elevado) |
| Parametros totales | 2,271 M (2.271M segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: modelo de vision con entrada fija de 224x224 |
| Tipos de cuantizacion | A8W8 (int8 pesos y activaciones) y FP16 en los artefactos `.om` compilados |
| Idiomas soportados | zh (etiquetado del repositorio); el modelo no procesa texto, la etiqueta hace referencia al idioma de la model card |
| Licencia | no disponible para el modelo; se enlaza la licencia de PyTorch Vision v0.14.0 como referencia |
| Formato de pesos | `.om` compilado (ONNX/模型编译 para NPU); etiquetas del repositorio incluyen ONNX y PyTorch, pero no hay pesos originales publicados |

Datos adicionales de la ficha: entrada 224x224, computo 0,298 GFLOPs, plataformas soportadas OpenHarmony y Linux.

## Arquitectura y entrenamiento

ShuffleNetV2 es una arquitectura convolucional ligera propuesta en el artículo original de ShuffleNetV2, diseñada bajo dos principios prácticos: evitar la fragmentación excesiva del ancho de canal y reducir las operaciones element-wise (sumas y multiplicaciones directas) que dominan el coste en memorias de bajo ancho de banda. La construcción típica combina bloques con un camino de identidad y un camino compuesto por convolución 1x1, convolución de profundidad separable y otra convolución 1x1, seguidos de un operador de *channel shuffle* que mezcla los canales entre grupos.

No hay en la información disponible datos sobre el conjunto de entrenamiento, número de tokens o imágenes, composición del dataset, técnicas de regularización, destilación ni procesos de ajuste con RLHF o DPO. Se trata de una compilación del modelo de referencia de PyTorch Vision (la licencia enlazada corresponde a `pytorch/vision` v0.14.0) hacia el toolchain de HiSilicon, con artefactos en tres configuraciones: `shufflenetv2_3403_svp_nnn_此文件仅供学习评估.om` (A8W8), `shufflenetv2_dlite_3403_nnn_此文件仅供学习评估.om` (FP16) y `ShuffleNetV2_610_SVPNN_此文件仅供学习.om` (A8W8). No se documenta ningún mecanismo de decodificación especulativa, atención lineal ni optimización de inferencia más allá de la cuantización.

## Capacidades

- Clasificación de imágenes RGB de 224x224 en clases genéricas (la etiqueta de la ficha indica "分类", clasificación).
- Inferencia optimizada para NPU HiSilicon en dos configuraciones de precisión: int8 (A8W8) y FP16.
- Despliegue sobre OpenHarmony y Linux con los binarios `.om` ya compilados.
- No soporta texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modalidad de visión generativa ni de "thinking mode": no genera descripciones, solo etiquetas de clase.
- No se documentan capacidades multilingües más allá de la etiqueta `zh` del repositorio.
- Compatibilidad de plataforma limitada a los chips indicados (Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610); no hay build para CUDA, ROCm ni x86.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU HiSilicon: el modelo ofrece 0,298 GFLOPs y 2,271 M de parámetros, lo que permite ejecutar clasificación de cuadros a resolución 224x224 con muy poca memoria, encajando en los presupuestos de los SoC Hi3516CV610 orientados a cámaras IP y electrodomésticos conectados.
- Referencia de compilación y evaluación del toolchain HiSpark ModelZoo: el repositorio incluye tres artefactos `.om` con distintas combinaciones de cuantización (A8W8 y FP16) y target (SVP_NNN y NNN), útiles para validar la cadena de conversión de PyTorch a `.om` de HiSilicon.
- Filtrado previo de imágenes en cámaras para OpenHarmony: al requerir solo 0,1 GB de repositorio y una entrada fija de 224x224, puede actuar como etapa de descarte rápido antes de ejecutar modelos más pesados en el mismo dispositivo.
- Prototipado de pipelines de visión en Linux sobre Hi3403V100: los desarrolladores pueden usar la variante FP16 `dlite_3403_nnn` para comprobar el rendimiento de la NPU antes de cuantizar a A8W8.
- Docencia e investigación sobre redes ligeras: la model card declara explícitamente que es un modelo "solo para estudio", por lo que es adecuado para analizar el impacto de la cuantización int8 frente a FP16 en un backbone de referencia.
- Validación de cuantización: comparar la salida del artefacto A8W8 frente al FP16 permite medir la degradación de precisión introducida por la cuantización en el flujo de compilación, con la advertencia de que no se publican métricas de precisión para esta compilación.
- Benchmark de operadores en NPU: por su tamaño reducido y arquitectura conocida, sirve como carga de trabajo mínima para medir latencias de las unidades SVP_NNN en los SoC citados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La ficha no incluye precisión top-1, top-5, latencias, throughput ni comparativas con otros backbones en los SoC Hi3403V100 o Hi3516CV610. Las cifras disponibles se limitan a las métricas estructurales (2,271 M de parámetros, 0,298 GFLOPs, entrada 224x224).

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: no disponible de forma explícita. En el rango típico de un backbone ShuffleNetV2 de ~2,3 M de parámetros, los pesos en int8 ocupan aproximadamente 2,3 MB y en FP16 unos 4,5 MB, a los que hay que añadir las activaciones intermedias y el coste fijo del runtime NPU; estas cifras son una estimación, no un dato publicado.
- GPU recomendadas: no aplica. El repositorio no incluye pesos ni build para CUDA; los artefactos `.om` están compilados para NPU HiSilicon.
- Cabe en GPU de consumo: no disponible. No hay evidencia de que los `.om` puedas ejecutarse en tarjetas gráficas comerciales (RTX 4090, RTX 3090, etc.) ni de que exista un export a ONNX funcional en el repositorio, pese a la etiqueta `onnx`.
- Plataformas de despliegue: NPU Hi3403V100 en modo SVP_NNN y NNN, y Hi3516CV610 en modo SVPNN; sistemas operativos OpenHarmony y Linux.
- Opciones de runtime: el runtime nativo de HiSilicon para ficheros `.om`; no hay instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de visión de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShuffleNetV2 (este repo, build HiSilicon) | 2,271 M; 0,298 GFLOPs | Imagen 224x224 | no disponible en la ficha | no disponible (referencia: PyTorch Vision v0.14.0) | Solo binarios `.om` para NPU HiSilicon |
| ShuffleNetV2 de PyTorch Vision de referencia | Objeto de la misma arquitectura; número no confirmado en la ficha | Imagen 224x224 | no disponible en la ficha | BSD-3-Clause (referencia enlazada) | Pesos PyTorch en torchvision; no idéntico a este build |
| Otras redes ligeras del catálogo HiSpark (móviles de visión) | no disponible en la ficha | No disponible | no disponible | no disponible | Solo binarios `.om` |

La comparación se limita a la arquitectura original y a la referencia de la licencia enlazada; no hay datos en la ficha sobre modelos comparables de la misma familia dentro del catálogo HiSilicon.

## Limitaciones y advertencias

- Uso declarado solo para estudio: la model card indica en varios ficheros "此文件仅供学习" / "此文件仅供学习评估" ("este archivo es solo para estudio / evaluación"). No está pensado como artefacto para producción.
- Licencia del modelo no disponible: no se publica una licencia propia; solo se enlaza la licencia de PyTorch Vision v0.14.0 como referencia. La situación legal para uso comercial debe confirmarse con el proveedor.
- Ausencia de métricas: sin resultados de precisión (top-1/top-5), sin validación sobre datasets, sin latencias. No se puede estimar el error de clasificación ni la degradación de la cuantización A8W8.
- Dependencia de hardware propietario: los pesos están solo en `.om`, formato del compilador de HiSilicon, y solo funcionan en los SoC indicados. No hay garantía de compatibilidad con otros NPU, GPU o CPU.
- Sesgos y dominio desconocidos: al no documentarse el dataset de entrenamiento no se pueden enumerar sesgos de clase, de género ni de dominio. El modelo de referencia hereda los sesgos de los datasets de ImageNet, pero no hay constancia explícita de ello en esta ficha.
- Sin multilingualidad activa: la etiqueta `zh` describe el idioma de la documentación, no una capacidad del modelo; el modelo no procesa texto.
- Riesgo de rotura de enlaces: la licencia y el repositorio upstream se referencian mediante enlaces a GitCode y a GitHub Pages; conviene conservar copias locales si se depende de ellos.
- Tamaño de entrada fijo de 224x224: cualquier imagen de otra resolución requiere preprocesado externo, y no se documenta el pipeline de normalización usado.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-shufflenetv2
- Portal card (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lrj29lr0v000
- Repositorio upstream (HiSpark ModelZoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/ShuffleNetV2
- Licencia de referencia (PyTorch Vision v0.14.0): https://github.com/pytorch/vision/blob/v0.14.0/LICENSE
