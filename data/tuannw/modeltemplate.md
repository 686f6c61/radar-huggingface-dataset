# tuannw/ModelTemplate

## Resumen

ModelTemplate es un repositorio de modelos ONNX cuantizados a INT8 mediante nodos Q/DQ (Quantize/Dequantize) publicado por el usuario tuannw. No se trata de un modelo de lenguaje generativo, sino de una coleccion de backbones y detectores de vision ya entrenados, reempaquetados para que TensorRT 10/11 en modo strongly typed los compile directamente a motores INT8. El repositorio sirve de infraestructura de inferencia para el proyecto ModelTemplate del mismo autor, que entrena cabezas MLP de clasificacion sobre estas representaciones.

El paquete incluye tres variantes: un backbone ResNet50 (procedente del ONNX Model Zoo, convertido de QLinear a Q/DQ), un backbone DINOv3 ConvNeXt-Tiny con nodos Q/DQ insertados manualmente y calibrado sobre COCO, y el detector NVIDIA PeopleNet (DetectNet_v2 con ResNet34 podado). Los dos backbones producen embeddings (2048 y 768 dimensiones respectivamente) que alimentan una cabeza MLP cuantizada tambien a INT8.

Su relevancia es practica y de despliegue: ofrece artefactos listos para compilar con TensorRT en GPUs de borde, con la advertencia explicita de que los motores deben construirse en la GPU y version de TensorRT de destino. El tamano del repositorio es de 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: ResNet50, DINOv3 ConvNeXt-Tiny (backbones) y DetectNet_v2 con ResNet34 podado (detector) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | INT8 con nodos Q/DQ (formato ONNX); calibracion INT8 para PeopleNet |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | mixta: Apache-2.0 (ResNet50), DINOv3 License (ConvNeXt-Tiny), NVIDIA Open Model License (PeopleNet) |
| Formato de pesos | ONNX (INT8 Q/DQ); motores TensorRT generados en destino |

## Arquitectura y entrenamiento

El repositorio no entrena modelos desde cero: redistribuye pesos ya entrenados en formato ONNX con anotaciones de cuantizacion. El ResNet50 proviene del ONNX Model Zoo (`resnet50-v1-12-int8`) y se ha transformado de operadores QLinear a pares QuantizeLinear/DequantizeLinear para que TensorRT en modo strongly typed los interprete correctamente. El DINOv3 ConvNeXt-Tiny lleva nodos Q/DQ colocados a mano y calibrados sobre COCO. PeopleNet es un detector DetectNet_v2 basado en ResNet34 podado, cuya cache de calibracion INT8 de NGC se ha convertido a formato Q/DQ.

La innovacion principal es el empaquetado para despliegue: cada carpeta contiene su propia model card y licencia, y los motores TensorRT se compilan en la GPU objetivo porque estan ligados a la GPU y a la version de TensorRT. Las entradas son imagenes uint8 de tamano arbitrario `[N,H,W,3]` para los backbones (salida de embedding INT8 `[N,2048]` y `[N,768]`) y tensores float `[N,3,544,960]` RGB normalizados a /255 para PeopleNet, que devuelve mapas de cobertura `[N,3,34,60]` y cajas `[N,12,34,60]`.

## Capacidades

- Extraccion de caracteristicas visuales con ResNet50 (embedding de 2048 dimensiones) y DINOv3 ConvNeXt-Tiny (embedding de 768 dimensiones).
- Clasificacion de imagenes mediante la cabeza MLP INT8 que entrena el proyecto ModelTemplate (`train.py` con `--backbone resnet50|convnext`).
- Deteccion de personas y objetos con PeopleNet, con salidas de cobertura y cajas delimitadoras.
- Entrada de imagenes de resolucion variable en los backbones (tamano libre `[N,H,W,3]`).
- Inferencia INT8 acelerada por TensorRT 10/11 en GPUs de borde.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Clasificacion de imagenes en produccion: cargar el backbone ResNet50 o ConvNeXt-Tiny Q/DQ, compilar el motor TensorRT en la GPU de destino y conectar la cabeza MLP entrenada para tareas de clasificacion con latencia INT8.
- Deteccion de personas en video vigilancia: PeopleNet procesa fotogramas de 544x960 y devuelve cajas y coberturas, adecuado para conteo y seguimiento en dispositivos de borde.
- Extraccion de embeddings para busqueda visual: usar las salidas de 2048 o 768 dimensiones como vectores de caracteristicas para indexacion y similitud.
- Pipelines de vision en GPUs de consumo o embebidas: al ser INT8 y compilarse con TensorRT, encaja en despliegues con presupuesto de VRAM reducido.
- Preprocesado para modelos mayores: los embeddings INT8 sirven como entrada a cabezas ligeras o clasificadores downstream sin reentrenar el backbone.
- Prototipado de clasificadores personalizados: el flujo `train.py <dataset> --backbone ...` permite entrenar la cabeza MLP sobre un dataset propio manteniendo el backbone congelado y cuantizado.
- Benchmarking de cuantizacion: comparar precision y latencia entre el backbone en FP32 y su version Q/DQ INT8 en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,2 GB, por lo que los backbones individuales son ligeros y caben holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU compatible con TensorRT 10/11; el autor orienta el paquete a despliegue en borde. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: previsiblemente compatible con tarjetas NVIDIA modernas con soporte INT8, aunque no se detalla la lista.
- Despliegue: TensorRT 10/11 en modo strongly typed, compilando el motor en la GPU y version de TensorRT de destino. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModelTemplate (este repo) | no disponible | no aplica | ONNX INT8 Q/DQ | mixta | Hugging Face |
| ONNX Model Zoo resnet50-v1-12-int8 | no disponible | no aplica | ONNX QLinear INT8 | Apache-2.0 | ONNX Model Zoo |
| DINOv3 ConvNeXt-Tiny original | no disponible | no aplica | PyTorch | DINOv3 License | Meta |
| NVIDIA PeopleNet (NGC) | no disponible | no aplica | TensorRT/ONNX | NVIDIA Open Model License | NGC |

La comparativa se limita a los modelos de origen, ya que el repositorio no aporta metricas propias ni alternativas evaluadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Los motores TensorRT estan ligados a la GPU y a la version de TensorRT; hay que recompilarlos en cada destino.
- La cuantizacion INT8 puede degradar la precision respecto a FP32; no se publican metricas de perdida de exactitud.
- Licencia mixta: cada subcarpeta tiene su propia licencia (Apache-2.0, DINOv3 License, NVIDIA Open Model License); el uso comercial depende de la variante concreta y debe revisarse caso por caso.
- El repositorio no registra descargas ni likes, lo que sugiere poca validacion externa.
- No se documentan sesgos, idiomas ni limites de resolucion de entrada mas alla de los indicados.
- Riesgo de alucinacion no aplica, pero si el riesgo de falsos positivos/negativos en la deteccion de PeopleNet segun el umbral de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/tuannw/ModelTemplate
- Model card / licencia: https://huggingface.co/tuannw/ModelTemplate/blob/main/README.md
- Repositorio del proyecto: https://github.com/tuan2k33/ModelTemplate
- Subcarpeta ResNet50: https://huggingface.co/tuannw/ModelTemplate/tree/main/resnet50-qdq-int8
- Subcarpeta DINOv3 ConvNeXt-Tiny: https://huggingface.co/tuannw/ModelTemplate/tree/main/dinov3-convnext-tiny-qdq-int8
- Subcarpeta PeopleNet: https://huggingface.co/tuannw/ModelTemplate/tree/main/peoplenet-qdq-int8
