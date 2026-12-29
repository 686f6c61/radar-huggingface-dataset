# tysirai/ViT-B-16-CIFAR-10

## Resumen

ViT-B-16-CIFAR-10 es un modelo de clasificación de imágenes publicado por el usuario tysirai (TysirAI) en Hugging Face, que empaqueta un Vision Transformer ViT-B/16 preentrenado en ImageNet-21k e ImageNet-1k y afinado en CIFAR-10. El modelo original fue entrenado y publicado por Eduardo Dadalto (edadaltocg); el repositorio de tysirai actúa como envoltorio de despliegue ("hosted") que carga los pesos desde el repositorio de origen en lugar de alojarlos.

Resuelve la tarea de clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión) con una precisión declarada de 0,9896 sobre el conjunto de test de CIFAR-10. Es relevante porque demuestra un formato de publicación reproducible basado en grafos de inferencia con verificación de integridad por SHA-256 de los pesos externos, y porque permite ejecutar un ViT-B/16 afinado en CPU con una API muy sencilla.

El modelo tiene 86,6 millones de parámetros en arquitectura transformer de visión con parches de 16x16 sobre entradas de 224x224 píxeles, licencia MIT para los pesos y Apache-2.0 para el código. Su utilidad principal es la clasificación de imágenes de bajo coste y la validación de pipelines de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer encoder con parches de 16x16 |
| Parámetros totales | 86,6 millones (ViT-B/16 estándar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen 224x224 píxeles, 196 tokens de parche) |
| Tipos de cuantización | No disponible (pesos en pytorch_model.bin de precisión completa por defecto) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT (pesos), Apache-2.0 (código), datos de entrenamiento: no declarada |
| Formato de pesos | pytorch_model.bin (cargado externamente desde el repositorio de origen); repo con safetensors como tag |
| Tarea | image-classification (10 clases) |
| Entrada | Imagen RGB redimensionada a 248 (bicúbica), recorte central a 224 y normalización |
| Salidas | cls:logits (Tensor BxC), cls:probs (opcional), cls:label (opcional, int64) |
| Tamaño del repositorio | 0,0 GB (los pesos no se alojan en este repo) |
| Versión | v1 |
| Fecha de creación | 2026-12-26 |
| Descargas | 250 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ViT-B/16 descrita en el paper de Dosovitskiy et al. ("An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale", ICLR 2021, arXiv:2010.11929). La imagen de entrada de 224x224 píxeles se divide en 196 parches de 16x16 que se proyectan linealmente y se tratan como tokens de una secuencia procesada por un transformer encoder estándar. La implementación procede de la librería timm.

El entrenamiento fue en dos fases: preentrenamiento en ImageNet-21k y después ImageNet-1k (imágenes naturales), seguido de un ajuste fino (finetune) en CIFAR-10, usando el conjunto tysirai/CIFAR-10@v1 para entrenamiento y validación. El script de entrenamiento del autor original (scripts/train.py del repositorio detectors) valida sobre el split de test de CIFAR-10 y conserva los pesos con la mejor precisión en ese split, por lo que la cifra de precisión publicada es optimista. No se declara el número de tokens ni detalles de RLHF/DPO (no aplica a un modelo de clasificación de visión).

Una innovación destacable del empaquetado es la verificación de integridad: el grafo carga pytorch_model.bin desde edadaltocg/vit_base_patch16_224_in21k_ft_cifar10 en el commit af39f3ca8ecb0cea36cd2f18259b19529c76494f y comprueba su SHA-256. La fidelidad numérica frente a la red construida según el código original es de 0,0e+00 en los logits sobre 8 imágenes sintéticas de 32x32.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Devuelve logits, probabilidades (softmax) y etiqueta predicha (argmax) de forma opcional.
- Procesamiento por lotes: la salida cls:logits tiene forma (B, C), admitiendo batch de imágenes.
- Ejecución en CPU (el ejemplo de la model card se ejecutó en CPU con tysirai 0.1.8).
- Sin capacidades de texto, visión generativa, tool calling, agentes ni multilingüismo: es un clasificador puro.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación rápida de imágenes en prototipos: el modelo permite obtener etiqueta y probabilidades de una imagen en una sola llamada (`model(images=images)`) con el runtime tysirai, adecuado para validar pipelines de visión sin infraestructura GPU.
- Verificación de pipelines de inferencia: al cargar pesos externos verificados por SHA-256 y con tolerancias de fidelidad declaradas (atol 0,001 en logits y probs), sirve como caso de prueba reproducible para comparar implementaciones de ViT-B/16.
- Etiquetado automático de conjuntos pequeños de imágenes de 10 categorías: con una precisión declarada de 0,9896 en CIFAR-10, puede preetiquetar imágenes para revisiones humanas posteriores en tareas de curación de datos.
- Educación y divulgación sobre Vision Transformers: el ejemplo completo (descarga de imagen, transformación a tensor, carga del modelo y salida de logits/probs/label) es un caso mínimo y ejecutable en CPU para explicar el funcionamiento de un ViT.
- Integración en aplicaciones de bajo consumo: al tratarse de un ViT-B/16 de 86,6 millones de parámetros, puede ejecutarse en equipos sin GPU para clasificación offline de imágenes de pequeña resolución.
- Benchmark de referencia para modelos de clasificación de imágenes: permite comparar implementaciones propias de ViT-B/16 frente a los logits de referencia con atol de 0,001 sobre el conjunto de fidelidad.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| CIFAR-10 test set (protocolo cls/cifar-10@v1, 10.000 imágenes) | accuracy 0,9896 | Valor de la model card original; checkpoint seleccionado sobre el propio test, por lo que la cifra es optimista |
| Fidelidad numérica (8 imágenes sintéticas 32x32) | diferencia de logits 0,0e+00 | Frente a la red construida según el código original |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un ViT-B/16 de 86,6 millones de parámetros en precisión completa ocupa del orden de 350 MB de pesos, más activaciones para el batch procesado.
- GPU recomendadas: no se indica ninguna en la información disponible; el ejemplo de la model card se ejecutó en CPU con tysirai 0.1.8.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (86,6 millones de parámetros), aunque no se especifican modelos concretos en la documentación.
- Opciones de despliegue: runtime tysirai (`tysirai.load("hf://tysirai/ViT-B-16-CIFAR-10@v1")`); requiere instalar la rama main de tysirai hasta la siguiente release, porque el nodo cls.HubTimmClassifier@1 está disponible a partir de la versión posterior a v0.1.6. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-B-16-CIFAR-10 | 86,6 M | Imagen 224x224 (196 parches) | CIFAR-10 accuracy 0,9896 (optimista) | MIT (pesos), Apache-2.0 (código) | Hugging Face, 250 descargas, 0 likes |
| edadaltocg/vit_base_patch16_224_in21k_ft_cifar10 | 86,6 M | Imagen 224x224 | Mismo modelo de origen; precisión de referencia 0,9896 | MIT | Hugging Face (repositorio de pesos original) |
| Otros clasificadores CIFAR-10 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni especificaciones de alternativas adicionales en la información proporcionada.

## Limitaciones y advertencias

- La precisión de 0,9896 en CIFAR-10 es optimista: el checkpoint se seleccionó validando sobre el split de test, por lo que la métrica está sesgada al alza.
- El modelo está especializado en las 10 clases de CIFAR-10; no es un clasificador genérico de ImageNet ni admite etiquetas fuera de ese conjunto.
- La entrada debe preprocesarse exactamente como se indica (redimensionado bicúbico a 248, recorte central a 224 y normalización); desviarse de ese preprocesado degradará los resultados.
- Riesgo de alucinación en sentido estricto no aplica (es un clasificador), pero sí puede asignar con alta confianza una de las 10 clases a imágenes que no pertenezcan a ninguna de ellas.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con ImageNet y CIFAR-10, hereda los sesgos de esos conjuntos.
- Licencia: pesos MIT y código Apache-2.0, lo que permite uso comercial; los datos de entrenamiento no tienen licencia declarada ("none stated"), lo que conviene revisar antes de un despliegue comercial.
- Los pesos no se alojan en este repositorio: se cargan desde edadaltocg/vit_base_patch16_224_in21k_ft_cifar10 en un commit fijo, por lo que la disponibilidad del modelo depende de que ese repositorio externo siga accesible.
- El nodo cls.HubTimmClassifier@1 requiere tysirai posterior a v0.1.6; hasta la siguiente release hay que instalar la rama main.
- El repositorio tiene 0 likes y 250 descargas, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-B-16-CIFAR-10
- Repositorio de pesos original: https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar10
- Commit de pesos: https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar10/resolve/af39f3ca8ecb0cea36cd2f18259b19529c76494f/pytorch_model.bin
- Paper: Dosovitskiy et al., An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale, ICLR 2021, https://arxiv.org/abs/2010.11929
- Código original: https://github.com/edadaltocg/detectors
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cifar/cat.jpg
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
