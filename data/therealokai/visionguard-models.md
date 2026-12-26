# TheRealOKAI/visionguard-models

## Resumen

VisionGuard AI es un conjunto de pesos publicados en Hugging Face por TheRealOKAI que acompaña al proyecto de código abierto Vision-Guard, orientado a la inspección automática de defectos en placas de circuito impreso (PCB) sobre el subconjunto VisA pcb1. El repositorio no contiene un modelo único, sino un espejo de los artefactos de entrenamiento del proyecto: el modelo desplegado (`models/registry/robust_v1`), un modelo de rollback sin defensa (`models/registry/baseline_v1`) y los pesos de cada ejecución experimental bajo `results/**/model.pt`, con tres semillas por experimento.

La propuesta técnica se centra en la robustez adversarial: el modelo desplegado es una ResNet-18 entrenada de forma adversarial con aumento de datos generado mediante GAN, mientras que la variante de rollback es una ResNet-18 sin defensa. La arquitectura y el tamaño corresponden a los de una CNN ResNet-18 estándar, inicializada con pesos ImageNet de torchvision, pensada para clasificación de imagen en un dominio industrial muy acotado.

Su relevancia radica en que expone de forma reproducible modelos de visión para inspección industrial junto con experimentos de robustez frente a ataques, un área poco cubierta en repositorios públicos. No obstante, la información disponible es mínima: no se documentan parámetros exactos, resolución de entrada, métricas ni compatibilidad con frameworks de inferencia estándar, y el autor advierte explícitamente de una reserva sobre el uso comercial derivada de los pesos ImageNet de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 (variante desplegada: ResNet-18 con entrenamiento adversarial y datos GAN) |
| Parametros totales | no disponible (ResNet-18 estándar, del orden de 11,7 millones, no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | other (con advertencia de uso comercial por los pesos ImageNet de torchvision) |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo desplegado (`robust_v1`) es una ResNet-18 entrenada de forma adversarial con aumento de datos sintético mediante GAN. La variante de rollback (`baseline_v1`) es una ResNet-18 sin defensa. Ambas parten de pesos ImageNet preentrenados de torchvision, según indica la model card. El repositorio incluye además los pesos de todas las ejecuciones de entrenamiento (`results/**/model.pt`), con tres semillas por experimento, lo que permite reproducir la variabilidad entre inicializaciones.

Los datos de entrenamiento proceden del conjunto VisA (Amazon, licencia CC BY 4.0), concretamente del subconjunto pcb1. La model card no detalla el número de imágenes, la resolución de entrada, la composición de los datos GAN ni la existencia de fases de ajuste adicionales. Tampoco se documenta ninguna innovación técnica más allá de la combinación de entrenamiento adversarial y aumento con GAN.

## Capacidades

- Clasificación de imágenes de PCB para detección de defectos en el dominio VisA pcb1.
- Robustez adversarial en la variante `robust_v1`, orientada a mantener el rendimiento bajo perturbaciones.
- Variante de rollback (`baseline_v1`) sin defensa, útil como referencia y para recuperación ante fallos.
- Reproducibilidad experimental mediante pesos de todas las ejecuciones con tres semillas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Inspección en línea de PCB: clasificar imágenes de placas capturadas por cámaras industriales para detectar defectos en el subconjunto pcb1, aprovechando que el modelo está validado específicamente para ese dominio.
- Evaluación de robustez adversarial: comparar `robust_v1` frente a `baseline_v1` bajo perturbaciones controladas para medir la ganancia de la defensa adversarial en un pipeline de I+D.
- Referencia de rollback en producción: desplegar `baseline_v1` como respaldo automático si la variante robusta muestra degradación inesperada en planta.
- Reproducción de experimentos académicos: utilizar los pesos de `results/**/model.pt` con las tres semillas para replicar resultados y analizar varianza entre entrenamientos.
- Punto de partida para ajuste fino: partir de los pesos publicados para adaptar la clasificación de defectos a otros subconjuntos de VisA o a placas propias.
- Integración en el proyecto Vision-Guard: descargar los pesos con `python -m src.hf_models download` desde el repositorio de código y ejecutar la inferencia con el pipeline del propio proyecto.
- Auditoría de seguridad de modelos de visión industrial: emplear el par de modelos defendido y no defendido como banco de pruebas para estudiar ataques adversariales en entornos de fabricación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por la arquitectura ResNet-18 y el formato `model.pt`, cabría esperar un consumo bajo en una GPU consumer, pero no se confirma con datos del autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente; el tamaño de una ResNet-18 sugiere que cabría en tarjetas consumer habituales, sin datos de latencia.
- Opciones de despliegue: el autor indica descargar los pesos con `python -m src.hf_models download` desde el repositorio de código (https://github.com/therealokai/Vision-Guard); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VisionGuard AI (`robust_v1`) | ResNet-18 adversarial + datos GAN | no disponible | no aplica (visión) | no disponible | other (caveat comercial) | Pesos en Hugging Face |
| VisionGuard AI (`baseline_v1`) | ResNet-18 sin defensa | no disponible | no aplica (visión) | no disponible | other (caveat comercial) | Pesos en Hugging Face |
| ResNet-18 de torchvision | ResNet-18 preentrenada en ImageNet | no disponible en la ficha | no aplica (visión) | no disponible | Licencia de torchvision (BSD-3-Clause para el código) | Pesos públicos de PyTorch |
| Otros detectores de defectos en PCB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Validado únicamente para el subconjunto VisA pcb1; no hay evidencia de generalización a otras placas, otros dominios de VisA o imágenes de producción reales.
- La model card no informa de métricas, curvas de entrenamiento ni evaluaciones de robustez, por lo que no es posible valorar el rendimiento real de la defensa adversarial.
- La licencia es `other` y el autor remite a `reports/licenses.md` del repositorio de código para la reserva de uso comercial derivada de los pesos ImageNet de torchvision; conviene revisarla antes de cualquier despliegue comercial.
- No se documenta el tratamiento de sesgos, la procedencia completa del conjunto de datos GAN ni posibles artefactos de aumento que afecten a la distribución de las imágenes.
- Riesgo de falsos positivos y falsos negativos en un dominio de inspección crítica: sin métricas publicadas no puede estimarse el impacto en línea de producción.
- No se indican requisitos de resolución, normalización ni preprocesado de entrada; debe consultarse el repositorio de código para ejecutar el modelo correctamente.
- El repositorio no incluye resultados de benchmarks ni comparativas frente a otros detectores de defectos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheRealOKAI/visionguard-models
- Código del proyecto: https://github.com/therealokai/Vision-Guard
- Repositorio GitHub (referencia de la model card): https://github.com/therealokai/Vision-Guard
- Documento de licencias mencionado por el autor: `reports/licenses.md` en el repositorio de código
- Conjunto de datos VisA (Amazon, CC BY 4.0): no disponible enlace directo en la información proporcionada
