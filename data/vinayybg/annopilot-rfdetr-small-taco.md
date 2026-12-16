# Vinayybg/annopilot-rfdetr-small-taco

## Resumen

annopilot-rfdetr-small-taco es un modelo de deteccion de objetos basado en RF-DETR Small (Roboflow, licencia Apache-2.0) y afinado sobre el dataset TACO de residuos, publicado por el usuario Vinayybg. Se utiliza como detector "especialista" dentro de AnnoPilot, una herramienta de anotacion de imagenes asistida por IA desarrollada para un curso de vision artificial de la SRH University Heidelberg. El modelo resuelve la deteccion y clasificacion de residuos en nueve categorias concretas (botella, tapon, lata, vaso o contenedor, carton, bolsa o envoltorio, cigarrillo, plastico miscelaneo y otros).

El modelo es relevante para desarrolladores que necesitan un detector ligero y especifico de residuos urbanos con pesos de tamano reducido (el repositorio ocupa aproximadamente 0,1 GB) y una licencia permisiva. Al estar especializado en nueve clases, no sustituye a un detector de vocabulario abierto: en AnnoPilot, cualquier clase fuera de ese conjunto se delega a un modelo de vocabulario abierto. La calidad medida en 300 imagenes de test de TACO (896 objetos) es moderada: mAP@[.5:.95] de 0,299 y AP50 de 0,392.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector DETR de Roboflow, transformer con backbone) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Small, un detector de objetos de la familia DETR (Detection Transformer) desarrollado por Roboflow y publicado con licencia Apache-2.0. Sobre esa base se realiza un afinado supervisado con el dataset TACO (Proenca y Simoes, 2020), un conjunto de imagenes de residuos en entornos reales. El resultado se distribuye como un unico fichero `checkpoint_best_total.pth`, que AnnoPilot descarga automaticamente y verifica mediante SHA256.

El conjunto de clases cubierto es de nueve categorias: bottle, cap_lid, can_metal, cup_container, carton_paper, bag_wrapper, cigarette, plastic_misc y other. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documenta el uso de RLHF, DPO ni innovaciones tecnicas adicionales mas alla del propio afinado del detector base.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y puntuacion de confianza para nueve clases de residuos.
- Clasificacion especifica de residuos urbanos: botellas, tapones, latas metalicas, vasos o contenedores, carton o papel, bolsas o envoltorios, cigarrillos, plastico miscelaneo y "otros".
- Integracion en un flujo de anotacion asistida: AnnoPilot usa este detector como especialista y recurre a un modelo de vocabulario abierto para clases fuera de las nueve soportadas.
- Inferencia sobre imagenes individuales mediante la libreria `rfdetr`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Anotacion asistida de imagenes para vision artificial: el modelo propone cajas y etiquetas de las nueve clases de residuos, reduciendo el trabajo manual en herramientas como AnnoPilot durante la creacion de datasets de deteccion.
- Clasificacion y monitorizacion de residuos en imagenes de camara fija: permite detectar botellas, latas o envoltorios en escenas de contenedores o puntos de recogida, siempre que las clases de interes coincidan con las nueve soportadas.
- Prototipado rapido de pipelines de limpieza urbana: con un repositorio de 0,1 GB y licencia Apache-2.0, es adecuado para validar ideas de deteccion de residuos antes de invertir en un detector mas grande.
- Educacion y demos en cursos de vision artificial: el modelo sirve como ejemplo de afinado de un detector DETR sobre un dataset publico y de evaluacion rigurosa con intervalos de confianza.
- Filtrado previo en aplicaciones de reciclaje: puede usarse para descartar imagenes sin residuos de las clases conocidas antes de pasar a un modelo mas costoso.
- Investigacion sobre datasets de residuos: permite reproducir las metricas publicadas en 300 imagenes de test de TACO (896 objetos) siguiendo los comandos del repositorio.

## Benchmarks y rendimiento

Resultados medidos en 300 imagenes de test de TACO (896 objetos), no utilizadas para entrenamiento ni calibracion:

| Medida | Valor |
|---|---|
| mAP@[.5:.95] | 0,299 (intervalo del 95 %: 0,271 a 0,344, remuestreando imagenes completas) |
| AP50 | 0,392 |
| AP75 | 0,320 |
| IoU medio de cajas emparejadas (score >= 0,3) | 0,884 |

El AP por clase oscila entre 0,544 (bottle) y 0,045 (other). El modelo rinde peor en clases vagas o de objetos pequenos (other, cigarette, plastic_misc). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo ligero apto para GPUs de consumo.
- GPU recomendadas: no disponible; por el tamano del checkpoint, deberia ejecutarse en GPUs de consumo como RTX 3060 o superiores, aunque no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido del repositorio, sin cifras confirmadas.
- Opciones de despliegue: libreria `rfdetr` (formato PyTorch `.pth`); no se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores en la informacion proporcionada. Como referencia estructural, el modelo se basa en RF-DETR Small de Roboflow (Apache-2.0), pero no se han publicado metricas comparativas frente a alternativas como YOLO o DETR estandar en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| annopilot-rfdetr-small-taco | no disponible | no aplica | mAP@[.5:.95] 0,299 en test TACO | Apache-2.0 | Hugging Face (0 descargas) |
| RF-DETR Small (base) | no disponible | no aplica | no disponible | Apache-2.0 | Roboflow |
| Alternativas YOLO/DETR | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Solo reconoce nueve clases de residuos; cualquier objeto fuera de ese conjunto no se detectara correctamente y debe delegarse a un modelo de vocabulario abierto.
- Rendimiento bajo en clases vagas o de objetos pequenos: AP de 0,045 en "other" y valores reducidos en cigarette y plastic_misc.
- mAP@[.5:.95] de 0,299 con intervalo de confianza amplio (0,271 a 0,344), lo que indica variabilidad considerable segun la imagen.
- Riesgo de falsos positivos y negativos en escenas con residuos pequenos o parcialmente ocultos.
- La licencia Apache-2.0 del modelo no cubre necesariamente los terminos del dataset TACO, que deben consultarse en tacodataset.org antes de un uso comercial.
- El modelo no procesa lenguaje ni texto; no es adecuado para tareas multimodales.
- No hay informacion sobre sesgos demograficos o geograficos del dataset de entrenamiento.
- Uso en produccion: conviene validar con datos propios, ya que las metricas publicadas provienen de un unico conjunto de test de 300 imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/Vinayybg/annopilot-rfdetr-small-taco
- Repositorio de AnnoPilot: https://github.com/Vinayybg/annopilot
- Dataset TACO: https://tacodataset.org
- RF-DETR (Roboflow): no disponible en la informacion proporcionada
