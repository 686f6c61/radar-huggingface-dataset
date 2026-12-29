# tysirai/DenseNet121-k12-CIFAR-100

## Resumen

DenseNet121-k12-CIFAR-100 es un clasificador de imagenes de 100 clases, empaquetado como modelo alojado en la plataforma TysirAI por el usuario tysirai. Los pesos proceden del checkpoint original de Eduardo Dadalto (edadaltocg), que entrena una variante reducida de DenseNet-121 adaptada a imagenes de 32 x 32 pixeles, la resolucion tipica del conjunto de datos CIFAR-100.

No es un modelo de lenguajes, sino una red convolucional densa de la familia DenseNet (Huang et al., CVPR 2017) recortada para resolucion baja: reduce la tasa de crecimiento de 32 a 12 y sustituye el primer max pooling por una convolucion 3 x 3. El modelo es relevante como ejemplo de despliegue de vision por computador en un formato estandarizado de node graph con entradas y salidas tipadas (`cls:logits`, `cls:probs`, `cls:label`), y por su licencia MIT en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet reducida (growth rate 12, conv inicial 3 x 3, sin max pooling) |
| Parametros totales | No disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de imagen, 32 x 32 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (codigo) |
| Formato de pesos | safetensors en el repo de TysirAI; pesos externos en pytorch_model.bin desde huggingface.co/edadaltocg/densenet121_cifar100 (commit 745a9ffe) |

## Arquitectura y entrenamiento

DenseNet con bloques densos donde cada capa concatena las caracteristicas de todas las capas anteriores. Para este uso se reduce la tasa de crecimiento a 12 y se elimina el max pooling inicial tras la primera convolucion 3 x 3, lo que permite clasificar imagenes de 32 x 32 pixeles sin una submuestra que destruya informacion.

El entrenamiento se realizo sobre CIFAR-100 (train y validacion de la version v1). El preprocesamiento indicado en el config.json original redimensiona la imagen a 36 (bilinear), recorta al centro a 32 y normaliza. El script de entrenamiento del autor valida sobre el split de test de CIFAR-100 y selecciona los pesos con mejor accuracy en el, por lo que la metrica publicada es optimista. La fidelidad del node graph se verifico contra una red construida segun el codigo original en 8 imagenes sinteticas de 32 x 32, con diferencia de logits de 0.0e+00.

## Capacidades

- Clasificacion de imagenes en las 100 clases de CIFAR-100.
- Salida de logits crudos, probabilidades (softmax) y etiqueta predicha.
- Inferencia en CPU (ejemplo con tysirai 0.1.8, procesado en CPU).
- No soporta texto, generacion, tool calling, agentes ni capacidades multi-turno.
- No soporta vision de alta resolucion ni deteccion; solo clasificacion de imagen pequena.

## Casos de uso

- Clasificacion rapida de thumbnails en un pipeline de vision: el modelo procesa imagenes 32 x 32 en CPU y devuelve etiquetas entre las 100 clases conocidas.
- Validacion de modelos de vision en experimentos docentes: CIFAR-100 es un benchmark estandar para ensenar entrenamiento, evaluacion y despliegue de CNN.
- Componente de un clasificador jerarquico: la etiqueta de DenseNet alimenta una segunda etapa de refinamiento o de scoring.
- Despliegue en edge para tareas de categorizacion de imagenes muy pequenas (iconos, recortes, miniaturas).
- Comparativa de eficiencia frente a DenseNet-121 completo en entornos sin GPU.
- Generacion de caracteristicas para pipelines de embedding: los logits de 100 dimensiones sirven como vector de representacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible. Unico dato numerico publicado:

| Metrica | Valor | Nota |
|---|---|---|
| Accuracy CIFAR-100 test (10.000 imagenes) | 0.7619 | Valor de la model card original; optimista porque el checkpoint se selecciono sobre test |

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo funciona en CPU segun el ejemplo publicado, y no se indica el numero de parametros.
- GPU recomendadas: no disponibles de forma especifica; al ser una DenseNet reducida, cualquier GPU moderna puede ejecutarla.
- Cabe en GPU consumer: si, con amplio margen, dado que el ejemplo se ejecuta en CPU.
- Opciones de despliegue: libreria `tysirai` (carga via `tysirai.load("hf://tysirai/DenseNet121-k12-CIFAR-100@v1")`); el checkpoint original en pytorch_model.bin puede cargarse con PyTorch/torchvision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/DenseNet121-k12-CIFAR-100 | DenseNet reducida k=12 | no disponible | Imagen 32 x 32, 100 clases | Accuracy 0.7619 (optimista) | MIT | Hugging Face (node graph con pesos externos) |
| edadaltocg/densenet121_cifar100 | DenseNet reducida k=12 | no disponible | Imagen 32 x 32, 100 clases | Accuracy 0.7619 | MIT | Hugging Face (pytorch_model.bin) |
| DenseNet-121 completo (Huang et al.) | DenseNet k=32 | ~8 M (tipico) | Imagen 224 x 224, ImageNet | no disponible para CIFAR-100 | BSD / MIT original | no disponible en la busqueda |

## Limitaciones y advertencias

- La accuracy de 0.7619 en CIFAR-100 test es optimista porque la seleccion de checkpoint se hizo sobre el conjunto de test.
- Entrada limitada a imagenes de 32 x 32 obtenidas por redimensionado a 36 y recorte central; no soporta resoluciones nativas mayores.
- No es un modelo de proposito general: solo clasifica en las 100 clases de CIFAR-100 y no admite texto ni interaccion.
- Riesgo de sobreajuste al dominio de CIFAR-100; el rendimiento en imagenes reales fuera de distribucion puede degradarse.
- Los pesos se cargan desde un repositorio externo (edadaltocg/densenet121_cifar100) con verificacion SHA-256; si el repo externo cambia o deja de estar disponible, el modelo no carga.
- Requiere `tysirai` en version posterior a 0.1.6 para el node `cls.HubTimmClassifier@1`.
- Para uso comercial, revisar la licencia MIT de pesos y Apache-2.0 del codigo; no se declara licencia del conjunto de datos de entrenamiento.
- Sesgos: no disponibles; el conjunto CIFAR-100 puede contener clases desbalanceadas o representaciones limitadas por su tamano.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tysirai/DenseNet121-k12-CIFAR-100
- Pesos originales: https://huggingface.co/edadaltocg/densenet121_cifar100
- Paper DenseNet: Huang et al., arXiv:1608.06993 (https://arxiv.org/abs/1608.06993)
- Codigo de entrenamiento original: https://github.com/edadaltocg/detectors
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v2/samples/cifar/leopard.jpg
- Dataset CIFAR-100: https://www.cs.toronto.edu/~kriz/cifar.html
