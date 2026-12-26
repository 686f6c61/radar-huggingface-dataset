# tysirai/ResNet50-CIFAR-10

## Resumen

`tysirai/ResNet50-CIFAR-10` es una réplica de grafos computacionales publicada por TysirAI que expone, como modelo alojado (hosted) para la tarea `image-classification`, una ResNet-50 entrenada sobre CIFAR-10 por Eduardo Dadalto (usuario `edadaltocg` en Hugging Face). No entrena pesos nuevos: la grafo de ejecución descarga `pytorch_model.bin` del repositorio original `edadaltocg/resnet50_cifar10` en el commit `057f6b2e8bfe5330818f3478389e87d7721bbb3a` y verifica su SHA-256, por lo que las preguntas sobre calidad, datos y rendimiento se responden por referencia a ese modelo.

Es una variante adaptada de la ResNet-50 de He et al. (CVPR 2016, arXiv:1512.03385) para entradas de 32x32 píxeles: la primera convolución es 3x3 con *stride* 1 y se elimina el *max pooling* inicial, lo que reduce la submuestreo agresivo que la red original asume para entradas de 224x224. La salida es un vector de logits de diez clases (CIFAR-10) y, opcionalmente, probabilidades y etiqueta predicha.

Su relevancia es la de una referencia reproducible y ligera (unos 23,5 millones de parámetros, entrenamiento desde cero sobre 50.000 imágenes de 32x32) para pipelines de clasificación de imágenes de baja resolución y para comparar implementaciones: la tarjeta reporta una fidelidad de logits de 0,0e+00 frente a una red construida según el código original sobre 8 imágenes sintéticas. No obstante, el repositorio de TysirAI ocupa 0.0 GB, no tiene descargas ni *likes* y depende de una librería (`tysirai`) aún no publicada en su versión estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), adaptada a 32x32: primera convolución 3x3, stride 1, sin max pooling inicial |
| Parametros totales | No disponible en la informacion proporcionada (ResNet-50 estandar: ~25,6 M; la variante CIFAR suele rondar 23,5 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen redimensionada a 32 y recorte central a 32) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las "clases" de salida son las 10 categorias de CIFAR-10) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento: no declarada ("none stated") |
| Formato de pesos | PyTorch (`pytorch_model.bin`) alojado externamente en `edadaltocg/resnet50_cifar10`; el repo de TysirAI solo contiene el grafo (safetensors listado en tags, tamano 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clasica basada en bloques residuales con *bottleneck* (1x1, 3x3, 1x1) y conexiones de identidad. Respecto a la ResNet-50 de ImageNet, el *stem* se modifica para 32x32: convolución 3x3 con *stride* 1 en lugar de 7x7 con *stride* 2, y ausencia de *max pooling*, de modo que se preserva la resolución espacial en las primeras capas. La entrada se preprocesa redimensionando a 32 (interpolación bilineal), recorte central a 32 y normalización según el `config.json` del repositorio original.

El entrenamiento corresponde al modelo original de Eduardo Dadalto, publicado en `edadaltocg/resnet50_cifar10` y en el proyecto `edadaltocg/detectors`, sobre el conjunto CIFAR-10 (50.000 imágenes de entrenamiento y 10.000 de test, 10 clases, 32x32). La tarjeta no documenta número de épocas, composición del dataset, hiperparámetros, aumentos de datos ni el uso de técnicas como RLHF (no aplicable en visión). Una caveat relevante está explícitamente declarada: el script de entrenamiento del autor (`scripts/train.py`) valida sobre el split de test de CIFAR-10 y selecciona el *checkpoint* con mejor precisión en ese split, por lo que la precisión reportada está sesgada al alza.

La aportación propia de TysirAI es la reempaquetación como nodo de grafo (`cls.HubTimmClassifier@1`) con una interfaz tipada de entrada `images` y salidas `cls:logits` (`Tensor(B, C)`), `cls:probs` y `cls:label` (`Tensor(B) int64`), ambas opcionales. La fidelidad numérica se comprueba con tolerancias `atol=0.001`, `rtol=0` sobre `fidelity` y 8 imágenes sintéticas de 32x32; la tarjeta reporta coincidencia exacta (0,0e+00) frente a una red reconstruida según el código original.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10: `airplane`, `automobile`, `bird`, `cat`, `deer`, `dog`, `frog`, `horse`, `ship`, `truck` (no listadas en la tarjeta, inferibles por el dataset).
- Entrada de imagen en formato "image"; salida por lote (`B`) con logits `Tensor(B, C)` y, opcionalmente, probabilidades `cls:probs` y etiqueta predicha `cls:label`.
- Inferencia sobre imágenes de baja resolución (32x32); es necesario redimensionar y recortar en el *preprocesado* previo.
- Capacidad de ejecución remota ("hosted"): el modelo se carga con `tysirai.load("hf://tysirai/ResNet50-CIFAR-10@v1")` y el grafo resuelve los pesos en el repositorio externo en un commit fijo.
- No se documenta en la información proporcionada: detección de objetos, segmentación, OCR, *tool calling*, capacidades de agentes, razonamiento multi-paso, capacidades multilingües, audio o visión generalista.
- Capacidad de verificación de integridad: el grafo comprueba el SHA-256 del `pytorch_model.bin` descargado.

## Casos de uso

- Clasificación rápida de conjuntos de imágenes de etiquetas únicas a baja resolución: el modelo consumiría lotes (`images` -> `cls:label`) para etiquetar miniaturas de 32x32 en pipelines de filtrado o triaje, con la salvedad de que las 10 clases quedan restringidas al vocabulario de CIFAR-10.
- Reproduccion de experimentos de investigacion sobre CIFAR-10: sirve como referencia fija (commit `057f6b2e`) para comparar splittings de datos, preprocesado o implementaciones de ResNet-50, ya que la fidelidad de logits frente al código original es de 0,0e+00 en el conjunto sintético.
- Validacion de infraestructura de grafos y reproducibilidad: al verificar el SHA-256 y resolver los pesos por commit, es adecuado para probar despliegues de modelos "hosted" con trazabilidad de artefactos y firmas, sin copiar pesos en el repositorio.
- Clasificacion binaria o de 10 clases en entornos educativos: el tamaño reducido (repo de 0.0 GB más un `pytorch_model.bin` de ResNet-50) y la licencia MIT permiten montar demos en portátiles y notebooks, incluyendo CPU.
- Prototipado de clasificadores de imagenes de baja resolucion (sensores, satelites de baja definicion, camaras de muy baja calidad): el *stem* adaptado a 32x32 evita el coste de reentrenar desde una ResNet-50 de ImageNet cuando la resolucion real es minima.
- Extraccion de etiquetas para construccion de datasets de auditoria: al exponer logits y probabilidades (`cls:probs`), permite generar puntuaciones de confianza con las que seleccionar muestras para reetiquetado manual.
- Deteccion de falsos positivos en conjuntos con 10 clases conocidas: combinando `cls:label` y `cls:probs`, se puede filtrar por umbral y derivar casos dudosos a revision, siempre dentro del dominio CIFAR-10.

## Benchmarks y rendimiento

| Benchmark | Valor | Notas |
|---|---|---|
| CIFAR-10 test (protocolo `cls/cifar-10@v1`, 10.000 imágenes) | 0,9465 (*accuracy*) | Valor tomado de la model card original; el *checkpoint* se selecciona sobre el propio split de test, por lo que es una cota optimista |
| Fidelidad de logits | `atol=0,001`, `rtol=0`; diferencia observada 0,0e+00 | Sobre 8 imágenes sintéticas de 32x32 frente a una red construida según el código original |
| Fidelidad de probs | `atol=0,001`, `rtol=0` | Idem |
| MMLU, HumanEval, GSM8K y similares | No aplican | Modelo de clasificación de imágenes |

No se han publicado resultados adicionales de comparación con otros modelos (por ejemplo, frente a ResNet-18, ResNet-50 de ImageNet preentrenado y ajustado o ViT-Base/16 en CIFAR-10) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Para referencia, una ResNet-50 con salida de 10 clases en precisión FP32 ocupa del orden de centenas de megabytes de memoria de modelo; la tarjeta no indica precisión de ejecución ni cuantización.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU reciente con varios GB de VRAM es suficiente; en CPU la inferencia es viable en stos altos, pero no se publican cifras de latencia.
- Cabe en GPU consumer: si (por el tamaño típico de una ResNet-50); no se especifica el detalle.
- Opciones de despliegue: la librería propietaria `tysirai` con `tysirai.load("hf://tysirai/ResNet50-CIFAR-10@v1")`; además, los pesos son un `pytorch_model.bin` estándar en `edadaltocg/resnet50_cifar10`, ejecutable con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican o no están documentados para este modelo).
- Aviso de dependencia: el nodo `cls.HubTimmClassifier@1` solo está disponible en `tysirai` posterior a la v0.1.6; la propia tarjeta recomienda instalar la rama `main` hasta la siguiente publicación.
- Latencia y throughput estimados: no disponibles.
- Nota sobre el repositorio: tamano de 0.0 GB, ya que los pesos no se copian y se cargan bajo demanda desde el repositorio externo en el commit fijado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tysirai/ResNet50-CIFAR-10` | No disponible en la ficha (ResNet-50 adaptada a 32x32) | Imagen 32x32, 10 clases | 0,9465 en CIFAR-10 test (sesgo al alza declarado) | MIT (pesos), Apache-2.0 (codigo) | Modelo "hosted"; pesos externos en `edadaltocg/resnet50_cifar10`; 0 descargas, 0 likes |
| `edadaltocg/resnet50_cifar10` | No disponible en la informacion proporcionada | Imagen 32x32, 10 clases | 0,9465 en CIFAR-10 test | MIT | Pesos `pytorch_model.bin` en Hugging Face, commit `057f6b2e` |
| ResNet-50 de ImageNet (torchvision) | ~25,6 M | Imagen 224x224, 1000 clases | No evaluado en CIFAR-10 | BSD-3-Clause (torchvision) | Amplia disponibilidad, pero no aplica el mismo vocabulario de clases |
| ViT-Base/16 para CIFAR-10 | No disponible en la informacion proporcionada | Imagen 32x32 (con parcheo adaptado), 10 clases | No disponible | Variable | No disponible en la informacion proporcionada |

La tabla muestra que el valor diferencial de esta publicacion no es la precision, sino el empaquetado como grafo verificable; el modelo original `edadaltocg/resnet50_cifar10` contiene las mismas funcionalidades con pesos directos. No se conocen resultados comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Sesgos: el modelo procede de CIFAR-10, un dataset con 10 clases, imagenes de 32x32 y una distribucion muy concreta; fuera de ese dominio las etiquetas carecen de validez y no hay detector de "desconocido".
- Riesgo de alucinacion: inherente a la clasificacion, el modelo siempre devuelve una clase y una probabilidad aunque la imagen no corresponda a ninguna de las 10 categorias; es necesario aplicar umbrales sobre `cls:probs`.
- Limitaciones de contexto o idioma: no aplica idioma (modelo de vision); la resolucion de entrada es exclusivamente 32x32 y requiere redimensionado y recorte central segun el `config.json` original, por lo que imagenes de mayor resolucion pierden informacion.
- Evaluacion sesgada: la tarjeta original declara que el *checkpoint* se selecciona sobre el split de test de CIFAR-10 (el script `scripts/train.py` valida sobre test), de modo que el 0,9465 reportado no es una estimacion imparcial; cualquier comparacion con otros modelos debe tenerlo en cuenta.
- Licencia: pesos MIT y codigo Apache-2.0, uso comercial permitido con atribucion; los datos de entrenamiento no tienen licencia declarada ("none stated"), lo que puede generar dudas de trazabilidad.
- Dependencias y disponibilidad: el nodo `cls.HubTimmClassifier@1` exige `tysirai` > v0.1.6 o la rama `main`; la libreria no tiene aun version estable documentada, el repo ocupa 0.0 GB y no registra descargas ni likes, por lo que no hay evidencia de uso en produccion.
- Integridad y reproducibilidad: el grafo depende de la disponibilidad de `edadaltocg/resnet50_cifar10` en el commit `057f6b2e`; si ese repositorio cambia o se retira, el modelo deja de cargar (solo se verifica el SHA-256, no se replica).
- No se documentan los parametros totales exactos, la cuantizacion ni las cifras de latencia, por lo que cualquier dimensionamiento de produccion debe medirse sobre el propio entorno.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/tysirai/ResNet50-CIFAR-10>
- Repositorio de pesos originales: <https://huggingface.co/edadaltocg/resnet50_cifar10>
- Commit de pesos: `057f6b2e8bfe5330818f3478389e87d7721bbb3a` (archivo `pytorch_model.bin`)
- Codigo original del modelo: <https://github.com/edadaltocg/detectors>
- Paper: He et al., Deep Residual Learning for Image Recognition, CVPR 2016: <https://arxiv.org/abs/1512.03385>
- Dataset de entrenamiento y validacion: `tysirai/CIFAR-10@v1` (entrenamiento y validacion)
