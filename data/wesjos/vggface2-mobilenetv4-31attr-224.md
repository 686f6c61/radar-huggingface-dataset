# wesjos/vggface2-mobilenetv4-31attr-224

## Resumen

HoneyDog es un modelo compacto de clasificación de atributos faciales desarrollado por el usuario wesjos. Se trata de un modelo multi-tarea basado en la arquitectura MobileNetV4-Conv-Medium (variante de la familia MobileNetV4 de Google, publicada en arXiv:2404.10518) que en una sola pasada forward devuelve tres grupos softmax mutuamente excluyentes (edad, raza y forma de cara) más 22 atributos binarios, para un total de 25 cabezas de salida.

El modelo parte de pesos preentrenados en ImageNet-1K y se afina de extremo a extremo sobre el conjunto completo VGGFace2 (3.057.398 imágenes de caras y 8.414 identidades), con anotaciones de atributos de MAAD-Face. Con 9,1 millones de parámetros y un checkpoint de 70,4 MiB, está pensado para despliegue en entornos con recursos limitados donde se necesite análisis de atributos faciales en tiempo real.

Su relevancia radica en combinar una arquitectura móvil eficiente con una cobertura amplia de atributos faciales (25 salidas) en un único modelo, lo que evita encadenar múltiples clasificadores especializados. No es un modelo de la librería `transformers`: se carga mediante un script `inference.py` incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-Conv-Medium (timm, `mobilenetv4_conv_medium`) |
| Parametros totales | 9.108.850 (medidos en el checkpoint publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (etiquetas de salida en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, 70,4 MiB; contiene los state dict `model` y `ema`, con `use_ema: true`) |

## Arquitectura y entrenamiento

El backbone es MobileNetV4-Conv-Medium, una red convolucional diseñada para el ecosistema móvil que emplea bloques Universal Inverted Bottleneck y optimizaciones para aceleradores de bajo consumo. Sobre el backbone se añaden 25 cabezas de salida: tres cabezas softmax de 4 clases cada una (edad: Young, Middle_Aged, Senior, OTHER; raza: Asian, White, Black, OTHER; forma de cara: Oval_Face, Square_Face, Round_Face, OTHER) y 22 cabezas binarias con activación sigmoide y umbral 0,5.

El entrenamiento parte de pesos de ImageNet-1K y se realiza fine-tuning end-to-end sobre las 3.057.398 imágenes de VGGFace2 con anotaciones de MAAD-Face. La entrada es RGB redimensionada a 224×224 con interpolación bicúbica y normalización ImageNet (media y desviación estándar). La mejor época fue la 7 de un entrenamiento completo de 12 épocas. No se documenta el uso de RLHF ni DPO (no aplica a un clasificador de visión).

## Capacidades

- Clasificación de atributos faciales en una sola pasada forward: 3 grupos softmax (edad, raza, forma de cara) y 22 atributos binarios.
- Atributos binarios soportados: Beard, Eyeglasses, Obstructed_Forehead, Arched_Eyebrows, Male, Rosy_Cheeks, Wavy_Hair, Receding_Hairline, Bangs, Double_Chin, High_Cheekbones, Chubby, Brown_Eyes, Bags_Under_Eyes, Mouth_Closed, Smiling, Big_Nose, Heavy_Makeup, Wearing_Hat, Wearing_Earrings, Wearing_Necktie, Wearing_Lipstick.
- Salida estructurada con probabilidades por clase y confianza por atributo (diccionario JSON en el script de inferencia).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto ni realiza detección, alineación ni reconocimiento de identidad.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés.
- Modo de pensamiento (thinking) y visión generativa: no disponibles.

## Casos de uso

- Análisis de conjuntos de datos de caras para investigación: el modelo puede etiquetar automáticamente atributos en grandes volúmenes de imágenes (por ejemplo, para estudios demográficos o de sesgo en datasets) gracias a su bajo coste computacional y a las 25 salidas en una única pasada.
- Filtrado y moderación de contenido en plataformas: permite detectar atributos como Wearing_Hat, Eyeglasses o Smiling para clasificar imágenes antes de su publicación, con inferencia rápida en CPU o GPU de gama baja.
- Sistemas de recomendación de productos de moda o estética: los atributos de rostro y accesorios (gafas, sombrero, corbata, maquillaje) permiten personalizar sugerencias en aplicaciones móviles donde el modelo cabe en memoria.
- Automatización de etiquetado en pipelines de visión por computador: el modelo puede actuar como etapa de pre-anotación en un flujo de entrenamiento de otros modelos, reduciendo el trabajo manual de etiquetado de atributos faciales.
- Investigación sobre sesgos y demografía: los grupos de edad y raza, aunque ruidosos, permiten analizar la distribución de atributos en corpus de imágenes para auditorías de equidad, siempre con las advertencias de uso responsable.
- Aplicaciones de análisis de audiencia en entornos controlados: en cámaras de eventos o retail, el modelo puede estimar atributos agregados (sin identificación) para métricas de afluencia y perfiles agregados, con despliegue en dispositivos de borde.
- Prototipado rápido de interfaces de búsqueda facial por atributos: permite construir búsquedas por filtros (por ejemplo, "caras con gafas y sonrientes") sin necesidad de un sistema de reconocimiento de identidad.

## Benchmarks y rendimiento

Evaluación sobre un split de test congelado de 25.401 imágenes nunca vistas durante el entrenamiento (datos de `metrics.json`):

| Metrica | Valor |
|---|---:|
| Balanced accuracy macro | 95,45 % |
| F1 macro | 94,01 % |
| Atributo individual más débil (balanced accuracy) | 89,44 % (`age`) |
| Atributos con balanced accuracy < 60 % | 0 |
| Atributos con balanced accuracy < 80 % | 0 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (checkpoint de 70,4 MiB y 9,1 M de parámetros); en la práctica, unos pocos cientos de MB incluyendo buffers de activación para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs integradas o de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (incluso GTX 1050 o superiores) y en CPU.
- Opciones de despliegue: PyTorch nativo mediante el script `inference.py` incluido en el repositorio (no es compatible con `transformers`, vLLM, TGI ni Ollama). Requiere `torch`, `torchvision`, `timm` y `pillow`. Puede exportarse a ONNX o TorchScript para despliegue en producción, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo (9,1 M de parámetros, entrada 224×224) se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo comparte backbone con otros clasificadores basados en MobileNetV4-Conv-Medium de timm, pero no se han encontrado resultados de benchmarks frente a alternativas de clasificación de atributos faciales (como modelos basados en ResNet o EfficientNet entrenados sobre CelebA o MAAD-Face) en la documentación disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| HoneyDog (wesjos) | 9,1 M | Imagen 224×224 | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las etiquetas de atributos provienen de anotaciones del dataset (VGGFace2 + MAAD-Face); son gruesas, parcialmente ruidosas y la clase OTHER absorbe todo lo que queda fuera de las tres clases nombradas.
- VGGFace2 está sesgado hacia celebridades, por lo que las predicciones de edad, raza y forma de cara heredan ese sesgo.
- La precisión cae en caras ocluidas, de muy baja resolución o fuertemente rotadas; el modelo se entrenó con recortes de 224×224.
- Es un clasificador de una sola cara y una sola imagen: no realiza detección, alineación ni reconocimiento de identidad.
- Los atributos demográficos son sensibles: deben tratarse como estimaciones ruidosas para investigación o analítica de datasets, nunca como base para tomar decisiones sobre personas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de los datasets subyacentes (VGGFace2 y MAAD-Face) está sujeto a sus propias licencias, que deben respetarse.
- No es un modelo de `transformers`: los snippets automáticos de `pipeline()` del Hub no funcionan; es necesario usar el `inference.py` del repositorio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en atributos ambiguos o imágenes fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/vggface2-mobilenetv4-31attr-224
- Paper MobileNetV4: https://arxiv.org/abs/2404.10518
- Paper VGGFace2: https://arxiv.org/abs/1710.08092
- Paper MAAD-Face: https://arxiv.org/abs/2103.01806
- Repositorio timm (backbone): https://github.com/huggingface/pytorch-image-models
