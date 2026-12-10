# train-org/yolos-small-object-detection-ade20k-things-det

## Resumen

yolos-small-object-detection-ade20k-things-det es un modelo de deteccion de objetos derivado por fine-tuning de hustvl/yolos-small, un transformer de deteccion (DETR-like) desarrollado originalmente por el equipo de Hust Vision Lab. El modelo ha sido ajustado por el usuario train-org mediante Hugging Face Jobs sobre un conjunto de datos no especificado en la model card, aparentemente relacionado con ADE20K y el dataset THINGS. Cuenta con 30,6 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se enmarca en la familia YOLOS (You Only Look at One Sequence), una arquitectura que adapta el transformer ViT a la deteccion de objetos tratando la tarea como un problema de prediccion de secuencias, sin necesidad de componentes especificos de deteccion como anchors o NMS. Esto lo hace conceptualmente simple y facil de integrar en el ecosistema Transformers.

La relevancia de esta ficha es limitada: se trata de un experimento de fine-tuning con resultados de evaluacion muy bajos (mAP50-95 de 0,0123), lo que sugiere que el entrenamiento no convergio adecuadamente o que el dataset de destino es muy diferente al de preentrenamiento. Es util como referencia de lo que no funciona y como punto de partida para quienes quieran reproducir o mejorar el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOS (Vision Transformer para deteccion de objetos, tipo DETR) |
| Parametros totales | 30.656.278 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

YOLOS es un transformer de vision basado en ViT que reformula la deteccion de objetos como una tarea de prediccion de secuencias, siguiendo el paradigma DETR. El modelo base hustvl/yolos-small emplea un ViT pequeno con parches de 16x16 y una cabeza de deteccion que predice conjuntos de cajas y clases directamente, sin anchors ni supresion no maxima. Esta variante concreta ha sido fine-tuneada por train-org.

El entrenamiento se realizo con Hugging Face Jobs sobre hardware a10g-small, con un learning rate de 1e-4, batch total de 16 (batch 8 con acumulacion de gradientes de 2), optimizador AdamW fused, scheduler coseno con warmup del 5% y 1500 pasos totales. El dataset de entrenamiento no se especifica en la model card ("unknown dataset"). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de deteccion. La evolucion de la perdida de validacion (de 4,07 a 3,02) y del mAP50-95 (de 0,0009 a 0,0123) muestra una mejora monotona pero con valores finales muy bajos, lo que indica un ajuste insuficiente o una tarea particularmente dificil.

## Capacidades

- Deteccion de objetos en imagenes: prediccion de cajas delimitadoras y clases sobre imagenes de entrada.
- Fine-tuning especifico sobre un dataset no documentado, probablemente relacionado con ADE20K y THINGS.
- Integracion con la libreria Transformers (pipeline object-detection).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Prototipado rapido de deteccion de objetos: sirve como punto de partida para experimentar con el pipeline object-detection de Transformers antes de invertir en modelos mayores.
- Reproduccion de experimentos de fine-tuning: util para validar flujos de entrenamiento con Hugging Face Jobs y la configuracion de hiperparametros documentada.
- Baseline negativo en investigacion: permite comparar el rendimiento de nuevos fine-tunings frente a este resultado (mAP50-95 de 0,0123) para demostrar mejoras.
- Docencia y aprendizaje: ejemplo practico de como un fine-tuning con pocos pasos y dataset inadecuado produce un modelo con rendimiento bajo, util en cursos de vision por computador.
- Pruebas de integracion en pipelines de inferencia: sirve para verificar que el codigo de carga, preprocesado y postprocesado de YOLOS funciona correctamente antes de sustituir los pesos por un modelo mejor entrenado.
- Experimentacion con datasets ADE20K/THINGS: si el usuario trabaja con estas taxonomias, puede inspeccionar que clases detecta el modelo y en que condiciones falla.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion no especificado):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 3,0207 |
| mAP50-95 | 0,0123 |
| mAP50 | 0,0362 |
| mAP75 | 0,0066 |

Evolucion durante el entrenamiento:

| Paso | Epoch | Loss validacion | mAP50-95 | mAP50 | mAP75 |
|---|---|---|---|---|---|
| 300 | 0,93 | 4,0693 | 0,0009 | 0,0027 | 0,0004 |
| 600 | 1,86 | 3,4975 | 0,0042 | 0,0137 | 0,0018 |
| 900 | 2,79 | 3,2964 | 0,0072 | 0,0238 | 0,0028 |
| 1200 | 3,72 | 3,0735 | 0,0112 | 0,0335 | 0,0061 |
| 1500 | 4,64 | 3,0207 | 0,0123 | 0,0362 | 0,0066 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (30,6 M de parametros, aproximadamente 123 MB de pesos), mas el espacio para activaciones y buffers de imagen.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA A10G.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline object-detection de Transformers, TGI (si se configura para vision), ONNX Runtime tras exportacion, o inferencia directa con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU moderna, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Tarea | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|
| train-org/yolos-small-object-detection-ade20k-things-det | 30,6 M | Deteccion de objetos | 0,0123 | Apache 2.0 | Hugging Face |
| hustvl/yolos-small (base) | ~30,6 M | Deteccion de objetos (COCO) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| hustvl/yolos-tiny | ~6,5 M | Deteccion de objetos (COCO) | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Rendimiento muy bajo: un mAP50-95 de 0,0123 indica que el modelo detecta objetos con muy poca precision; no es apto para produccion sin un reentrenamiento sustancial.
- Dataset de entrenamiento no documentado: la model card indica "unknown dataset", lo que impide conocer la distribucion de clases y el dominio de aplicacion.
- Riesgo elevado de falsos positivos y falsos negativos dada la baja calidad del ajuste.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de clase, genero, etnia o geografia.
- Limitaciones de idioma: no aplica (modelo de vision), pero las etiquetas de clase dependen del dataset original, no especificado.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento actual hace desaconsejable cualquier despliegue real.
- Model card autogenerada: secciones como "Intended uses", "Training and evaluation data" y "Model description" estan sin completar ("More information needed").
- Sin garantias de robustez ante imagenes fuera de distribucion o condiciones de iluminacion, resolucion o dominio distintas a las del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/yolos-small-object-detection-ade20k-things-det
- Modelo base: https://huggingface.co/hustvl/yolos-small
- Repositorio oficial de YOLOS (Hust Vision Lab): https://github.com/hustvl/YOLOS
- Paper YOLOS: https://arxiv.org/abs/2106.00666
- Documentacion de Transformers para YOLOS: https://huggingface.co/docs/transformers/model_doc/yolos
- Dataset ADE20K: https://ade20k.csail.mit.edu/
- Hugging Face Jobs: https://huggingface.co/docs/hub/jobs
