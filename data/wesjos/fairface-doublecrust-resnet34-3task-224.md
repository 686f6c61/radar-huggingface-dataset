# wesjos/fairface-doublecrust-resnet34-3task-224

## Resumen

FairFace-DoubleCrust-ResNet34-3Task-224 es un modelo de clasificacion de imagenes basado en ResNet-34 (preentrenado en ImageNet-1k) y ajustado sobre el dataset FairFace para predecir tres atributos faciales: raza (7 clases), genero (2 clases) y edad (9 tramos ordenados). Lo desarrolla el usuario wesjos y se distribuye en Hugging Face bajo licencia CC BY 4.0.

El modelo tiene 21.293.393 parametros y recibe imagenes RGB de 224x224 con normalizacion ImageNet estandar. Su interes radica en que supera al baseline oficial de ResNet-34 en las tres tareas (race +1,85 pp, gender +0,65 pp, age +1,13 pp; media +1,21 pp) con el mismo presupuesto de parametros, y en que incluye una version de despliegue OpenVINO INT8 de 20,6 MB que corre en CPU a 2,2 ms por fotograma con una perdida de precision de como maximo 0,21 pp.

Esta pensado para investigacion sobre atributos faciales y auditoria de sesgo, no para sistemas de decision automatizada de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual, backbone ImageNet-1k) |
| Parametros totales | 21.293.393 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | FP32 (PyTorch) y OpenVINO INT8 (20,6 MB) |
| Idiomas soportados | no aplica (modelo de vision); metadatos en ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`model.pt`); version OpenVINO INT8 |

## Arquitectura y entrenamiento

Backbone ResNet-34 preentrenado en ImageNet-1k, con cabeza de clasificacion para tres tareas simultaneas: raza (7 clases), genero (2 clases) y edad (9 clases ordenadas). La entrada es RGB de 224x224 con normalizacion mean=(0.485, 0.456, 0.406) y std=(0.229, 0.224, 0.225). La model card indica que el modelo se entrena con destilacion desde el mismo backbone ("同基座蒸馏"), manteniendo la misma arquitectura y presupuesto de parametros que el baseline oficial de ResNet-34.

Los datos provienen de FairFace (Karkkainen & Joo, WACV 2021), con 97.698 imagenes originales. El autor aplica deduplicacion por SHA-256 y obtiene una particion de train 77.926 / selection 8.659 / test 10.931, con interseccion nula entre las tres particiones y ninguna imagen del train oficial en el test. El conjunto de test esta congelado. No se detalla el numero de epocas, la funcion de perdida ni si se emplearon tecnicas de aumento de datos o regularizacion.

## Capacidades

- Clasificacion de raza en 7 clases a partir de una imagen facial de 224x224.
- Clasificacion de genero en 2 clases.
- Clasificacion de edad en 9 tramos ordenados, con MAE de 0,4139 tramos y una tasa de acierto en +-1 tramo del 97,37%.
- Salida en forma de logits para cada una de las tres cabezas.
- Inferencia en CPU mediante la version OpenVINO INT8 a 2,2 ms por fotograma.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modo de razonamiento: es un clasificador de vision puro.

## Casos de uso

- Auditoria de sesgo en datasets de vision: el modelo permite estimar la distribucion de atributos demograficos percibidos en un conjunto de imagenes y comparar el rendimiento por subgrupo (genero x raza) para detectar disparidades antes de entrenar otros modelos.
- Analisis de representatividad en corpus de imagenes: clasificando raza, genero y edad sobre muestras de un dataset propio se puede comprobar si la composicion demografica es equilibrada frente a la poblacion objetivo.
- Investigacion academica en reconocimiento de atributos faciales: sirve como linea base reproducible con particion de test congelada y metricas publicadas (accuracy y macro-F1) para comparar tecnicas de destilacion o ajuste fino.
- Evaluacion comparativa de modelos de vision: al superar al baseline ResNet-34 en las tres tareas con el mismo numero de parametros, es un punto de referencia para medir mejoras de metodos de entrenamiento en tareas multi-salida.
- Despliegue en entornos con CPU sin GPU: la version OpenVINO INT8 de 20,6 MB a 2,2 ms por fotograma permite procesar lotes grandes de imagenes en servidores sin acelerador grafico, por ejemplo para anotar automaticamente un corpus de investigacion.
- Validacion de pipelines de preprocesado: la especificacion exacta de normalizacion y resolucion (224x224, mean y std de ImageNet) lo hace util para verificar que un pipeline de inferencia produce las mismas predicciones que el entrenamiento.
- Filtrado y curaduria de datasets de imagenes: para descartar o etiquetar imagenes con atributos concretos en un conjunto de entrenamiento, siempre que se respeten las restricciones de uso de la model card.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test congelado de 10.931 imagenes (FairFace oficial val deduplicado):

| Tarea | Accuracy | Macro-F1 |
|---|---:|---:|
| Raza (7 clases) | 73,81% | 73,63% |
| Genero (2 clases) | 95,05% | 95,04% |
| Edad (9 tramos) | 61,60% | 58,08% |

Metricas agregadas: accuracy media de 76,82%; edad con MAE de 0,4139 tramos y acierto en +-1 tramo del 97,37%.

Mejora frente al baseline oficial de ResNet-34 con el mismo presupuesto de parametros: race +1,85 pp, gender +0,65 pp, age +1,13 pp, media +1,21 pp, con intervalos de confianza por bootstrap emparejado positivos en las tres tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 200-400 MB para pesos y activaciones de un lote pequeno, dado que el modelo tiene 21,3 millones de parametros y una entrada de 224x224.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, A100, H100). El modelo es muy pequeno y no aprovecha GPU de gama alta de forma significativa; el cuello de botella sera la carga de imagenes.
- Cabe en cualquier GPU de consumo actual y tambien en CPU: la version OpenVINO INT8 se ejecuta a 2,2 ms por fotograma en CPU.
- Opciones de despliegue: PyTorch (`torch`, `torchvision`, `pillow`) mediante el script `inference` incluido en el repo; OpenVINO Runtime para la version INT8; exportacion a TorchScript u ONNX no documentada pero viable por la arquitectura estandar.
- Latencia y throughput: 2,2 ms por fotograma en CPU con OpenVINO INT8. No se publican cifras de throughput en GPU ni de latencia en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tareas | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FairFace-DoubleCrust-ResNet34-3Task-224 | 21,3 M | 224x224 RGB | race, gender, age | vision | CC BY 4.0 | Hugging Face |
| ResNet-34 (ImageNet-1k) | 21,3 M | 224x224 RGB | clasificacion ImageNet | vision | ver pagina del release | torchvision |
| Baseline oficial FairFace ResNet-34 | no disponible en la informacion | no disponible | race, gender, age | vision | no disponible | no disponible |

El autor compara explicitamente su modelo con el baseline oficial de ResNet-34 sobre FairFace, con las mejoras ya citadas. No se dispone de datos de otros modelos de atributos faciales (por ejemplo, clasificadores basados en ViT o en redes mas grandes) en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido: la model card indica explicitamente que el modelo es para investigacion y auditoria de equidad y que no debe usarse en vigilancia, verificacion de identidad, contratacion, credito ni decisiones automatizadas de alto riesgo.
- Test reutilizado: el test congelado se ha usado 8 veces en el proyecto, por lo que las metricas son descriptivas y no tienen valor de confirmacion independiente.
- Semilla unica: solo se entreno con una semilla aleatoria; las diferencias inferiores a 0,3 pp deben considerarse ruido.
- Sesgo y errores por subgrupo: los limites entre razas (especialmente Latino, Middle Eastern, Indian y White) son ambiguos; la edad es la tarea mas debil (61,60% de accuracy); algunas subpoblaciones de genero x raza presentan tasas de error significativamente mas altas.
- Alucinacion y significados: las etiquetas provienen de la anotacion de FairFace y no representan la identidad real ni la autopercepcion de las personas fotografiadas.
- Licencia: CC BY 4.0 permite uso comercial con atribucion, pero las imagenes de origen (YFCC100M) tienen licencias diversas y el uso de los pesos esta condicionado por las restricciones eticas de la model card.
- Idiomas: no aplica; el modelo solo procesa imagenes. Los metadatos y la model card estan en ingles y chino.
- Sin datos de robustez: no se publican resultados frente a oclusiones, cambios de iluminacion, angulos de camara o resoluciones distintas de 224x224.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/fairface-doublecrust-resnet34-3task-224
- Paper de FairFace (Karkkainen & Joo, WACV 2021): https://arxiv.org/abs/1908.04913
- Dataset FairFace: https://github.com/joojs/fairface
- ResNet original (He et al.): https://arxiv.org/abs/1512.03385
- OpenVINO Runtime: https://docs.openvino.ai/
