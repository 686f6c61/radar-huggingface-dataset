# shadow-cann/hispark-modelzoo-inceptionv3

## Resumen

InceptionV3 es una red neuronal convolucional (CNN) para clasificacion de imagenes, publicada en este repositorio como espejo del HiSpark Model Zoo de HiSilicon para plataformas con NPU (Ascend/Hi3403V100, Hi3516CV610) y sistemas OpenHarmony y Linux. El modelo original procede de la familia Inception de Google y se distribuye aqui en formato compilado `.om` (Offline Model) especifico para el runtime NNN/SVP_NNN de HiSilicon, no en PyTorch ni safetensors.

Su relevancia es de nicho: no es un modelo de lenguaje ni un modelo generalista, sino un artefacto de inferencia para despliegue en dispositivos empotrados con acelerador de vision, con 23,817 millones de parametros (23,817 M) y 11,511 GFLOPs por inferencia a 299x299. El autor indica que los archivos son "solo para aprendizaje y evaluacion" (仅供学习评估), lo que limita su uso a propositos formativos o de validacion de pipelines.

La ficha describe el modelo tal como aparece en el repositorio; no hay informacion sobre entrenamiento, benchmarks ni licencia explicita en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN InceptionV3 (convolucional con modulos Inception, convoluciones factorizadas y clasificadores auxiliares) |
| Parametros totales | 23,817 M (23,817 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision; entrada de imagen 299x299) |
| Tipos de cuantizacion | A8W8 (int8 activaciones y pesos) y FP16, segun archivo `.om`; cuantizacion de PyTorch no disponible |
| Idiomas soportados | zh (etiqueta del repositorio); no aplica a la tarea de clasificacion |
| Licencia | no disponible en el repositorio; referencia a licencia de `torchvision` v0.14.0 |
| Formato de pesos | `.om` compilado para NPU HiSilicon (no hay safetensors ni GGUF) |
| Entrada | Imagen 299x299 |
| Coste computacional | 11,511 GFLOPs |
| Frameworks | PyTorch (origen), runtime NNN/SVP_NNN de HiSilicon |
| Sistemas operativos | OpenHarmony, Linux |
| Aceleradores soportados | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |

## Arquitectura y entrenamiento

InceptionV3 es una red convolucional profunda basada en bloques Inception modulares. Su innovacion principal es la factorizacion de convoluciones (convoluciones 3x3 descompuestas en 1x3 y 3x1, y convoluciones 7x7 descompuestas en bloques 7x1 y 1x7), junto con clasificadores auxiliares que inyectan gradientes en capas intermedias durante el entrenamiento y se descartan en inferencia. El modelo acepta imagenes de 299x299 píxeles y produce un vector de probabilidades sobre las clases de ImageNet en su version original.

Los metadatos del repositorio no indican el numero de tokens, la composicion del dataset, ni si hubo RLHF/DPO (no aplica a un clasificador de imagenes). Tampoco se documenta el proceso de entrenamiento ni la procedencia exacta de los pesos originales. Los archivos `.om` incluidos son modelos compilados para el runtime NNN de HiSilicon en dos precisiones: A8W8 (int8) para Hi3403V100 SVP_NNN e Hi3516CV610 SVPNNN, y FP16 para Hi3403V100 NNN. El repositorio no contiene pesos en formato PyTorch ni scripts de conversion.

## Capacidades

- Clasificacion de imagenes en la tarea ImageNet (1000 clases) a partir de entradas de 299x299 píxeles.
- Extraccion de caracteristicas visuales mediante las capas convolucionales InceptionV3 (utilizable como backbone en pipelines de vision).
- Inferencia en dispositivos con NPU HiSilicon (Hi3403V100 y Hi3516CV610) mediante runtime NNN/SVP_NNN.
- Ejecucion en OpenHarmony y Linux.
- Dos variantes de precision: int8 (A8W8) y FP16, para equilibrar memoria y exactitud.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision multimodal, audio ni modo de pensamiento (etiquetas think no documentadas).
- No dispone de capacidades multilingues en el sentido de NLP; la etiqueta `zh` del repositorio no implica procesamiento de lenguaje.

## Casos de uso

- Clasificacion de imagenes en camaras empotradas con Hi3516CV610: el modelo `.om` A8W8 cabe en el NPU de bajo consumo y permite etiquetar fotogramas en el dispositivo sin conexion a la nube.
- Validacion de pipelines de compilacion ONNX/OM en OpenHarmony: el repositorio sirve como ejemplo de referencia para verificar que el runtime NNN carga y ejecuta correctamente un modelo convolucional clasico.
- Prototipado academico de clasificacion de imagenes: el modelo de 23,817 M de parametros a 11,511 GFLOPs es adecuado para laboratorios que quieran reproducir resultados de InceptionV3 en hardware Hisilicon.
- Extraccion de embeddings visuales para busqueda por similitud: las caracteristicas de las capas finales de la CNN pueden usarse como vector descriptor en sistemas de recuperacion de imagenes en dispositivos.
- Filtrado y organizacion de galerias en dispositivos OpenHarmony: clasificacion automatica de fotos por categoria sin necesidad de servidor.
- Evaluacion comparativa de cuantizacion A8W8 frente a FP16: los dos archivos de Hi3403V100 permiten medir la perdida de exactitud al pasar de FP16 a int8 en un dispositivo real.
- Control de calidad o inspeccion visual en linea de produccion: integracion como clasificador en un sistema de vision industrial basado en Hi3403V100 SVP_NNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de exactitud (top-1/top-5) ni latencias medidas para los archivos `.om`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita. Con 23,817 M de parametros, el modelo en FP16 ocuparia aproximadamente 47,6 MB en pesos y algo mas en activaciones; en int8 (A8W8) unos 23,8 MB en pesos. La memoria total depende del runtime NNN y de los buffers de activacion de 299x299.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU HiSilicon, no para CUDA.
- Cabe en hardware empotrado (no en consumer GPU): aceleradores Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610.
- Opciones de despliegue: runtime NNN/SVP_NNN de HiSilicon sobre OpenHarmony y Linux. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InceptionV3 (este repo, `.om` HiSilicon) | 23,817 M | 299x299 | no aplica | no disponible (ref. torchvision v0.14.0) | NPU HiSilicon, OpenHarmony/Linux |
| InceptionV3 (torchvision v0.14.0) | 27,16 M aprox. | 299x299 | no aplica | BSD-3-Clause | PyTorch, GPU/CPU |
| ResNet-50 (torchvision) | 25,56 M | 224x224 | no aplica | BSD-3-Clause | PyTorch, GPU/CPU |
| MobileNetV2 (torchvision) | 3,47 M | 224x224 | no aplica | BSD-3-Clause | PyTorch, GPU/CPU |

Nota: los valores de parametros de los modelos de `torchvision` son los publicados por la libreria; no se dispone de datos comparativos de exactitud ni de latencia en este repositorio. La comparacion de parametros entre el `.om` de HiSilicon y la version original de PyTorch debe tomarse con cautela, ya que el conteo reportado en la ficha (23,817 M) podria incluir capas auxiliares o metadatos de compilacion no aclarados en la model card.

## Limitaciones y advertencias

- Uso restringido: el autor indica explicitamente que los archivos son "solo para aprendizaje y evaluacion" (仅供学习评估 / 仅供学习). No se documenta autorizacion para uso comercial en produccion.
- Licencia no disponible en el repositorio; solo se aporta una referencia a la licencia de `torchvision` v0.14.0, lo que no constituye una licencia del modelo compilado.
- Modelo especifico de NPU HiSilicon: no es ejecutable en GPU NVIDIA, CPU generica ni en runtimes estandar de Hugging Face.
- Sin benchmarks ni metricas: no hay datos de exactitud top-1/top-5 ni de latencia para validar el rendimiento en los aceleradores soportados.
- Sin documentacion de entrenamiento: no se describe el dataset, la composicion, ni el proceso de conversion a `.om`, lo que dificulta la reproducibilidad.
- Atributos de sesgo no documentados: al ser un clasificador ImageNet heredado de InceptionV3, arrastra los sesgos y limitaciones de las clases de ImageNet, pero no hay informacion especifica en la ficha.
- Clasificacion limitada a las clases de ImageNet: no es un modelo generativo, no soporta texto, preguntas ni instrucciones; cualquier uso fuera de clasificacion visual requerira fine-tuning y recompilacion a `.om`.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones de baja confianza en imagenes fuera de dominio, sin mecanismo de abstratio documentado.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,4 GB; se trata de un espejo con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-inceptionv3
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lrj1rnm92000
- Repositorio upstream (GitCode HiSpark Model Zoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/InceptionV3
- Referencia de licencia: https://github.com/pytorch/vision/blob/v0.14.0/LICENSE
