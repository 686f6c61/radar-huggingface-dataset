# Tia-3575/leaf-classifier

## Resumen

`leaf-classifier` es un clasificador de imágenes de hojas de judía (bean leaf) desarrollado por el usuario Tia-3575 y publicado en Hugging Face. Está construido sobre una MobileNetV2 y se distribuye en formato ONNX y safetensors, con un total de 2.261.827 parámetros y un tamaño de repositorio de 0,1 GB. Su propósito declarado es docente ("teaching model") y el propio autor advierte explícitamente de que no debe usarse para decisiones reales sobre cultivos.

La versión v2 se reentrenó con aumento de datos para condiciones de poca luz después de que la precisión cayera en fotos más oscuras (otoño). Según la model card, la precisión en fotos de prueba es de 0,914 en verano y 0,945 en condiciones de poca luz. Es un modelo pequeño, ligero y de licencia MIT, pensado para demostraciones, aprendizaje y experimentación con clasificación de imágenes agrícolas.

No se dispone de información sobre idiomas, contexto (no aplica, es un modelo de visión) ni datos de entrenamiento detallados más allá de la mención al aumento de datos por poca luz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional para clasificación de imágenes) |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una red neuronal convolucional ligera diseñada para inferencia eficiente en dispositivos con recursos limitados. Con 2.261.827 parámetros, es un modelo compacto orientado a clasificación de imágenes, en este caso de hojas de judía.

La model card indica que la versión v2 se reentrenó con aumento de datos para poca luz ("poor-light augmentation") tras observar una caída de precisión en fotos más oscuras de otoño. No se especifican el número de imágenes de entrenamiento, la composición del dataset, el número de épocas ni si se aplicaron técnicas como destilación o ajuste fino. Tampoco se detalla el esquema de validación más allá de las cifras de precisión reportadas en verano (0,914) y con poca luz (0,945).

## Capacidades

- Clasificación de imágenes de hojas de judía (bean leaf) en categorías no especificadas en la información disponible.
- Inferencia ligera apta para dispositivos con recursos limitados gracias a MobileNetV2 y a los formatos ONNX y safetensors.
- Funcionamiento en condiciones de poca luz, según la mejora reportada en la versión v2.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a un modelo de visión).
- No se documentan capacidades de visión más allá de la clasificación de imágenes (sin detección, segmentación ni generación).

## Casos de uso

- Docencia y aprendizaje de visión por computador: el modelo sirve como ejemplo práctico de fine-tuning de MobileNetV2 y de despliegue en ONNX para estudiantes que quieran entender el flujo completo de un clasificador de imágenes.
- Demostraciones en aula o talleres: por su tamaño (0,1 GB) y su licencia MIT, se puede ejecutar en portátiles y Raspberry Pi para ilustrar inferencia en el borde.
- Prototipado de aplicaciones agrícolas: como base para experimentar con clasificación de hojas antes de entrenar un modelo propio con datos reales y validados.
- Pruebas de aumento de datos: el caso documentado (mejora con poca luz) sirve para estudiar el impacto de técnicas de data augmentation en condiciones de iluminación adversas.
- Integración en pipelines de ONNX Runtime: al distribuirse en ONNX, puede insertarse en flujos de inferencia existentes para validar latencia y consumo en distintos hardware.
- Benchmark educativo de comparación de arquitecturas: permite contrastar MobileNetV2 con otras CNN ligeras en tareas de clasificación de imágenes.
- Advertencia: no debe usarse para decisiones reales sobre cultivos, según indica el propio autor.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en fotos de prueba (verano) | 0,914 |
| Precision en fotos de prueba (poca luz) | 0,945 |

No se han publicado resultados de benchmarks estandar (MMLU, ImageNet, etc.) en la información disponible. Las únicas cifras reportadas son las de precisión en el conjunto de prueba propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,26 M de parámetros, el modelo ocupa del orden de unos pocos MB en pesos (el repositorio completo es de 0,1 GB). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en dispositivos embebidos (Raspberry Pi, Jetson Nano).
- Opciones de despliegue: ONNX Runtime (formato ONNX disponible), PyTorch/safetensors, y frameworks de inferencia ligeros compatibles con MobileNetV2.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tia-3575/leaf-classifier | 2,26 M | no aplica | 0,914 / 0,945 (precisión propia) | MIT | Hugging Face |
| MobileNetV2 (ImageNet) | ~3,5 M | no aplica | no disponible en esta ficha | Apache 2.0 (referencia) | Ampliamente disponible |
| EfficientNet-B0 | ~5,3 M | no aplica | no disponible en esta ficha | Apache 2.0 (referencia) | Ampliamente disponible |

No se dispone de datos de benchmarks comparativos directos en la información proporcionada; la comparativa se limita a arquitecturas ligeras de referencia.

## Limitaciones y advertencias

- Modelo declarado como docente ("teaching model"): el autor advierte explícitamente de que no debe usarse para decisiones reales sobre cultivos.
- Riesgo de alucinación/clasificación errónea: al ser un clasificador de imágenes, puede asignar categorías incorrectas en condiciones no vistas durante el entrenamiento.
- Sesgo potencial hacia las condiciones de iluminación y variedades presentes en el dataset de entrenamiento; la precisión reportada (0,914–0,945) procede de un conjunto de prueba propio no descrito en detalle.
- No se documentan las clases concretas ni el número de imágenes por clase, lo que dificulta evaluar su generalización.
- Licencia MIT: permite uso comercial, pero el autor desaconseja su uso en producción agrícola real.
- No hay información sobre idiomas, sesgos demográficos ni requisitos de atribución más allá de la licencia MIT.
- El modelo no incluye componente de texto, por lo que no aplican consideraciones de contexto o multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/Tia-3575/leaf-classifier
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
