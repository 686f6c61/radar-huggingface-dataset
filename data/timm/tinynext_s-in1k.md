# timm/tinynext_s.in1k

## Resumen

TinyNeXt es una familia de transformadores de visión híbridos disenada especificamente para aplicaciones TinyML y despliegue en el borde (edge). El modelo `tinynext_s.in1k` es la variante pequena de esta familia, con 1,31 millones de parametros, y ha sido entrenado sobre ImageNet-1k por los autores del articulo. La implementacion disponible en Hugging Face es una conversion del checkpoint oficial al formato de diccionario de estado de `timm` (PyTorch Image Models), mantenida por el equipo de timm.

La relevancia de este modelo radica en su diseno para entornos con recursos extremadamente limitados: solo 0,3 GMACs y 4,5 millones de activaciones para una entrada de 224x224 pixeles. Esto lo hace adecuado para microcontroladores y dispositivos de borde donde los transformadores de vision convencionales no caben. La innovacion principal es el uso de atencion de una sola cabeza tipo "Lean Single-Head Self-Attention", que reduce las operaciones limitadas por memoria, combinada con un diseno macro que alterna bloques convolucionales y de atencion segun la profundidad.

El modelo se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones, y esta integrado en la libreria `timm` para su uso directo mediante `timm.create_model`. Su tamano de repositorio es practicamente nulo (0.0 GB reportado), lo que refleja la ligereza del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision hibrido (convoluciones + atencion) |
| Parametros totales | 1.323.064 (1,31 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| GMACs | 0,3 |
| Activaciones | 4,5 M |
| Tamano de imagen | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

TinyNeXt emplea una arquitectura hibrida que combina bloques convolucionales y de atencion en funcion de la profundidad de la red. Concretamente, las dos primeras etapas usan bloques convolucionales con residual invertido (inverted-residual convolution blocks), la tercera etapa emplea bloques de atencion y la etapa final utiliza bloques convolucionales con squeeze-and-excitation. La innovacion clave es la "Lean Single-Head Self-Attention", que reduce las operaciones limitadas por memoria en comparacion con la atencion multi-cabeza convencional, algo critico en dispositivos TinyML donde el ancho de banda de memoria es el cuello de botella.

El modelo fue entrenado por los autores del articulo sobre ImageNet-1k y posteriormente convertido al formato de `timm`. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de ImageNet-1k, ni sobre el uso de RLHF/DPO (tecnicas no aplicables a un clasificador de imagenes). El articulo asociado fue publicado en ICCV 2025.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de mapas de caracteristicas multi-escala mediante `features_only=True`, con salidas de formas [1, 32, 56, 56], [1, 64, 28, 28], [1, 96, 14, 14] y [1, 192, 7, 7].
- Generacion de embeddings de imagen eliminando la capa de clasificacion (`num_classes=0`) o usando `forward_head(..., pre_logits=True)`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente visual).
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion de imagenes en microcontroladores y dispositivos de borde: con 1,31 M de parametros y 0,3 GMACs, el modelo cabe en MCUs con memoria limitada y puede ejecutar inferencia en tiempo real sobre imagenes de 224x224, por ejemplo en sensores de camara inteligentes.
- Deteccion de presencia o categoria de objetos en sistemas embebidos: usando la salida de clasificacion de ImageNet-1k se puede reutilizar como extractor de caracteristicas para tareas de filtrado visual en puertas automaticas o sistemas de vigilancia de bajo consumo.
- Extraccion de caracteristicas para busqueda por similitud visual: generando embeddings con `num_classes=0`, se puede indexar un catalogo de imagenes y realizar recuperacion por similitud en entornos con recursos limitados.
- Preprocesamiento en pipelines de vision por computador: los mapas de caracteristicas multi-escala permiten alimentar cabezales ligeros de deteccion o segmentacion en dispositivos de borde.
- Prototipado rapido de clasificadores personalizados: al estar integrado en `timm`, se puede hacer fine-tuning de la cabeza de clasificacion sobre un dataset propio con muy pocos recursos de computo.
- Educacion e investigacion en TinyML: sirve como referencia para estudiar el equilibrio entre convoluciones y atencion en modelos de vision de muy bajo coste computacional.
- Sistemas de bajo consumo en IoT industrial: clasificacion de imagenes de inspeccion visual en lineas de produccion donde no es viable desplegar un modelo grande.

## Benchmarks y rendimiento

Resultados de validacion en ImageNet-1k evaluados en `timm` (interpolacion bicubica, `crop_pct=0.875`):

| Modelo | Parametros (M) | Tamano de imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| tinynext_t.in1k | 1,03 | 224 | 71,544 | 90,248 |
| tinynext_s.in1k | 1,31 | 224 | 72,706 | 90,928 |
| tinynext_m.in1k | 2,33 | 224 | 75,294 | 92,244 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado el reducido numero de parametros (1,31 M) y activaciones (4,5 M). En FP16 o cuantizacion INT8 el consumo es aun menor.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo esta pensado para CPU, microcontroladores y aceleradores de borde (Coral, NPU integradas, etc.). En GPU, una RTX 4090 o A100 no aportan ventaja practica por el cuello de botella de lanzamiento de kernels.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: `timm` (PyTorch), exportacion a ONNX, TFLite o formatos para microcontroladores. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el bajo numero de GMACs (0,3) se espera latencia de milisegundos en CPU moderna y sub-milisegundo en aceleradores de borde, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| tinynext_s.in1k | 1,31 | 224x224 | 72,706 | MIT | Hugging Face (timm) |
| tinynext_t.in1k | 1,03 | 224x224 | 71,544 | MIT | Hugging Face (timm) |
| tinynext_m.in1k | 2,33 | 224x224 | 75,294 | MIT | Hugging Face (timm) |

No se dispone en la informacion proporcionada de comparaciones con modelos de otras familias (por ejemplo, MobileNet, EfficientNet o ViT ligeros) con datos verificables, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no razona y no soporta dialogos ni agentes.
- Entrenado unicamente sobre ImageNet-1k (1000 clases genericas); su rendimiento en dominios especializados (medicina, industria, satelite) requerira fine-tuning.
- Riesgo de sesgos heredados de ImageNet-1k: las predicciones pueden reflejar desequilibrios de clase y sesgos culturales del dataset original.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza cuando la imagen de entrada se aleja de la distribucion de entrenamiento.
- Sin soporte linguistico ni multilingue; la etiqueta "idiomas" no aplica.
- Licencia MIT permite uso comercial sin restricciones, pero se recomienda citar el articulo original y el proyecto `timm` en publicaciones.
- No se documentan tecnicas de calibracion ni temperaturas de softmax recomendadas; en produccion conviene validar la calibracion de las probabilidades.
- El modelo es extremadamente pequeno, por lo que su precision (72,7% Top-1) es modesta frente a modelos de mayor tamano; adecuado solo cuando el coste computacional es el factor limitante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/tinynext_s.in1k
- Repositorio original TinyNeXt: https://github.com/yuffeenn/TinyNeXt
- Articulo (ICCV 2025): https://doi.org/10.1109/ICCV51701.2025.01852
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia MIT: https://opensource.org/license/mit
