# train-org/dfine-small-coco-object-detection-ade20k-things-det

## Resumen

dfine-small-coco-object-detection-ade20k-things-det es un modelo de deteccion de objetos derivado de D-FINE (ustc-community/dfine-small-coco), un detector de la familia DETR desarrollado por el grupo de investigacion de la Universidad de Ciencia y Tecnologia de China (USTC). Este checkpoint concreto ha sido afinado por el usuario train-org mediante Hugging Face Jobs sobre un dataset no especificado en la model card, presumiblemente relacionado con las anotaciones de objetos "things" del dataset ADE20K, a juzgar por el nombre del repositorio. El modelo hereda la arquitectura D-FINE en su variante small, con aproximadamente 10,27 millones de parametros, y se distribuye bajo licencia Apache 2.0.

La relevancia de este checkpoint es limitada y fundamentalmente experimental: se trata de un ajuste fino automatico con una model card generada por el Trainer, sin documentacion sobre el dataset de entrenamiento, sin resultados de benchmarks publicados en el model-index y con cero descargas y cero likes en el momento de la consulta. Su interes practico radica en servir como ejemplo de pipeline de fine-tuning de detectores D-FINE con infraestructura gestionada (HF Jobs) y como posible punto de partida para tareas de deteccion en dominios con vocabulario de clases distinto al de COCO.

Los resultados declarados en el conjunto de evaluacion son modestos: mAP50-95 de 0,2399, mAP50 de 0,3408 y mAP75 de 0,2610, con una perdida de validacion de 1,7955 tras 1000 pasos de entrenamiento. Estos valores son notablemente inferiores a los que alcanza el modelo base sobre COCO, lo que sugiere un dominio de destino distinto y probablemente mas dificil, o un ajuste fino incompleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector tipo DETR con refinamiento iterativo de bounding boxes) |
| Parametros totales | 10.269.165 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase dependen del dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | object-detection |
| Modelo base | ustc-community/dfine-small-coco |
| Framework | Transformers 5.27.0, PyTorch 2.15.0+cu132 |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos de la familia DETR que introduce un mecanismo de refinamiento iterativo de las predicciones de cajas delimitadoras, combinando la simplicidad de los detectores end-to-end sin anchors con una mayor precision en la localizacion. La variante small emplea un backbone ligero y un decoder compacto, lo que explica su reducido numero de parametros (10,27 M), muy por debajo de detectores clasicos como Faster R-CNN o de variantes mayores de DETR. El modelo base fue entrenado originalmente sobre COCO con las 80 clases estandar.

El ajuste fino documentado en la model card se realizo con Hugging Face Jobs sobre hardware `a10g-small`, con un learning rate de 2e-4, batch total de 32 (batch de 16 con acumulacion de gradiente de 2), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 10 % y 1000 pasos de entrenamiento en total. La perdida de entrenamiento descendio de 24,66 a 21,57 y la de validacion de 2,00 a 1,80, con mejoras sostenidas pero decrecientes en mAP a lo largo de las aproximadamente 6,17 epocas registradas. No se documenta composicion del dataset, numero de imagenes, ni si se aplicaron tecnicas de aumento de datos o congelacion de capas.

## Capacidades

- Deteccion de objetos en imagenes: produce cajas delimitadoras con etiquetas de clase y puntuaciones de confianza, en el formato estandar de la pipeline `object-detection` de Transformers.
- Inferencia end-to-end sin post-procesado NMS obligatorio, gracias al diseno DETR de asignacion uno-a-uno.
- Capacidad de ajuste fino sobre vocabularios de clases personalizados, como demuestra este checkpoint.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multimodales mas alla de la vision.
- No dispone de modo thinking, audio ni procesamiento de lenguaje natural.
- El soporte multilingue no aplica; las etiquetas de clase dependen exclusivamente del dataset de entrenamiento.

## Casos de uso

- Deteccion de objetos "things" en imagenes de interiores y escenas: el modelo puede emplearse para localizar objetos cotidianos en fotografias de escenas, aprovechando el ajuste sobre el subconjunto de anotaciones de objetos de ADE20K si esa es efectivamente la fuente de datos.
- Prototipado rapido de pipelines de deteccion: al ser un modelo de solo 10,27 M de parametros y formato safetensors, es adecuado para validar integraciones con la API de Transformers antes de escalar a modelos mayores.
- Segmentacion previa a tareas de analisis de escena: las cajas generadas pueden alimentar modulos posteriores de clasificacion, conteo o segmentacion en aplicaciones de vision por computador.
- Educacion y experimentacion con DETR: sirve como ejemplo reproducible de fine-tuning de D-FINE con HF Jobs, con hiperparametros y curvas de entrenamiento documentadas.
- Investigacion sobre dominio cruzado: util para estudiar como se degrada el rendimiento de un detector COCO al transferirlo a un vocabulario distinto, comparando los mAP declarados con los del modelo base.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida en experimentos academicos o internos.
- No se recomienda su uso en produccion sin una evaluacion previa sobre el dominio objetivo, dado el bajo mAP reportado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluacion (no se especifica el dataset):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 1,7955 |
| mAP50-95 | 0,2399 |
| mAP50 | 0,3408 |
| mAP75 | 0,2610 |

Evolucion durante el entrenamiento:

| Paso | Epoca | Loss validacion | mAP50-95 | mAP50 | mAP75 |
|---|---|---|---|---|---|
| 200 | 1,2353 | 2,0021 | 0,1677 | 0,2386 | 0,1833 |
| 400 | 2,4706 | 1,8660 | 0,2069 | 0,2954 | 0,2230 |
| 600 | 3,7059 | 1,8194 | 0,2289 | 0,3271 | 0,2499 |
| 800 | 4,9412 | 1,8024 | 0,2377 | 0,3375 | 0,2579 |
| 1000 | 6,1734 | 1,7955 | 0,2399 | 0,3408 | 0,2610 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible, ni el model-index contiene entradas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 10,27 M de parametros, mas el coste de activaciones y del backbone; en la practica, menos de 2 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento documentado se realizo en una NVIDIA A10G small. Tambien cabe en RTX 3060, RTX 4060, RTX 4090, T4 o incluso CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer; no requiere GPU de datacenter.
- Opciones de despliegue: pipeline `object-detection` de Transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), TorchServe o un servidor FastAPI propio. No se documenta soporte GGUF ni llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por tamano deberia ser del orden de milisegundos por imagen en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-small-coco-object-detection-ade20k-things-det | 10,27 M | no aplica | 0,2399 (eval. propia) | Apache 2.0 | Hugging Face |
| ustc-community/dfine-small-coco (base) | ~10 M | no aplica | no disponible en la informacion | Apache 2.0 | Hugging Face |
| DETR resnet-50 (facebook/detr-resnet-50) | ~41 M | no aplica | no disponible en la informacion | Apache 2.0 | Hugging Face |
| YOLOS small (hustvl/yolos-small) | ~30 M | no aplica | no disponible en la informacion | Apache 2.0 | Hugging Face |

Los valores de mAP de los modelos alternativos no se han incluido porque no aparecen en la informacion proporcionada; no deben interpretarse como ausencia de datos publicos, sino como datos no verificados en esta ficha.

## Limitaciones y advertencias

- Model card autogenerada por el Trainer: no documenta el dataset de entrenamiento, el numero de imagenes ni el vocabulario de clases final, lo que impide conocer con certeza que detecta el modelo.
- Rendimiento bajo en el conjunto de evaluacion (mAP50-95 de 0,2399), muy inferior al esperable en COCO; no apto para produccion sin validacion adicional.
- Riesgo elevado de falsos positivos y negativos en dominios distintos al de entrenamiento.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos demograficos, geograficos o de clase.
- Idiomas: no aplica, pero las etiquetas de clase pueden estar en un idioma concreto no especificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del dataset subyacente si se redistribuye el modelo.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- El tag `hf_jobs` y la ausencia de resultados en el model-index sugieren un experimento puntual, no un modelo mantenido.
- No dispone de cuantizaciones publicadas ni de formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/dfine-small-coco-object-detection-ade20k-things-det
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Repositorio D-FINE (referencia de la arquitectura, no verificado en la busqueda): no disponible
- Paper de D-FINE: no disponible en la informacion proporcionada
- Dataset ADE20K: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
