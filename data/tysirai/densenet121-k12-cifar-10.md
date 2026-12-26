# tysirai/DenseNet121-k12-CIFAR-10

## Resumen

DenseNet121-k12-CIFAR-10 es un modelo de clasificación de imágenes publicado por el usuario tysirai en Hugging Face dentro de su plataforma TysirAI. No es un entrenamiento propio de tysirai: envuelve los pesos de `edadaltocg/densenet121_cifar10`, un DenseNet-121 reducido entrenado sobre CIFAR-10 por Eduardo Dadalto, y los expone mediante una interfaz de grafos con nodos de entrada y salida (`cls:logits`, `cls:probs`, `cls:label`).

La variante emplea una tasa de crecimiento de 12 en lugar de las 32 del DenseNet-121 original, una primera convolución de 3x3 y ausencia de max pooling, lo que reduce sustancialmente el número de parámetros y lo hace apto para imágenes de 32x32 píxeles. Es relevante como ejemplo de empaquetado reproducible (verificación SHA-256 de pesos externos y fidelidad de salidas comprobada) más que por su rendimiento, ya que la exactitud reportada de 0,9391 en el conjunto de test de CIFAR-10 está sesgada por selección de checkpoint sobre ese mismo split.

No se dispone de información sobre idiomas, datos de entrenamiento más allá de CIFAR-10 ni de benchmarks comparativos adicionales en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 reducida (red convolucional densa), tasa de crecimiento 12, primera convolución 3x3, sin max pooling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 32x32 tras redimensionado a 36 y recorte central) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente lingüístico) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: no especificada |
| Formato de pesos | Safetensors en el repo de tysirai; pesos cargados externamente desde `pytorch_model.bin` de `edadaltocg/densenet121_cifar10` (commit `3a729bcb`) con verificación SHA-256 |

## Arquitectura y entrenamiento

Se trata de una DenseNet-121 adaptada a CIFAR-10. Frente al DenseNet-121 del paper (Huang et al., CVPR 2017, arXiv:1608.06993), reduce la tasa de crecimiento de 32 a 12, sustituye la primera convolución 7x7 por una de 3x3 y elimina el max pooling inicial. El resultado es una red densamente conectada mucho más pequeña, diseñada para entradas de 32x32 píxeles. El preprocesado de entrada, según la configuración del repositorio original, redimensiona a 36 con interpolación bilineal, aplica recorte central a 32 y normaliza.

El entrenamiento corresponde al autor original (Eduardo Dadalto, script `scripts/train.py` del repositorio `edadaltocg/detectors`) sobre CIFAR-10 (50.000 imágenes de entrenamiento, 10 clases). No se documenta el número de épocas, la composición exacta del dataset, si hubo aumento de datos ni técnicas de regularización. El checkpoint se seleccionó maximizando la exactitud en el split de test de CIFAR-10, por lo que la métrica reportada está contaminada por selección sobre test.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Salida de logits por clase (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha (`cls:label`) en formato tensor.
- Procesamiento por lotes (dimensión B en los tensores de salida).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión general (detección, segmentación, descripción) ni de audio.
- Interfaz específica de la librería `tysirai` mediante `tysirai.load("hf://tysirai/DenseNet121-k12-CIFAR-10@v1")`.

## Casos de uso

- Clasificación rápida de imágenes de baja resolución en prototipos: el modelo acepta lotes de imágenes 32x32 y devuelve logits y etiquetas en una sola llamada, adecuado para validar pipelines de visión antes de escalar a modelos mayores.
- Docencia y experimentación con arquitecturas densamente conectadas: el checkpoint permite reproducir el comportamiento de DenseNet con tasa de crecimiento reducida sin necesidad de entrenar desde cero.
- Banco de pruebas de infraestructura de inferencia: al ser un modelo pequeño y con salidas deterministas verificadas (fidelidad de logits con atol 0,001), sirve para validar despliegues de la librería tysirai y comprobar la carga de pesos externos con verificación SHA-256.
- Integración en pipelines de clasificación de parches 32x32: útil en tareas donde las imágenes ya vienen en resolución reducida (sensores de baja resolución, miniaturas) y no se requiere un backbone de gran capacidad.
- Referencia para evaluación reproducible: el protocolo `cls/cifar-10@v1` con 10.000 imágenes de test permite comparar implementaciones propias frente a la exactitud reportada, teniendo en cuenta el sesgo de selección de checkpoint.
- Filtrado preliminar en cadenas de visión: como primera etapa de bajo coste para descartar o agrupar imágenes antes de pasar a un modelo más grande, siempre que las clases de interés coincidan con las diez de CIFAR-10.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| CIFAR-10 test (10.000 imágenes, protocolo cls/cifar-10@v1) | Exactitud 0,9391 | Valor de la model card original; optimista por selección de checkpoint sobre test |
| Fidelidad de logits (8 imágenes sintéticas 32x32) | Diferencia 0,0e+00 | Coincidencia exacta con la red construida según el código original |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser aplicables a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; por la reducción de tasa de crecimiento (12 frente a 32) y la entrada de 32x32, se espera un modelo de pocos millones de parámetros, aunque no se proporciona la cifra exacta.
- GPU recomendadas: no especificadas. Cualquier GPU con soporte para PyTorch es suficiente; incluso CPU es viable para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU, dado el tamaño reducido del modelo, aunque no hay mediciones publicadas.
- Opciones de despliegue: librería `tysirai` (requiere la rama main del proyecto hasta la versión posterior a v0.1.6, por el nodo `cls.HubTimmClassifier@1`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DenseNet121-k12-CIFAR-10 | no disponible (DenseNet-121 reducida, growth rate 12) | Imagen 32x32 | CIFAR-10 test: 0,9391 (sesgado) | MIT (pesos), Apache-2.0 (código) | Hugging Face, vía tysirai |
| edadaltocg/densenet121_cifar10 | no disponible | Imagen 32x32 | CIFAR-10 test: 0,9391 (mismo checkpoint) | MIT | Hugging Face |
| DenseNet-121 original (paper CVPR 2017) | Aprox. 8 M (referencia del paper; no confirmado en la información) | Imagen 224x224 (ImageNet) | ImageNet top-1 aprox. 74,6 % (referencia del paper; no confirmado) | no disponible | Código y pesos en repositorios académicos |

La comparativa con alternativas de la misma categoría (otras CNN ligeras para CIFAR-10 como ResNet-18 o VGG-11) no está disponible en la documentación proporcionada.

## Limitaciones y advertencias

- La exactitud de 0,9391 en CIFAR-10 está inflada: el checkpoint se seleccionó sobre el split de test, por lo que no es una estimación insesgada del rendimiento en datos no vistos.
- El modelo está limitado a imágenes de 32x32 píxeles y a las 10 clases de CIFAR-10; no generaliza a otras resoluciones ni a dominios fuera de esa distribución sin reentrenamiento.
- No se documentan sesgos específicos, pero CIFAR-10 es un dataset pequeño y desbalanceado en clases difusas (gato/perro, automóvil/camión), lo que puede producir confusiones sistemáticas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Los pesos no están alojados en el repositorio de tysirai: se cargan desde `edadaltocg/densenet121_cifar10` en el commit `3a729bcb` con verificación SHA-256; si ese repositorio cambia o desaparece, la carga puede fallar.
- La licencia MIT cubre los pesos, pero la licencia de los datos de entrenamiento no está especificada; conviene revisar los términos de CIFAR-10 antes de uso comercial.
- El nodo `cls.HubTimmClassifier@1` requiere una versión de tysirai posterior a v0.1.6; hasta entonces hay que instalar la rama main.
- El repositorio tiene tamaño 0,0 GB y 0 descargas, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DenseNet121-k12-CIFAR-10
- Pesos originales: https://huggingface.co/edadaltocg/densenet121_cifar10
- Repositorio de código original: https://github.com/edadaltocg/detectors
- Paper DenseNet: https://arxiv.org/abs/1608.06993
- Dataset de entrenamiento (referenciado): tysirai/CIFAR-10@v1
