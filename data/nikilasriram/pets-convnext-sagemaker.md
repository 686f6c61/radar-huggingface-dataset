# nikilasriram/pets-convnext-sagemaker

## Resumen

El modelo `nikilasriram/pets-convnext-sagemaker` es un clasificador de imágenes especializado en la identificación de 37 razas de perros y gatos. Se trata de un ajuste fino (fine-tuning) del modelo base `facebook/convnext-tiny-224`, una red neuronal convolucional de la familia ConvNeXt desarrollada por Meta AI, adaptada específicamente para la tarea de clasificación de razas animales. El autor, nikilasriram, lo entrenó como demostración para una clase de Computación Distribuida, empleando un trabajo de entrenamiento de Amazon SageMaker sobre una instancia ml.g6.xlarge.

El modelo resuelve el problema concreto de clasificar una imagen de un perro o gato en una de las 37 razas del dataset Oxford-IIIT Pet. Con 27,8 millones de parámetros, es un modelo compacto y ligero (0,2 GB de repositorio), lo que lo hace adecuado para despliegues con recursos limitados, incluyendo entornos de borde o navegador mediante transformers.js. Su relevancia actual radica en ser un ejemplo práctico y reproducible de un pipeline completo de entrenamiento en SageMaker con exportación a ONNX y safetensors.

La arquitectura subyacente es ConvNeXt-Tiny, un transformer convolucional moderno que combina diseño de redes convolucionales con innovaciones inspiradas en los Vision Transformers. El modelo alcanza un 93,2% de precisión de validación sobre el split empleado, un resultado sólido para una tarea de clasificación de grano fino con solo 5 épocas de entrenamiento. No obstante, su alcance es estrictamente limitado al dominio de razas de mascotas y no dispone de capacidades de generación de texto, razonamiento ni multilingüismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (red convolucional con diseño inspirado en transformers) |
| Parámetros totales | 27.848.581 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (se distribuye en safetensors y ONNX; cuantización int8 posible vía ONNX/transformers.js) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin entrada textual) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ConvNeXt-Tiny, una arquitectura convolucional pura que moderniza las CNN tradicionales adoptando decisiones de diseño de los Vision Transformers: kernels de convolución de mayor tamaño (7x7), normalización LayerNorm en lugar de BatchNorm, activación GELU y una estructura de bloques con proporción invertida (inverted bottleneck). Esta combinación permite obtener un rendimiento competitivo con ViTs manteniendo la eficiencia computacional de las convoluciones. El modelo base `facebook/convnext-tiny-224` opera sobre imágenes de 224x224 píxeles.

El ajuste fino se realizó sobre el dataset Oxford-IIIT Pet con un split estratificado 80/20 (1.480 imágenes de entrenamiento y 370 de validación), durante 5 épocas, en un trabajo de SageMaker sobre instancia ml.g6.xlarge con 214 segundos facturables. No se especifica en la información disponible si se emplearon técnicas de aumento de datos, regularización adicional, RLHF/DPO (no aplicable a clasificación) ni una función de pérdida concreta más allá de la estándar de entropía cruzada para clasificación. El modelo se exportó también a ONNX para su uso con transformers.js.

## Capacidades

- Clasificación de imágenes de perros y gatos en 37 razas concretas.
- Identificación de 12 razas felinas (Abyssinian, Bengal, Birman, Bombay, British Shorthair, Egyptian Mau, Maine Coon, Persian, Ragdoll, Russian Blue, Siamese, Sphynx).
- Identificación de 25 razas caninas (American Bulldog, American Pit Bull Terrier, Basset Hound, Beagle, Boxer, Chihuahua, English Cocker Spaniel, English Setter, German Shorthaired, Great Pyrenees, Havanese, Japanese Chin, Keeshond, Leonberger, Miniature Pinscher, Newfoundland, Pomeranian, Pug, Saint Bernard, Samoyed, Scottish Terrier, Shiba Inu, Staffordshire Bull Terrier, Wheaten Terrier, Yorkshire Terrier).
- Inferencia mediante pipeline de transformers (`image-classification`).
- Ejecución en navegador mediante ONNX y transformers.js.
- Compatible con endpoints de SageMaker.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.

## Casos de uso

- Clasificación automática de fotos de mascotas en aplicaciones de gestión de imágenes: el modelo puede etiquetar automáticamente fotos de perros y gatos por raza, facilitando la organización y búsqueda en bibliotecas fotográficas personales o plataformas de adopción.
- Aplicaciones móviles o web de identificación de razas para usuarios: gracias a su tamaño reducido (0,2 GB) y a la exportación ONNX, puede ejecutarse en el navegador con transformers.js, ofreciendo una experiencia interactiva sin enviar imágenes a un servidor.
- Filtrado y moderación en plataformas de adopción de animales: clasificar las imágenes subidas por los usuarios para verificar que corresponden a la raza declarada y agilizar la revisión manual.
- Demostración educativa de pipelines de MLOps: sirve como ejemplo reproducible de entrenamiento en SageMaker, exportación a ONNX y despliegue, útil en cursos de computación distribuida y machine learning.
- Análisis de datos en refugios de animales: procesar lotes de fotografías para generar estadísticas de razas presentes en un refugio, apoyando la planificación de recursos y la caracterización de la población animal.
- Prototipado rápido de clasificadores de imagen en entornos con recursos limitados: al ser un modelo pequeño y con licencia abierta, puede servir como base para fine-tuning adicional en dominios relacionados (otras especies, razas o condiciones).
- Integración en endpoints de SageMaker para servicios de inferencia gestionada: el modelo es compatible con despliegues en endpoints de AWS, permitiendo servir clasificaciones a escala dentro del ecosistema de Amazon.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión de validación (Oxford-IIIT Pet, split 80/20) | 93,2% |
| Épocas de entrenamiento | 5 |
| Imágenes de entrenamiento | 1.480 |
| Imágenes de validación | 370 |
| Tiempo de entrenamiento (facturable) | 214 segundos (ml.g6.xlarge) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje. Tampoco se proporcionan métricas desglosadas por raza, matriz de confusión ni comparación con otros clasificadores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 dado el tamaño del modelo (27,8 M de parámetros, ~111 MB en FP32). En FP16 o int8, el consumo se reduce aún más.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere GPU de datacenter. Una NVIDIA T4, RTX 3060 o superior ofrece un rendimiento holgado. El entrenamiento se realizó en una instancia ml.g6.xlarge (GPU NVIDIA L4).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, transformers.js (navegador), endpoints de SageMaker, y potencialmente llama.cpp no aplica (no es un modelo de lenguaje). vLLM y TGI no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido, se espera una latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nikilasriram/pets-convnext-sagemaker | 27,8 M | Clasificación 37 razas | 93,2% (val) | cc-by-sa-4.0 | Hugging Face |
| facebook/convnext-tiny-224 (base) | 28,6 M | Clasificación ImageNet-1k | no disponible | cc-by-nc-4.0 (según modelo base) | Hugging Face |
| Otros clasificadores Oxford-IIIT Pet | no disponible | Clasificación 37 razas | no disponible | variable | no disponible |

La comparación con alternativas específicas para Oxford-IIIT Pet no está disponible en la información proporcionada. El modelo base ConvNeXt-Tiny está entrenado en ImageNet-1k (1.000 clases) y no es directamente comparable en la tarea de razas de mascotas sin un ajuste fino previo. No se dispone de datos de otros clasificadores de razas en la información consultada.

## Limitaciones y advertencias

- El modelo solo clasifica 37 razas concretas; cualquier imagen de otra raza, especie o animal será forzada a una de las 37 clases, produciendo predicciones incorrectas con alta confianza potencial.
- Riesgo de sesgo hacia las razas y las condiciones de imagen presentes en Oxford-IIIT Pet: el dataset tiene un número limitado de imágenes por raza y puede no representar variaciones de iluminación, ángulo, edad o mestizaje.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso que requiera estas capacidades es inadecuado.
- La licencia cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es importante verificar la compatibilidad con el uso comercial previsto. El modelo base facebook/convnext-tiny-224 tiene su propia licencia (cc-by-nc-4.0 según la información del modelo base), lo que puede imponer restricciones adicionales no comerciales.
- El entrenamiento fue una demostración de clase con solo 5 épocas y 1.480 imágenes; no se documentan técnicas de calibración, validación cruzada ni evaluación en un conjunto de test independiente, por lo que la cifra de 93,2% corresponde al conjunto de validación del mismo split.
- No se proporcionan métricas por clase ni análisis de errores, por lo que el rendimiento en razas visualmente similares (por ejemplo, Shiba Inu vs. Akita, o razas de pelo corto) puede ser inferior a la media.
- El modelo no dispone de información sobre idiomas ni texto, por lo que no aplica la evaluación multilingüe.
- Para producción, se recomienda validar el modelo con imágenes del dominio objetivo y considerar la posibilidad de reentrenamiento o ajuste con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/nikilasriram/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper del dataset (Parkhi et al., "Cats and Dogs", CVPR 2012): no disponible como enlace directo en la información proporcionada
- Repositorio de transformers.js: no disponible como enlace directo en la información proporcionada
- Documentación de SageMaker: no disponible como enlace directo en la información proporcionada
