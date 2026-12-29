# tysirai/DenseNet121-k12-CIFAR-10

## Resumen

DenseNet121-k12-CIFAR-10 es un modelo de clasificación de imágenes de 10 clases publicado por el usuario tysirai en Hugging Face como modelo "hosted" para la librería tysirai. No es un modelo nuevo: es un grafo de inferencia que envuelve los pesos originales de `edadaltocg/densenet121_cifar10` (entrenado por Eduardo Dadalto) y los expone con una interfaz estandarizada de entrada (`images`) y salidas (`cls:logits`, `cls:probs`, `cls:label`).

Arquitectónicamente se trata de una DenseNet-121 reducida para imágenes de 32x32 píxeles: growth rate de 12 en lugar de 32, primera convolución de 3x3 y sin max pooling, lo que la hace considerablemente más pequeña que la DenseNet-121 del paper original. El modelo está entrenado sobre CIFAR-10 (10 clases) y reporta una accuracy de 0,9391 en el conjunto de test según la model card del autor original.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de despliegue de un clasificador de imágenes compacto con una interfaz uniforme y verificación de integridad de pesos por SHA-256, útil para prototipos de clasificación de imágenes de baja resolución y para validar pipelines de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 reducida (CNN densamente conectada), growth rate 12, primera convolución 3x3, sin max pooling |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 32x32 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente de texto) |
| Licencia | MIT (pesos); Apache-2.0 (código) |
| Formato de pesos | safetensors en el repo de tysirai; el grafo carga `pytorch_model.bin` del repo `edadaltocg/densenet121_cifar10` en el commit `3a729bcb` |

## Arquitectura y entrenamiento

El modelo es una DenseNet-121 adaptada a CIFAR-10: las capas convolucionales se conectan densamente (cada capa recibe las salidas de todas las anteriores), pero con un growth rate de 12 en vez de 32 y una primera convolución de 3x3 sin max pooling, lo que reduce drásticamente el número de parámetros respecto a la DenseNet-121 estándar de ImageNet. El preprocesado de entrada, tomado del `config.json` del repositorio original, redimensiona la imagen a 36 píxeles (bilineal), aplica un center crop a 32x32 y normaliza.

El entrenamiento se realizó sobre CIFAR-10 (split de entrenamiento y validación), según consta en la model card. No se detallan hiperparámetros, número de épocas, composición del dataset ni si hubo fases de ajuste fino adicionales. Un detalle relevante y advertido por el propio autor: el script de entrenamiento original (`scripts/train.py` del repositorio `detectors`) valida sobre el split de test de CIFAR-10 y conserva los pesos con mejor accuracy en él, por lo que la métrica reportada está sesgada de forma optimista. La integración en tysirai verifica la fidelidad numérica: sobre 8 imágenes sintéticas de 32x32, los logits coinciden con la red construida según el código original con una diferencia de 0.0e+00.

## Capacidades

- Clasificación de imágenes RGB de 32x32 píxeles en las 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Devuelve logits (`cls:logits`), probabilidades softmax (`cls:probs`) y la etiqueta predicha (`cls:label`) en una sola llamada.
- Procesamiento por lotes: la entrada tiene forma `(B, 3, H, W)` y las salidas `(B, C)`.
- Inferencia en CPU funcional (el ejemplo de la model card se ejecutó en CPU con tysirai 0.1.8).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión de alta resolución, audio ni generación de texto.

## Casos de uso

- Clasificación rápida de miniaturas de baja resolución: en pipelines de curación de datasets o moderación preliminar donde las imágenes ya están en 32x32 o se pueden reducir, el modelo ofrece una etiqueta con probabilidad calibrada en una única pasada.
- Prototipado de servicios de inferencia con la librería tysirai: sirve como ejemplo canónico de cómo cargar un modelo `hosted`, definir la interfaz de entrada/salida y verificar la integridad de los pesos por SHA-256 antes de desplegar.
- Validación de pipelines de preprocesado: al estar documentado el pipeline exacto (resize 36 bilineal, center crop 32, normalización), es útil para comprobar que una implementación propia reproduce los logits del modelo de referencia.
- Docencia y experimentación en visión por computador: un clasificador compacto de CIFAR-10 con arquitectura densamente conectada es adecuado para demostrar conceptos de conexiones densas, growth rate y evaluación en un dataset estándar.
- Benchmarking comparativo de inferencia: permite medir latencia y throughput de un modelo pequeño en distintos backends o hardware sin necesidad de descargar pesos de gran tamaño.
- Componente de juguete en aplicaciones educativas de clasificación de imágenes: integrable en demos interactivas donde el usuario sube una foto y obtiene la clase más probable entre las diez de CIFAR-10.
- Filtro de primera etapa en sistemas de etiquetado: para descartar o agrupar imágenes de baja resolución antes de pasarlas a un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy en CIFAR-10 test (10.000 imágenes) | 0,9391 | Valor de la model card original; optimista porque el checkpoint se seleccionó sobre el split de test |
| Fidelidad numérica de logits | Diferencia 0.0e+00 | Sobre 8 imágenes sintéticas de 32x32 frente a la red del código original |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño reducido de la arquitectura (growth rate 12, entrada 32x32) es esperable que quepa holgadamente en cualquier GPU consumer, aunque no se proporciona la cifra de parámetros.
- GPU recomendadas: no disponibles; el ejemplo oficial se ejecutó en CPU, por lo que no se requiere GPU para inferencia básica.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, si bien no hay dato publicado.
- Opciones de despliegue: la librería `tysirai` (versión 0.1.8 o superior; la node `cls.HubTimmClassifier@1` requiere instalar la rama main hasta el próximo release). No se documentan exportaciones a ONNX, GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card se ejecutó en CPU, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DenseNet121-k12-CIFAR-10 | no disponible | 32x32 RGB | 0,9391 (optimista) | MIT (pesos) / Apache-2.0 (código) | Hugging Face vía tysirai |
| edadaltocg/densenet121_cifar10 | no disponible | 32x32 RGB | 0,9391 (model card original) | MIT | Hugging Face (repo de pesos fuente) |
| DenseNet-121 estándar (ImageNet) | ~8M | 224x224 RGB | no aplica (1000 clases ImageNet) | BSD-3-Clause (torchvision) | torchvision / timm |
| Otras CNN compactas para CIFAR-10 (ResNet-18, VGG-11) | no disponible en esta ficha | 32x32 RGB | no disponible | variable | torchvision / timm |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada; la comparativa se limita a la relación de linaje y a la arquitectura de referencia.

## Limitaciones y advertencias

- La accuracy reportada (0,9391) es optimista: el checkpoint se seleccionó sobre el split de test de CIFAR-10, según advierte la propia model card. No debe usarse como estimación insesgada de generalización.
- Entrada muy restrictiva: solo imágenes de 32x32 píxeles; cualquier imagen de mayor resolución debe redimensionarse y recortarse según el pipeline documentado, lo que limita su uso en escenarios reales con imágenes de alta resolución.
- Solo 10 clases de CIFAR-10; no es un clasificador general de imágenes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de confianza excesiva: el modelo siempre devuelve una de las diez etiquetas, incluso ante imágenes fuera de distribución.
- Sesgos del dataset CIFAR-10: las clases y la distribución de las imágenes son las del dataset académico, con posibles sesgos de representación y baja calidad de las imágenes.
- Restricciones de licencia: pesos bajo MIT y código bajo Apache-2.0, ambos permisivos para uso comercial; los datos de entrenamiento no tienen licencia declarada ("none stated"), lo que conviene verificar antes de un uso productivo.
- Los pesos no están alojados en el repositorio de tysirai: el grafo los descarga de `edadaltocg/densenet121_cifar10` en un commit concreto y comprueba su SHA-256. Si ese repositorio externo desaparece o cambia, la carga del modelo puede fallar.
- La dependencia de la librería tysirai está en evolución: la node `cls.HubTimmClassifier@1` solo está disponible tras la versión 0.1.6 y requiere instalar la rama main hasta el próximo release.
- No hay soporte documentado de cuantización, exportación a otros formatos ni despliegue en servidores de inferencia estándar (vLLM, TGI, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DenseNet121-k12-CIFAR-10
- Repositorio de pesos originales: https://huggingface.co/edadaltocg/densenet121_cifar10 (commit `3a729bcbe48aeec4fb82d8331c10981a30c81d31`)
- Paper DenseNet: Huang et al., Densely Connected Convolutional Networks, CVPR 2017, arXiv:1608.06993 (https://arxiv.org/abs/1608.06993)
- Código original: https://github.com/edadaltocg/detectors
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cifar/cat.jpg
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
