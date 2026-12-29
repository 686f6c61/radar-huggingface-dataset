# tysirai/ResNet50-CIFAR-100

## Resumen

`tysirai/ResNet50-CIFAR-100` es un envoltorio alojado (hosted) sobre el clasificador de imágenes ResNet-50 entrenado por Eduardo Dadalto (edadaltocg) para el conjunto CIFAR-100. Lo publica TysirAI, que no aloja los pesos: la librería `tysirai` carga `model.safetensors` desde el repositorio original `edadaltocg/resnet50_cifar100` en un commit fijado y verifica su SHA-256. La tarea es clasificación de imágenes en 32 × 32 píxeles con 100 clases.

La relevancia es de tipo operativo más que de investigación: el modelo expone una interfaz declarada (entrada `images`, salidas `cls:logits`, `cls:probs` y `cls:label`) con una fidelidad verificada frente al código original, lo que permite integrarlo sin reconstruir la arquitectura desde la configuración. No añade capacidades nuevas frente al ResNet-50 clásico; la diferencia está en el empaquetado reproducible y en la trazabilidad de pesos y licencias.

El modelo deriva del paper de He et al. (CVPR 2016, arXiv:1512.03385) y reporta una precisión de 0,8093 en el conjunto de test de CIFAR-100, valor que el propio autor advierte que es optimista porque la selección del checkpoint se hizo sobre las imágenes de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (convolución inicial 3×3 con stride 1, sin max pooling), adaptada a entradas de 32 × 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 32 × 32 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT (pesos); Apache-2.0 (código del envoltorio); datos de entrenamiento no declarados |
| Formato de pesos | safetensors, alojados en `edadaltocg/resnet50_cifar100` (commit `7e5731e5`) |
| Tarea | image-classification (100 clases) |
| Número de clases | 100 |
| Tamaño del repo de este paquete | 0,0 GB (no contiene los pesos) |
| Dependencia | `tysirai`, nodo `cls.HubTimmClassifier@1` (posterior a v0.1.6) |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional con conexiones residuales (*deep residual learning*): bloques residuales con atajos de identidad y cuellos de botella que permiten entrenar redes de 50 capas sin degradación. Para CIFAR-100, el modelo de `edadaltocg` sustituye la configuración estándar de ImageNet por una primera convolución 3×3 con stride 1 y elimina el max pooling inicial, de modo que la resolución de 32 × 32 se mantiene a la entrada de la primera etapa. El preprocesado descrito en la configuración original redimensiona las imágenes a 32 píxeles (interpolación bilineal), aplica recorte central a 32 y normaliza.

El entrenamiento se realizó sobre CIFAR-100 (60.000 imágenes de 32 × 32 repartidas en 100 clases; 50.000 de entrenamiento y 10.000 de test), según se recoge en el linaje del paquete (`tysirai/CIFAR-100@v1`, train y validation). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de entrenamiento adicionales por encima del pipeline estándar de `detectors` (scripts/train.py).

La innovación relevante de este paquete no está en la arquitectura, sino en la capa de inferencia: el nodo `cls.HubTimmClassifier@1` carga los pesos externos en un commit concreto y comprueba su SHA-256. Sobre un conjunto sintético de 8 imágenes de 32 × 32, los logits coinciden con una red construida como en el código original con una diferencia de 0,0e+00.

## Capacidades

- Clasificación de imágenes en 100 clases de CIFAR-100, con entradas de 32 × 32 píxeles RGB.
- Devuelve logits (`cls:logits`, tensor B×100), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, int64, opcional).
- Incluye la etiqueta predicha sin post-procesado adicional, como se muestra en el ejemplo con «leopard» (clase 42, probabilidad 0,9930).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No tiene modo de razonamiento multi-paso ni capacidad de agentes.
- No dispone de capacidades multilingües (no aplica) ni de vision-lenguaje: es un clasificador puro, no un modelo generativo.
- No soporta visión en resoluciones distintas de 32 × 32.

## Casos de uso

- Clasificación rápida de imágenes de baja resolución en prototipos de visión: el modelo acepta tensores (1, 3, 32, 32) y devuelve logits y etiqueta directamente, por lo que sirve para validar pipelines de preprocesado sin escribir código de inferencia específico.
- Etiquetado automático de conjuntos de datos pequeños de 32 × 32: se puede pasar un lote de imágenes y usar `cls:label` para asignar etiquetas iniciales que luego revisa un humano.
- Servicio de inferencia en CPU para entornos de bajo presupuesto: la ejecución de ejemplo del autor se realizó en CPU con `tysirai 0.1.8`, lo que indica unas necesidades de cómputo modestas para un ResNet-50.
- Referencia de fidelidad en auditorías de modelos: al comparar contra una red construida según el código original con atol 0,001, sirve como punto de control para verificar réplicas o cuantizaciones.
- Docencia y demostraciones de clasificación de imágenes: el ejemplo con una imagen descargada de una URL y la salida completa (logits, probabilidades, etiqueta) facilita mostrar el ciclo completo en clase.
- Integración en pipelines de MLOps con trazabilidad de licencias: cada depósito de pesos queda registrado con su commit y su licencia (MIT), lo que simplifica la revisión de procedencia antes de pasar a producción.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Nota |
|---|---|---|---|
| Accuracy top-1 | 0,8093 | CIFAR-100 test (10.000 imágenes, protocolo cls/cifar-100@v1) | Valor de la model card original; el autor advierte que es optimista porque el checkpoint se seleccionó con el split de test |
| Fidelidad de logits | 0,0e+00 (máx. diferencia) | 8 imágenes sintéticas de 32 × 32 | Frente a una red construida como en el código original |
| Fidelidad de probabilidades | atol 0,001, rtol 0 | Conjunto de fidelidad | Tolerancias declaradas en la ficha |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Un ResNet-50 en precisión completa requiere del orden de pocos gigabytes, pero este dato no se declara en la ficha.
- GPU recomendadas: no disponible. La ejecución documentada por el autor se realizó en CPU, lo que sugiere que no es imprescindible una GPU.
- Cabe en GPU de consumo: no se especifica; el único dato de ejecución aportado es en CPU.
- Opciones de despliegue: la librería `tysirai` (nodo `cls.HubTimmClassifier@1`), que carga los pesos desde `edadaltocg/resnet50_cifar100` en el commit `7e5731e5`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de instalación: el nodo `cls.HubTimmClassifier@1` está en TysirAI a partir de la v0.1.6; hasta la siguiente release debe instalarse la rama principal.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ResNet50-CIFAR-100 | no disponible | 32 × 32 | 100 | MIT (pesos) / Apache-2.0 (código) | Hosted en HF, pesos en `edadaltocg/resnet50_cifar100` |
| edadaltocg/resnet50_cifar100 | no disponible | 32 × 32 | 100 | MIT | HF, pesos originales |
| ResNet-50 estándar de torchvision (ImageNet) | no disponible | 224 × 224 | 1.000 | BSD-3-Clause (torchvision) | torchvision, PyTorch Hub |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada: no se aportan datos de alternativas entrenadas en CIFAR-100 (por ejemplo, VGG o WideResNet sobre ese conjunto) ni sus métricas. Las filas de parámetros de los modelos citados no se declaran en la fuente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse sobre CIFAR-100, hereda los sesgos de composición de ese conjunto.
- La precisión reportada (0,8093) es optimista: el script de entrenamiento del autor valida sobre el split de test de CIFAR-100 y guarda los pesos con mejor precisión en él, de modo que el test actúa de facto como conjunto de validación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo siempre asigna una de las 100 clases con una probabilidad, por lo que puede etiquetar con alta confianza imágenes fuera de la distribución de CIFAR-100.
- Limitación de entrada: solo admite imágenes de 32 × 32 píxeles; cualquier imagen de mayor resolución debe redimensionarse y recortarse según el preprocesado del repositorio original.
- Licencias: los pesos son MIT y el código del envoltorio Apache-2.0, pero los datos de entrenamiento no tienen licencia declarada («none stated»), lo que puede afectar a la revisión legal en uso comercial.
- Producción: los pesos no se alojan en este repositorio; la inferencia depende de la disponibilidad de `edadaltocg/resnet50_cifar100` en el commit fijado y de la comprobación SHA-256. Si ese repositorio cambia o desaparece, el paquete deja de funcionar.
- Dependencia de versión: el nodo `cls.HubTimmClassifier@1` no está en versiones de TysirAI anteriores a la v0.1.6; hay que instalar la rama principal hasta la siguiente release.
- El paquete se ha creado y actualizado en diciembre de 2026, con 249 descargas y 0 «likes» en el momento de la consulta: no hay validación comunitaria extensa.

## Enlaces

- [Hugging Face: tysirai/ResNet50-CIFAR-100](https://huggingface.co/tysirai/ResNet50-CIFAR-100)
- [Pesos originales: edadaltocg/resnet50_cifar100](https://huggingface.co/edadaltocg/resnet50_cifar100)
- [Commit fijado de los pesos](https://huggingface.co/edadaltocg/resnet50_cifar100/resolve/7e5731e52fe4b764baae5bb4f53d89ae666ebf8d/model.safetensors)
- [Paper: Deep Residual Learning for Image Recognition (arXiv:1512.03385)](https://arxiv.org/abs/1512.03385)
- [Código original: edadaltocg/detectors](https://github.com/edadaltocg/detectors)
- [Ejemplos de tysirai](https://github.com/tysirai/examples)
- [Imagen de ejemplo (leopard.jpg)](https://github.com/tysirai/examples/blob/samples-v2/samples/cifar/leopard.jpg)
