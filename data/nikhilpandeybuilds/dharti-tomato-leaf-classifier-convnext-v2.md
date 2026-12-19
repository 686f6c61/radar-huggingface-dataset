# NikhilPandeyBuilds/dharti-tomato-leaf-classifier-convnext-v2

## Resumen

`dharti-tomato-leaf-classifier-convnext-v2` es un modelo de clasificacion de imagenes publicado por el usuario NikhilPandeyBuilds en Hugging Face. Por el identificador y la arquitectura declarada (ConvNeXt), el modelo esta orientado a la clasificacion de hojas de tomate, presumiblemente para deteccion de enfermedades o estres foliar, aunque la model card no lo documenta de forma explicita.

El modelo se distribuye en formato safetensors con la libreria `transformers` y el pipeline `image-classification`, con 27.827.818 parametros de pesos completos y un tamano de repositorio de aproximadamente 0,1 GB. La model card es la plantilla generada automaticamente por Hugging Face y no contiene informacion sustantiva sobre entrenamiento, datos, licencia ni evaluacion.

Su relevancia es limitada en el estado actual: se trata de un checkpoint pequeno, con cero descargas y cero likes en el momento de la consulta, y sin documentacion que permita evaluar su calidad o sus condiciones de uso. Resulta util unicamente como referencia de un experimento de clasificacion de imagenes basado en ConvNeXt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (clasificacion de imagenes) |
| Parametros totales | 27.827.818 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Libreria | transformers |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del Hub es ConvNeXt, una red convolucional pura propuesta en el paper "A ConvNet for the 2020s" (arXiv:1910.09700, referenciado en las etiquetas). ConvNeXt moderniza la ResNet tradicional incorporando decisiones de diseno propias de los transformers de vision, como kernels grandes (7x7 en la primera etapa), normalizacion LayerNorm en lugar de BatchNorm, funciones de activacion GELU y un esquema de downsample basado en capas separadas.

No se dispone de informacion sobre el procedimiento de entrenamiento: ni el numero de imagenes, ni la composicion del dataset, ni si se partio de un checkpoint preentrenado de ConvNeXt (por ejemplo, el modelo base preentrenado en ImageNet-1k o ImageNet-22k) y se aplico un ajuste fino posterior. Tampoco consta el uso de tecnicas de aumento de datos, regularizacion o ajuste de hiperparametros. La model card no aporta ningun detalle al respecto.

## Capacidades

- Clasificacion de imagenes: el pipeline declarado es `image-classification`, por lo que el modelo produce etiquetas de clase a partir de una imagen de entrada.
- Dominio probable: hojas de tomate, segun el identificador del modelo; se desconoce el conjunto exacto de clases (por ejemplo, sano frente a distintas enfermedades).
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingues (es un modelo de vision).
- No dispone de modo de razonamiento, vision generativa, audio ni ninguna otra capacidad especial documentada.

## Casos de uso

- Clasificacion de hojas de tomate en campo: el modelo puede recibir una imagen de una hoja y devolver una etiqueta de clase. Es adecuado por su tamano reducido (~28 millones de parametros), que permite inferencia en dispositivos con recursos limitados.
- Prototipado de sistemas de diagnostico agricola: sirve como punto de partida para un pipeline que capture imagenes con un movil o una camara Raspberry Pi y consulte el modelo para obtener una etiqueta preliminar.
- Filtrado previo en inventarios de cultivo: si el conjunto de clases incluye estados sanitarios, puede usarse para separar imagenes que requieren revision humana de las que no.
- Integracion en aplicaciones web de bajo coste: el checkpoint de 0,1 GB cabe en memoria de CPU y puede servirse con la API de `transformers` o con un endpoint compatible del Hub.
- Investigacion comparativa de arquitecturas convolucionales: sirve como ejemplo reproducible de un ajuste fino de ConvNeXt para una tarea de clasificacion de imagenes de dominio especifico.
- Base para ajuste fino adicional: al estar en formato safetensors y cargarse con `transformers`, puede reentrenarse sobre un dataset propio de hojas de tomate etiquetadas.
- Educacion y demostraciones: util para mostrar el flujo completo de publicacion de un modelo de clasificacion de imagenes en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 110 MB en fp32 (27,8 millones de parametros x 4 bytes), alrededor de 56 MB en fp16 y unos 28 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: `transformers` (con `pipeline("image-classification")`), ONNX Runtime tras exportacion, TorchScript, y servidores compatibles con el Hub. No consta soporte directo en llama.cpp ni en Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Para un ConvNeXt de ~28 millones de parametros en una GPU moderna se espera una latencia de decenas de milisegundos por imagen en fp16, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas genericas de clasificacion de imagenes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dharti-tomato-leaf-classifier-convnext-v2 | 27,8 M | no aplica | no disponible | Hugging Face |
| ConvNeXt-Tiny (ImageNet-1k) | ~28 M | no aplica | CC BY 4.0 (referencia) | Hugging Face |
| ResNet-50 (ImageNet-1k) | ~25,6 M | no aplica | BSD-3 (referencia) | Hugging Face |
| ViT-Base (ImageNet-1k) | ~86 M | no aplica | Apache 2.0 (referencia) | Hugging Face |

El modelo de este analisis tiene un tamano de parametros equivalente a ConvNeXt-Tiny, por lo que su coste computacional es comparable al de esa familia. No hay datos que permitan afirmar que su precision sea superior o inferior a la de los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre la distribucion del dataset de entrenamiento ni sobre posibles sesgos por iluminacion, fondo, variedad de tomate o condiciones de captura.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en imagenes fuera de distribucion (por ejemplo, hojas de otras especies o tomas con poca luz).
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin componente linguistico.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el Hub, por lo que no se puede asumir permiso de uso comercial. Es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Caveat importante para produccion: la model card es la plantilla generada automaticamente y no documenta clases, datos de entrenamiento ni metricas. No hay evidencia publicada de su precision, por lo que no deberia usarse en produccion sin una evaluacion propia sobre un conjunto de validacion representativo.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se especifican las clases de salida; el uso requiere inspeccionar la configuracion del checkpoint para conocer `id2label`.

## Enlaces

- Hugging Face: https://huggingface.co/NikhilPandeyBuilds/dharti-tomato-leaf-classifier-convnext-v2
- Paper de ConvNeXt: https://arxiv.org/abs/1910.09700
- Repositorio de ConvNeXt (referencia): https://github.com/facebookresearch/ConvNeXt
- Documentacion de `transformers` para clasificacion de imagenes: https://huggingface.co/docs/transformers/tasks/image_classification
