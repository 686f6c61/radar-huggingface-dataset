# Nomi-coder/leaf-classifier

## Resumen

Leaf-classifier es un modelo de clasificación de imágenes basado en MobileNetV2, desarrollado por el usuario Nomi-coder y publicado en Hugging Face. Clasifica hojas de judía en tres categorías: mancha angular de la hoja (angular_leaf_spot), roya de la judía (bean_rust) y hoja sana (healthy). El modelo se ha obtenido mediante transfer learning a partir de google/mobilenet_v2_1.0_224, con un ajuste fino de 3 épocas y una tasa de aprendizaje de 0,001.

Con 2.261.827 parámetros, se trata de un modelo muy ligero pensado para tareas de clasificación de imágenes en el ámbito agrícola. Su propósito declarado es docente: forma parte del programa MK:U "AI for Strategic Impact" y el propio autor advierte explícitamente de que no debe usarse para decisiones reales sobre cultivos. A pesar de esa limitación declarada, su reducido tamaño y su licencia MIT lo convierten en un ejemplo útil para estudiar pipelines de transfer learning y despliegue de clasificadores ONNX en entornos con recursos limitados.

El modelo se distribuye en formatos ONNX y safetensors, con un tamaño de repositorio de 0,0 GB, lo que facilita su integración en aplicaciones de inferencia en el borde (edge) o en entornos educativos donde el coste computacional es un factor crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (google/mobilenet_v2_1.0_224, ajuste fino) |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, safetensors |
| Tarea | Clasificación de imágenes (image-classification) |
| Clases | angular_leaf_spot, bean_rust, healthy |
| Dataset de entrenamiento | AI-Lab-Makerere/beans |
| Precisión de validación | 0,955 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura MobileNetV2, una red convolucional ligera diseñada para inferencia eficiente en dispositivos con recursos limitados. Se ha partido de los pesos preentrenados de google/mobilenet_v2_1.0_224 (variante con factor de anchura 1,0 y resolución de entrada 224x224) y se ha realizado un ajuste fino mediante transfer learning sobre el dataset AI-Lab-Makerere/beans.

El entrenamiento se llevó a cabo durante 3 épocas con una tasa de aprendizaje de 0,001, en una ejecución identificada como `no_frozen_body1`, lo que sugiere que no se congeló el cuerpo de la red durante el ajuste. La precisión de validación alcanzada es de 0,955. No se dispone de información sobre el número de tokens (no aplica, al ser un modelo de visión), la composición detallada del dataset ni si se emplearon técnicas de aumento de datos o regularización adicionales.

## Capacidades

- Clasificación de imágenes de hojas de judía en tres clases: angular_leaf_spot, bean_rust y healthy.
- Inferencia ligera gracias a la arquitectura MobileNetV2 y al formato ONNX.
- Integración en pipelines de visión por computador con entrada de imagen de 224x224 píxeles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking mode), visión generativa ni audio.

## Casos de uso

- Docencia y formación en visión por computador: el modelo sirve como ejemplo práctico de transfer learning con MobileNetV2 para enseñar a estudiantes cómo ajustar un clasificador preentrenado sobre un dataset pequeño y cómo desplegarlo en ONNX.
- Prototipado de aplicaciones agrícolas: permite construir demos de clasificación de enfermedades foliares en hojas de judía para validar interfaces de usuario o flujos de captura de imágenes antes de invertir en modelos de mayor escala.
- Inferencia en el borde (edge computing): su reducido tamaño (2,26 M de parámetros) y su formato ONNX facilitan la ejecución en dispositivos con poca memoria, como Raspberry Pi o microcontroladores con aceleración, en entornos de laboratorio o aulas.
- Evaluación de pipelines de preprocesado de imagen: al ser un modelo sencillo y con precisión conocida (0,955 en validación), resulta útil para comparar técnicas de aumento de datos, normalización o redimensionado en un entorno controlado.
- Benchmarking de herramientas de despliegue: permite medir latencia y throughput de frameworks como ONNX Runtime, TensorFlow Lite o OpenVINO sobre un modelo pequeño y reproducible.
- Generación de material didáctico sobre sesgos y limitaciones: el propio autor advierte de que el modelo no debe usarse para decisiones reales, lo que lo convierte en un caso de estudio sobre la importancia de documentar limitaciones en model cards.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de validación | 0,955 |
| Dataset | AI-Lab-Makerere/beans |
| Épocas de entrenamiento | 3 |
| Tasa de aprendizaje | 0,001 |
| Ejecución | no_frozen_body1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de clasificación de imágenes y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en formato ONNX o safetensors, dado el reducido número de parámetros (2,26 M).
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo puede ejecutarse en CPU sin problemas. GPU como RTX 4090, A100 o H100 no son necesarias y estarían sobredimensionadas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, etc.) y también en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime, TensorFlow Lite, OpenVINO, o directamente con PyTorch/transformers si se carga el checkpoint en safetensors. No se ha confirmado soporte en vLLM, llama.cpp u Ollama (no aplica a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia de milisegundos en CPU moderna, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leaf-classifier (este modelo) | 2,26 M | no aplica (imagen 224x224) | 0,955 precisión validación (beans) | MIT | Hugging Face |
| MobileNetV2 estándar (google/mobilenet_v2_1.0_224) | ~3,5 M | no aplica (imagen 224x224) | Precisión ImageNet top-1 ~71,8 % | Apache 2.0 | Hugging Face / TF Hub |
| ResNet-50 | ~25,6 M | no aplica (imagen 224x224) | Precisión ImageNet top-1 ~76,1 % | Apache 2.0 (varía) | Hugging Face / torchvision |
| EfficientNet-B0 | ~5,3 M | no aplica (imagen 224x224) | Precisión ImageNet top-1 ~77,1 % | Apache 2.0 | Hugging Face / torchvision |

La comparativa se basa en características generales de arquitecturas de clasificación de imágenes; no se dispone de benchmarks directos del modelo leaf-classifier frente a estas alternativas en el mismo dataset.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es docente y no debe usarse para decisiones reales sobre cultivos.
- Entrenado únicamente con fotos bien iluminadas de un solo dataset (AI-Lab-Makerere/beans); no se ha probado con imágenes oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles; el dataset de entrenamiento puede introducir sesgos de iluminación, fondo o variedad de judía.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución, pero el uso previsto por el autor es educativo.
- Caveat para producción: la precisión de validación (0,955) se ha medido en el mismo dataset de entrenamiento; no hay evaluación en datos externos, por lo que el rendimiento real en campo podría ser inferior.
- No se dispone de información sobre el número de muestras del dataset ni sobre la distribución de clases.

## Enlaces

- Hugging Face: https://huggingface.co/Nomi-coder/leaf-classifier
- Dataset AI-Lab-Makerere/beans: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base google/mobilenet_v2_1.0_224: https://huggingface.co/google/mobilenet_v2_1.0_224
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
