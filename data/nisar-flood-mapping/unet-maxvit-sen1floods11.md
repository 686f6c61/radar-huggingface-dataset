# nisar-flood-mapping/unet-maxvit-sen1floods11

## Resumen

El modelo `nisar-flood-mapping/unet-maxvit-sen1floods11` es un segmentador semantico binario de agua superficial en imagenes SAR (radar de apertura sintetica). Lo desarrolla el autor `nisar-flood-mapping` como proyecto de curso de la asignatura CS 59300 Deep Learning de la Purdue University Fort Wayne. Resuelve la tarea de delimitar pixeles de agua frente a no-agua en recortes de 512x512 pixeles, con una salida de dos clases (no-agua / agua).

Es relevante porque forma parte de un estudio sobre si los modelos de segmentacion de inundaciones entrenados con SAR de banda C de Sentinel-1 (polarizaciones VV y VH) siguen funcionando sobre SAR de banda L de NISAR (polarizaciones HH y HV). Este es el brazo transformer del estudio; el otro es un U-Net con encoder ResNet50. Ambos comparten decoder, datos y receta, de modo que la unica variable es el encoder. Emplea una arquitectura U-Net con encoder MaxViT-Base (`tu-maxvit_base_tf_512`) y 122,6 millones de parametros.

El modelo se entreno exclusivamente con el split etiquetado a mano de Sen1Floods11 v1.1 y se evaluo en cero-shot sobre 55 recortes NISAR de la Amazonia cerca de Manaus (18 de junio de 2026, producto PROVISIONAL). No es un modelo de lenguaje ni un modelo generativo: es un modelo de vision por computador para teledeteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con decoder U-Net y encoder MaxViT-Base (`tu-maxvit_base_tf_512`, timm via smp) |
| Parametros totales | 122,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 512x512 px, 2 canales) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, checkpoint `seed0/best.pt`); configuracion en `config.json` |
| Entrada | 2 canales: Sentinel-1 VV y VH en dB, recortados a [-50, 1] y escalados a [0, 1]; en NISAR, HH en el slot VV y HV en el slot VH |
| Salida | 2 clases: no-agua / agua |
| Pesos del encoder | ImageNet |
| Libreria | segmentation-models-pytorch |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un U-Net clasico con decoder convolutional y encoder MaxViT-Base preentrenado en ImageNet, implementado mediante `segmentation-models-pytorch` sobre `timm`. La entrada son dos canales SAR en decibelios normalizados a [0, 1] tras recorte a [-50, 1]. La salida es una mascara de dos clases. El modelo tiene 122,6 M de parametros.

El entrenamiento uso unicamente el split etiquetado a mano de Sen1Floods11 v1.1: 252 recortes de entrenamiento, 89 de validacion, 90 de test y 15 de Bolivia. La etiqueta -1 se ignora en la perdida y en las metricas. Se empleo AdamW con lr 3e-4, weight decay 1e-4, batch 4 con acumulacion de gradiente 2 (efectivo 8), 100 epocas, schedule coseno con 2 epocas de warm-up, gradient clipping 1.0, perdida cross-entropy + Dice (peso 1.0) y precision mixta. El unico aumento de datos fueron las ocho simetrias (flips y rotaciones de 90 grados). Semilla 0; mejor epoca la 46 de 100 segun IoU de agua por recorte en validacion (0,452). El entrenamiento completo tardo 125,7 minutos en una unica T4.

## Capacidades

- Segmentacion semantica binaria de agua superficial (no-agua / agua) en recortes SAR de 512x512 pixeles.
- Transferencia cero-shot de banda C (Sentinel-1, VV/VH) a banda L (NISAR, HH/HV) mapeando HH al slot VV y HV al slot VH.
- Ajuste fino con pocas muestras: se documenta una curva de fine-tuning con 0, 5, 10, 20 y 35 recortes NISAR.
- Ablacion de polarizacion: se documenta el comportamiento al alimentar solo co-pol (cross-pol a cero).
- Diagnostico de vegetacion inundada: se registra la fraccion de pixeles marcados como clase 2 que el modelo predice como agua.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No incluye vision general, audio ni modo thinking.

## Casos de uso

- Mapeo operativo de extension de agua en imagenes Sentinel-1: el modelo segmenta agua en recortes de 512x512 con polarizaciones VV/VH y puede integrarse en pipelines de procesamiento por lotes de escenas SAR para generar mascaras de agua.
- Evaluacion de transferibilidad a NISAR: sirve como referencia para medir si un modelo entrenado en banda C mantiene calidad en banda L antes de reentrenar, gracias a que se documenta su IoU cero-shot (0,7666) frente a umbrales simples y a un U-Net ResNet50.
- Adaptacion rapida a una nueva escena con pocas etiquetas: la curva de fine-tuning con 5 a 35 recortes permite estimar el coste de anotacion necesario para ajustar el modelo a una cuenca o fecha concretas.
- Linea base en investigacion de teledeteccion: al compartir decoder, datos y receta con el brazo ResNet50, permite aislar el efecto del encoder (MaxViT frente a ResNet50) en estudios comparativos.
- Prototipado y docencia: el checkpoint incluye configuracion, semilla, epoca y metricas, y hay una demo web con visita guiada, lo que facilita reproducir el experimento en un curso o tutorial.
- Analisis de polarizacion: la ablacion co-pol frente a cross-pol (caida de IoU de 0,443 a 0,322 en test) sirve para decidir que canales SAR son imprescindibles en un despliegue con sensores limitados.
- Diagnostico de vegetacion inundada: el fichero `class2_diagnostic/` permite estudiar el comportamiento del modelo en pixeles marcados como agua bajo dosel, aunque esas etiquetas no estan verificadas.

## Benchmarks y rendimiento

Resultados en Sentinel-1 (dominio origen), metrica principal IoU de agua por recorte (media por recorte), como en el paper de Sen1Floods11:

| split | IoU por recorte | IoU agrupado | mIoU | F1 | recortes evaluados |
|---|---|---|---|---|---|
| test | 0,4434 | 0,6898 | 0,8211 | 0,8164 | 85 |
| bolivia | 0,4503 | 0,7031 | 0,8198 | 0,8257 | 15 |

Referencia publicada (Bonafilia et al. 2020, etiquetado a mano, FCN-ResNet50): 0,3125 en test y 0,3524 en Bolivia. El split de la referencia era aleatorio 60-20-20, mientras que este modelo usa los ficheros de split publicados, por lo que la comparacion es aproximada y no controlada.

Resultados en NISAR (dominio destino), IoU de agua por recorte sobre 53 recortes que todos los metodos pudieron puntuar; corchetes con intervalos bootstrap del 95 %:

| metodo | IoU de agua NISAR |
|---|---|
| U-Net ResNet50 | 0,6675 |
| Umbral de Otsu sobre HH (sin entrenamiento) | 0,7281 |
| U-Net MaxViT (este modelo) | 0,7666 [0,694, 0,829] |
| Mejor umbral fijo de HH, -12 dB (ajustado sobre las etiquetas) | 0,7668 |

Diferencia MaxViT - ResNet50 = +0,099 [0,056, 0,147]. Ambos modelos puntuan mas alto en NISAR que en su propio split de test de Sentinel-1, en parte por la escena (aproximadamente 38 % de agua frente al 12,5 % del split de test de Sen1Floods11).

Ajuste fino con pocos recortes NISAR (20 recortes reservados para test; 3 semillas por tamano; 300 pasos). Este modelo con 0 / 5 / 10 / 20 / 35 recortes: 0,7086 -> 0,7120 -> 0,7154 -> 0,7389 -> 0,7457.

Ablacion de polarizacion en Sentinel-1: alimentar solo co-pol (cross-pol a cero) baja el IoU de test de 0,443 a 0,322 (conserva el 73 %).

Pixeles marcados como vegetacion inundada: el modelo clasifica como agua el 1,97 % de ellos. Esa cifra describe las marcas del conjunto de datos, no la capacidad de la banda L, ya que las marcas no estan verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 122,6 M de parametros, el checkpoint en precision mixta ocupa del orden de 0,5 GB, pero no se documenta el consumo real de memoria en inferencia.
- GPU recomendadas: no se especifican. El entrenamiento se realizo en una unica NVIDIA T4 (125,7 minutos), lo que indica que la inferencia cabe holgadamente en GPUs de gama media.
- Cabe en GPU de consumo: si, segun el perfil de entrenamiento en T4; no se detallan modelos concretos de consumo ni sus margenes.
- Opciones de despliegue: PyTorch con `segmentation-models-pytorch` y `timm`; carga via `huggingface_hub` (`hf_hub_download` de `config.json` y `seed0/best.pt`) o `hf download`. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | IoU agua NISAR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| U-Net + MaxViT-Base (este modelo) | 122,6 M | imagen 512x512 px, 2 canales | 0,7666 | MIT | Hugging Face |
| U-Net + ResNet50 (mismo estudio) | no disponible | imagen 512x512 px, 2 canales | 0,6675 | no disponible | Hugging Face |
| FCN-ResNet50 (Bonafilia et al. 2020) | no disponible | imagen Sentinel-1 | no evaluado en NISAR | no disponible | referencia publicada |
| Umbral de Otsu sobre HH (sin entrenamiento) | 0 parametros | imagen SAR | 0,7281 | no aplica | metodo clasico |

## Limitaciones y advertencias

- Una sola escena NISAR, una sola fecha y un solo tramo de rio; el producto NISAR es PROVISIONAL.
- Solo segmenta agua abierta; la vegetacion inundada nunca se puntuo. Las etiquetas NISAR marcan esos pixeles como clase 2 pero los excluyen de todas las metricas, porque la unica evidencia de inundacion proviene de la misma imagen radar.
- Las etiquetas NISAR incluyen agua permanente, por lo que el modelo mapea extension de agua, no agua de inundacion "nueva".
- En el ajuste fino con pocos recortes, los recortes se solapan 112 px, de modo que test y entrenamiento pueden compartir terreno; la curva de fine-tuning es optimista.
- Una sola semilla de entrenamiento por arquitectura; no se pre-registro ninguna hipotesis.
- Las etiquetas son dibujadas por humanos (IoU de agua entre anotadores de 0,827), no verdad de terreno.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos; al ser un modelo de segmentacion, el riesgo principal es clasificar mal pixeles en escenas o sensores distintos de los de entrenamiento.
- Licencia MIT: permite uso comercial, pero no se ofrece ninguna garantia ni se documenta validacion fuera de los conjuntos descritos.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso; usarlo fuera de segmentacion SAR no es adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nisar-flood-mapping/unet-maxvit-sen1floods11
- Modelo hermano (U-Net + ResNet50): https://huggingface.co/nisar-flood-mapping/unet-resnet50-sen1floods11
- Dataset NISAR: https://huggingface.co/datasets/nisar-flood-mapping/nisar-flood-masks-amazon
- Demo en navegador: https://nisar-flood-mapper-113768913318.us-central1.run.app
- Repositorio de reproduccion: https://github.com/cs59300-deep-learning/nisar-flood-mapping
- Paper de referencia Sen1Floods11 (Bonafilia et al. 2020): no disponible como enlace en la informacion proporcionada
