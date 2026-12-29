# tysirai/RadImageNet-ResNet50

## Resumen

tysirai/RadImageNet-ResNet50 es un encoder de imágenes médicas publicado por TysirAI que expone el backbone ResNet-50 preentrenado sobre RadImageNet como modelo alojado (hosted) para extracción de características (`image-feature-extraction`) en el dominio de neuroimagen (`medical/brain/embedding`). El modelo recibe una imagen y devuelve un vector de 2048 dimensiones correspondiente a la salida del pooling global promedio de la red, listo para usarse como entrada de una sonda lineal u otro clasificador.

Los pesos proceden de la publicación oficial del proyecto RadImageNet (Mei et al., 2022), preentrenado con aproximadamente 1,35 millones de imágenes anotadas de TC, resonancia magnética y ecografía que cubren 3 modalidades, 11 anatomías y 165 etiquetas patológicas. TysirAI reempaqueta esos pesos (`ResNet50.pt`, con las claves `backbone.0` a `backbone.7` renombradas a las de un `torchvision.resnet50`), los publica en formato safetensors y los sirve a través de la librería `tysirai`.

Su relevancia es práctica: ofrece un extractor de características radiológicas generalista con licencia MIT para código y pesos, sin necesidad de descargar y preprocesar manualmente el checkpoint original ni replicar el pipeline de inferencia del repositorio de los autores. Con 23.561.152 parámetros y un repositorio de 0,1 GB, es ligero y desplegable en GPU de consumo, aunque su uso declarado está restringido a investigación, no a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) con pooling global promedio |
| Parametros totales | 23.561.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 x 224 píxeles RGB) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documenta perfiles de cuantización) |
| Idiomas soportados | no aplica (modelo de visión sin componentes de texto) |
| Licencia | MIT (código y pesos); datos de entrenamiento: RadImageNet (disponible bajo solicitud, términos no indicados) |
| Formato de pesos | safetensors (empaquetado como modelo hosted de TysirAI; el original es `ResNet50.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de `torchvision` (23,5 millones de parámetros), usada como encoder: la salida de `features` es el resultado del pooling global promedio, un tensor de 2048 valores por imagen (`Tensor(B, F)`). Previo al backbone, el modelo aplica un redimensionado bilineal a 224 x 224 y un escalado `(x - 127.5) / 127.5`, siguiendo el cuaderno `pytorch_example.ipynb` de los autores originales en lugar de las medias y desviaciones de ImageNet. La entrada se toma en RGB y se redimensiona con Pillow; para cortes en escala de grises (el mismo valor en los tres canales) el orden de canales es indiferente.

El preentrenamiento se realizó sobre RadImageNet, un conjunto de aproximadamente 1,35 millones de imágenes anotadas que abarca TC, resonancia magnética y ecografía, 11 anatomías y 165 etiquetas patológicas, incluida patología neurológica. No se documenta en la información disponible si el ajuste incluyó fases posteriores de clasificación, RLHF u otras técnicas, ni la composición exacta por modalidad o el número de tokens o épocas. TysirAI verifica la fidelidad del grafo publicado frente al `Backbone` del cuaderno original (los primeros 9 hijos de una `resnet50` de torchvision con los mismos pesos) sobre un conjunto de 8 imágenes sintéticas, con tolerancia absoluta de 0,0001 y relativa de 0 en la salida `features`. El SHA-256 del checkpoint original es `08629f7e7bd3e29b8ee9522ca3f65ce4d010a7ddf74f0ea3c7e3f3d0bbab0734`.

## Capacidades

- Extracción de características de imágenes médicas: devuelve un vector de 2048 dimensiones por imagen a partir de la salida del pooling global promedio.
- Preentrenamiento multimodal en imagen radiológica: TC, resonancia magnética y ecografía, con 11 anatomías y 165 etiquetas patológicas en el conjunto de entrenamiento.
- Encoder para aprendizaje por transferencia: la model card indica que se puede añadir un clasificador mediante una sonda lineal (receta `probe/1`), por lo que sirve como backbone congelado o como base para ajuste fino.
- Entrada de imagen RGB redimensionada a 224 x 224 con escalado `(x - 127.5) / 127.5`; compatible con cortes en escala de grises.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni procesamiento de audio o vídeo.
- No es un modelo multilingüe ni tiene componente lingüístico: la salida es únicamente numérica.

## Casos de uso

- Clasificación de patología cerebral por sonda lineal: extraer las características de 2048 dimensiones de cortes de resonancia magnética o TC y entrenar un clasificador lineal sobre ellas; el preentrenamiento en RadImageNet (que incluye patología neurológica) reduce la necesidad de datos etiquetados frente a un backbone entrenado en ImageNet.
- Triaje y mejora de flujos de lectura radiológica: usar los embeddings como señal de similitud para agrupar o priorizar estudios de TC, resonancia magnética y ecografía según su parecido con casos previamente revisados.
- Recuperación de imágenes médicas (image retrieval): indexar los vectores de 2048 dimensiones de un archivo de estudios y buscar casos análogos por distancia coseno o euclídea para casos de referencia o control de calidad.
- Detección liviana de anomalías y estudios de deriva: dado su tamaño (23,5 millones de parámetros), se despliega en GPU de consumo y puede ejecutarse en laboratorio para estudiar cambios de distribución en series de neuroimagen.
- Investigación en aprendizaje por transferencia: comparar el efecto de un backbone preentrenado en datos radiológicos frente a uno de ImageNet en tareas downstream, usando la receta de sonda lineal documentada.
- Extracción de características en pipelines de preprocesado: generar embeddings por lotes de un conjunto de estudios para servir como entrada a modelos posteriores de segmentación, agrupamiento o búsqueda.
- Prototipado académico: el repositorio ocupa 0,1 GB y la interfaz es una única llamada `model(images=images)`, por lo que es adecuado para demostraciones y cuadernos de investigación sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la prueba de fidelidad del repackaging: con tolerancia absoluta de 0,0001 y relativa de 0 en `features`, la salida coincide con la del `Backbone` del `pytorch_example.ipynb` original sobre 8 imágenes sintéticas. No consta ninguna evaluación sobre AUC, exactitud, sensibilidad o especificidad en tareas clínicas, ni comparativas numéricas con otros backbones.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) los 23,561 millones de parámetros ocupan en torno a 94 MB, con algo más para activaciones y el búfer de lotes; en fp16 aproximadamente la mitad (≈47 MB de pesos). Cifras estimadas a partir del recuento de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA, por ejemplo A100, H100 o L4 para servicio de alta concurrencia; con un tamaño de modelo tan reducido no se requiere memoria de centro de datos.
- Cabe sin problemas en GPU de consumo (RTX 3090, RTX 4090, RTX 3060) y en muchas GPUs integradas, dado que el modelo ronda los cientos de MB en memoria con cuantización en fp16 o int8.
- Opciones de despliegue: la ruta principal es la librería `tysirai` con la referencia `hf://tysirai/RadImageNet-ResNet50@v1`; al tratarse de pesos safetensors equivalentes a un `torchvision.resnet50`, también puede servirse con TorchServe, Triton o un servidor FastAPI y desplegarse con ONNX Runtime o TensorRT tras exportación.
- Latencia y throughput estimados: no disponibles; no se publican mediciones. Por el tamaño del backbone es esperable una latencia por debajo de los 10 ms por imagen en GPU de gama alta en lotes, pero esta afirmación no está respaldada por datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50 | 23.561.152 | Imagen 224 x 224 RGB, salida 2048 | RadImageNet (≈1,35 M de imágenes TC/RM/eco) | MIT (código y pesos) | Hugging Face (hosted TysirAI), 39 descargas |
| RadImageNet ResNet-50 original (BMEII-AI) | 23,5 M aprox. (misma red) | Imagen 224 x 224, backbone sin capa de clasificación | RadImageNet | MIT (repositorio de código; la model card no cita otra licencia para los pesos) | GitHub / PyTorch, descarga manual del checkpoint |
| Lab-Rasool/RadImageNet | no disponible en la información proporcionada | no disponible | RadImageNet | no disponible en la información proporcionada | Hugging Face |
| ResNet-50 de torchvision (ImageNet-1k) | 25,5 M (clasificador incluido) | Imagen 224 x 224, salida 1000 clases | ImageNet-1k | BSD-3-Clause para el código; pesos bajo licencia de distribución de ImageNet | Amplia, integrado en torchvision |

La comparación con el RadImageNet original es casi de identidad: el repackaging de TysirAI reutiliza los mismos pesos y la misma normalización, con la diferencia de la interfaz hosted y la conversión a safetensors. Frente a un ResNet-50 de ImageNet, la ventaja esperada es una representación más específica de radiología (3 modalidades y 165 etiquetas patológicas), aunque no hay datos de benchmarks publicados que lo cuantifiquen. El modelo de Lab-Rasool usa una normalización distinta (media y desviación de ImageNet, según la model card de TysirAI) y no se dispone de ficha detallada para comparar parámetros ni rendimiento.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "research use only; not for diagnosis". No debe emplearse para decisiones clínicas ni como dispositivo médico.
- Riesgo de sesgo desconocido: no se documenta la composición demográfica, por edad, sexo, fabricante de equipo o institución del conjunto RadImageNet, ni cómo afecta a las representaciones.
- Riesgo de alucinación en sentido amplio: el modelo no genera texto, pero sus embeddings pueden inducir clasificadores con falsos positivos o negativos si se entrenan con datos escasos o no representativos; no hay métricas publicadas de sensibilidad o especificidad.
- Preprocesado estricto: el grafo aplica su propio redimensionado bilineal a 224 x 224 y un escalado `(x - 127.5) / 127.5`. Si se reutilizan los pesos fuera de la librería `tysirai`, hay que replicar exactamente ese pipeline, porque el checkpoint original se entrenó con lectura BGR (OpenCV) y el grafo servido trabaja en RGB.
- Licencia de los datos: aunque código y pesos son MIT, los términos de uso del conjunto RadImageNet no están indicados en el repositorio y su acceso es bajo solicitud, lo que puede condicionar la redistribución o el uso comercial derivado.
- Madurez del proyecto: el modelo se creó el 25 de diciembre de 2026, la última actualización es del 29 de diciembre de 2026, acumula 39 descargas y 0 "likes", y la librería `tysirai` no forma parte del ecosistema estándar de Hugging Face; debe validarse la estabilidad de la API antes de integrarla en producción.
- Sin clasificador incluido: es un encoder, no un clasificador. Cualquier predicción clínica requiere entrenar una sonda lineal o una cabeza downstream adicional.
- Ausencia de benchmarks clínicos: no hay evaluación en tareas como glioma, meningioma o clasificación de modalidad, por lo que no es posible afirmar su superioridad frente a un ResNet-50 de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Paper: Mei et al., "RadImageNet: An Open Radiologic Deep Learning Research Dataset for Effective Transfer Learning", Radiology: Artificial Intelligence 4(5): e210315, 2022: https://doi.org/10.1148/ryai.210315
- Código y pesos originales: https://github.com/BMEII-AI/RadImageNet
- Ejemplo e imagen de muestra (meningioma): https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Licencias de las muestras: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Modelo relacionado en Hugging Face: https://huggingface.co/Lab-Rasool/RadImageNet
