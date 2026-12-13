# nisar-flood-mapping/unet-resnet50-sen1floods11

## Resumen

U-Net con encoder ResNet50 preentrenado en ImageNet, desarrollado por el grupo nisar-flood-mapping como proyecto del curso CS 59300 Deep Learning de la Purdue University Fort Wayne. El modelo resuelve segmentación semántica binaria (agua / no agua) sobre recortes SAR de 512×512 píxeles, y forma parte de un estudio comparativo sobre si los modelos entrenados con SAR de banda C de Sentinel-1 (polarizaciones VV, VH) siguen funcionando con SAR de banda L de NISAR (HH, HV). Es la rama CNN del estudio; la otra rama es un U-Net con encoder MaxViT.

El interés del modelo es metodológico más que de producto: cuantifica la transferencia de dominio entre dos misiones SAR con frecuencias, longitudes de onda y polarizaciones distintas, usando el mismo decodificador U-Net, los mismos datos y la misma receta de entrenamiento en ambas ramas, de modo que la única variable es el encoder. Con 32.518.114 parámetros y un checkpoint de 0,1 GB, es un modelo pequeño y reproducible (semilla 0, 22,5 minutos de entrenamiento en una T4) pensado para experimentación, no para operación crítica.

La relevancia actual viene de la disponibilidad de productos NISAR de banda L y de la pregunta abierta de si los pipelines de inundación basados en Sentinel-1 son reutilizables. El modelo se publica con licencia MIT, pesos en formato PyTorch (`.pt`) y un conjunto completo de artefactos de evaluación (puntuaciones por recorte, intervalos de confianza bootstrap, ablaciones de polarización y diagnósticos de vegetación inundada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (decodificador) con encoder ResNet50 de `segmentation-models-pytorch` |
| Parametros totales | 32.518.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 512×512 píxeles con 2 canales |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`seed0/best.pt`) más `config.json` con arquitectura y escalado de entrada |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica con decodificador de `segmentation-models-pytorch` y encoder ResNet50 inicializado con pesos de ImageNet. La entrada son 2 canales: Sentinel-1 VV y VH en dB, recortados al rango [-50, 1] y reescalados a [0, 1]. En la evaluación con NISAR, HH ocupa la posición de VV y HV la de VH. La salida son 2 clases (no agua / agua). El repositorio incluye `config.json` con la descripción exacta de la arquitectura, los canales y el escalado de entrada, que debe descargarse junto con los pesos.

El entrenamiento usa exclusivamente el split etiquetado a mano de Sen1Floods11 v1.1: 252 recortes de entrenamiento, 89 de validación, 90 de test y 15 de Bolivia; la etiqueta -1 se ignora en pérdida y métricas. Optimizador AdamW con lr 3e-4, weight decay 1e-4, batch 8, 100 épocas, schedule coseno con 2 épocas de warm-up, recorte de gradiente 1.0, pérdida combinada de entropía cruzada más Dice (peso 1.0) y precisión mixta. El aumento de datos se limita a las ocho combinaciones de volteos y rotaciones de 90 grados. Con semilla 0, la mejor época fue la 43 de 100 según IoU de agua por recorte en validación (0.422). No se documenta RLHF, DPO ni ninguna etapa de alineación, algo esperable en un modelo de segmentación.

## Capacidades

- Segmentación semántica binaria de agua superficial abierta en recortes SAR de 512×512 píxeles.
- Funciona sobre entrada de doble canal en dB con el escalado indicado en `config.json`.
- Transferencia cero a banda L de NISAR colocando HH en el canal VV y HV en el canal VH.
- Ajuste fino con pocas muestras: curvas publicadas para 0, 5, 10, 20 y 35 recortes NISAR.
- Evaluación por recorte con métricas de IoU por chip, IoU agrupada, mIoU y F1.
- Artefactos de diagnóstico: ablación de polarización (solo co-pol, solo cross-pol, intercambio de canales) y análisis de píxeles marcados como vegetación inundada.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general, audio ni modo de razonamiento explícito: es un modelo puramente de segmentación.

## Casos de uso

- Estudio de transferencia de dominio entre misiones SAR: sirve como rama CNN de referencia para medir cuánto se degrada o mejora un segmentador entrenado en banda C al aplicarse a banda L, con intervalos de confianza bootstrap ya calculados.
- Prototipado rápido de cartografía de agua en recortes Sentinel-1: con 32,5 M de parámetros y 22,5 minutos de entrenamiento en una T4, es viable reentrenarlo por escena o por región para experimentos académicos.
- Ajuste fino con etiquetado mínimo: las curvas de RQ2 muestran que pasar de 0 a 5 recortes NISAR sube el IoU de 0.6326 a 0.7117, lo que permite planificar campañas de etiquetado con expectativas cuantificadas.
- Docencia y reproducción de resultados: el repositorio de GitHub incluye CLI de entrenamiento, configuración YAML, curvas e historial por época, lo que facilita replicar el experimento con semilla fija.
- Comparación de encoders en segmentación remota: al compartir decodificador, datos y receta con la variante MaxViT, permite aislar el efecto del encoder (diferencia de +0.099 de IoU en NISAR a favor de MaxViT).
- Análisis de sensibilidad a polarización: la ablación RQ3 (caída de 0.429 a 0.152 de IoU al anular cross-pol en Sentinel-1) es directamente utilizable para justificar requisitos de polarización en el diseño de pipelines.
- Evaluación de umbrales simples frente a modelos aprendidos: el modelo se compara en la propia model card con umbrales Otsu y umbrales fijos de HH, lo que sirve para decidir si merece la pena un modelo neuronal en un escenario concreto.

## Benchmarks y rendimiento

Resultados en Sentinel-1 (dominio fuente), métrica principal IoU de agua por recorte:

| Split | IoU por recorte | IoU agrupada | mIoU | F1 | Recortes |
|---|---|---|---|---|---|
| test | 0.4291 | 0.6819 | 0.8148 | 0.8109 | 87 |
| Bolivia | 0.4633 | 0.7046 | 0.8182 | 0.8267 | 15 |

Línea base publicada (Bonafilia et al. 2020, FCN-ResNet50, etiquetado a mano): 0.3125 en test y 0.3524 en Bolivia. La comparación es aproximada, no controlada, porque el split original era aleatorio 60-20-20 y aquí se usan los ficheros de split publicados.

Transferencia cero a NISAR (RQ1), IoU de agua por recorte sobre 53 recortes puntuables:

| Método | IoU NISAR |
|---|---|
| ResNet50 U-Net (este modelo) | 0.6675 [0.582, 0.748] |
| Otsu sobre HH (sin entrenamiento) | 0.7281 |
| MaxViT U-Net | 0.7666 |
| Mejor umbral fijo de HH, -12 dB | 0.7668 |

Ajuste fino con pocos recortes NISAR (RQ2), 20 recortes reservados para test, 3 semillas, 300 pasos:

| Recortes de ajuste | 0 | 5 | 10 | 20 | 35 |
|---|---|---|---|---|---|
| IoU NISAR | 0.6326 | 0.7117 | 0.7086 | 0.7169 | 0.7285 |

Ablación de polarización en Sentinel-1 (RQ3): alimentar solo co-pol (cross-pol a cero) baja el IoU de test de 0.429 a 0.152, es decir, conserva el 35 %. Sobre los píxeles marcados como vegetación inundada, el modelo clasifica como agua el 0.30 %.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 32,5 M de parámetros y entrada de 512×512×2, el checkpoint ocupa 0,1 GB y la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU de entrenamiento documentada: una NVIDIA T4, con 22,5 minutos para las 100 épocas del experimento de referencia.
- GPU recomendadas: T4, RTX 3060/4060 en adelante para entrenamiento; A100 o H100 no son necesarias y solo aportarían throughput en barridos grandes de semillas o ablaciones.
- Cabe en GPU consumer: sí, sin cuantización, en cualquier tarjeta con al menos 4 GB de VRAM.
- Opciones de despliegue: PyTorch con `segmentation-models-pytorch` como vía natural; exportación a ONNX o TorchScript para servir; no hay pesos GGUF ni integración con Ollama, vLLM o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; el dato publicado es el tiempo de entrenamiento (22,5 minutos en T4 para 100 épocas), no métricas de inferencia.
- Existe una demo web en Google Cloud Run con una visita guiada de 2 minutos para probar el modelo en el navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto / resolución | IoU NISAR (cero) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| U-Net ResNet50 (este modelo) | 32.518.114 | 2 canales SAR en dB | 512×512 píxeles | 0.6675 | MIT | Hugging Face, pesos `.pt` |
| U-Net MaxViT | no disponible | 2 canales SAR en dB | 512×512 píxeles | 0.7666 | no disponible en la información | Hugging Face, mismo grupo |
| FCN-ResNet50 (Bonafilia et al. 2020) | no disponible | 2 canales SAR | no disponible | no evaluado en NISAR | no disponible | línea base publicada |
| Umbral Otsu sobre HH | 0 (sin entrenamiento) | 1 canal | no aplica | 0.7281 | no aplica | método clásico |

La comparación relevante es interna: con idéntico decodificador, datos y receta, el encoder MaxViT supera al ResNet50 en +0.099 de IoU en NISAR (intervalo del 95 %: [0.056, 0.147]) y ambos superan a Otsu en el caso de MaxViT, mientras que este modelo queda por debajo de Otsu y del mejor umbral fijo de HH.

## Limitaciones y advertencias

- Solo segmenta agua superficial abierta; la vegetación inundada nunca se puntuó, porque las etiquetas NISAR marcan esos píxeles como clase 2 pero los excluyen de todas las métricas. El 0.30 % de aciertos sobre esos píxeles describe las banderas del dataset, no la capacidad de la banda L.
- Las etiquetas NISAR incluyen agua permanente, así que el modelo cartografía extensión de agua, no agua de inundación nueva.
- La evaluación NISAR se apoya en una sola escena, una sola fecha (18 de junio de 2026, Amazonas cerca de Manaos) y un solo tramo de río, con producto PROVISIONAL.
- En RQ2 los recortes se solapan 112 píxeles, de modo que test y entrenamiento pueden compartir terreno; la curva de ajuste fino es optimista.
- Solo se entrenó una semilla por arquitectura y no se preinscribieron hipótesis, lo que limita la potencia estadística de las comparaciones.
- Las etiquetas son dibujadas por humanos (IoU entre anotadores de 0.827 para agua), no verdad de campo.
- En transferencia cero el modelo queda por debajo de un umbral Otsu simple sobre HH, por lo que no es una elección justificada frente a métodos clásicos en este escenario concreto.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y no está validado para operación de emergencias.
- Riesgo de degradación fuera de la distribución de entrenamiento (banda C, regiones del dataset Sen1Floods11); no hay evaluación en otras bandas, sensores ni condiciones atmosféricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nisar-flood-mapping/unet-resnet50-sen1floods11
- Variante con encoder MaxViT: https://huggingface.co/nisar-flood-mapping/unet-maxvit-sen1floods11
- Dataset de máscaras NISAR Amazonas: https://huggingface.co/datasets/nisar-flood-mapping/nisar-flood-masks-amazon
- Demo en navegador: https://nisar-flood-mapper-113768913318.us-central1.run.app
- Repositorio de código: https://github.com/cs59300-deep-learning/nisar-flood-mapping
- Referencia del dataset Sen1Floods11: Bonafilia et al., 2020 (no se proporciona URL en la información disponible)
