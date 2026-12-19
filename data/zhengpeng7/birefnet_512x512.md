# ZhengPeng7/BiRefNet_512x512

## Resumen

BiRefNet_512x512 es una variante del modelo BiRefNet (Bilateral Reference Network) especializada en segmentación dicotómica de imágenes de alta resolución, es decir, la separación binaria entre primer plano y fondo. Lo desarrolla Peng Zheng (ZhengPeng7) junto con investigadores de la Universidad de Nankai, la Universidad Politécnica del Noroeste, la Universidad Nacional de Defensa de China, la Universidad de Aalto, el Shanghai AI Laboratory y la Universidad de Trento, y se publicó en CAAI Artificial Intelligence Research en 2024.

Esta versión concreta se entrenó específicamente con imágenes de 512x512 píxeles para obtener una inferencia más rápida y precisa a baja resolución, lo que la hace adecuada para pipelines de eliminación de fondo y generación de máscaras en producción. El modelo tiene 220,7 millones de parámetros y se distribuye en formato safetensors con licencia MIT, lo que facilita su integración comercial.

Su relevancia actual radica en que aborda tareas de segmentación de alta precisión (DIS, detección de objetos camuflados y objetos salientes) con un coste computacional moderado, superando en métricas como maxFm y Smeasure a la versión general de BiRefNet y a BiRefNet_HR en el conjunto DIS-VD a resolución 512x512.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet (red de referencia bilateral para segmentación dicotómica) |
| Parámetros totales | 220.700.242 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors, inferencia probada en FP16) |
| Idiomas soportados | no disponible (modelo de imagen, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 0,4 GB) |

## Arquitectura y entrenamiento

BiRefNet es una red neuronal de segmentación de imágenes basada en una arquitectura de referencia bilateral (bilateral reference) que combina información de alto nivel semántico con detalles de bajo nivel espacial. El modelo está diseñado para la segmentación dicotómica de imágenes (DIS), la detección de objetos camuflados (COD) y la detección de objetos salientes (SOD), tareas en las que debe separar con precisión el objeto principal del fondo.

Esta variante 512x512 se entrenó con imágenes a resolución 512x512 para optimizar la inferencia a baja resolución, según indica la model card. No se dispone en la información proporcionada del número exacto de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). El entrenamiento contó con el apoyo de recursos GPU de Freepik. La innovación técnica principal es el mecanismo de referencia bilateral que permite capturar tanto la semántica global como los bordes finos, lo que se traduce en máscaras más precisas en objetos con detalles complejos.

## Capacidades

- Segmentación dicotómica de imágenes (primer plano/fondo) a resolución 512x512.
- Generación de máscaras de alta precisión para eliminación de fondo.
- Detección de objetos camuflados (COD).
- Detección de objetos salientes (SOD).
- Segmentación de alta resolución con bordes finos gracias al mecanismo de referencia bilateral.
- Inferencia en FP16 para mayor velocidad y menor uso de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión, no de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Eliminación de fondo en aplicaciones de comercio electrónico: el modelo genera máscaras binarias precisas de productos sobre fondos complejos, permitiendo sustituir el fondo por fondos blancos o transparentes en pipelines automatizados de catálogo.
- Generación de máscaras para edición fotográfica: en herramientas de retoque, el modelo produce máscaras de primer plano que se usan para aplicar ajustes selectivos (color, desenfoque, reemplazo de fondo) con bordes limpios.
- Segmentación en pipelines de visión por computador: integrado como etapa de preprocesado para aislar objetos de interés antes de tareas de clasificación, detección o reconocimiento.
- Detección de objetos camuflados en imágenes médicas o de vigilancia: el modelo está entrenado para COD, lo que permite localizar objetos que se confunden con el fondo en escenarios de inspección visual.
- Automatización de flujos de trabajo con imágenes satelitales o aéreas: la segmentación de objetos salientes facilita la extracción de edificios, vehículos o masas de agua en imágenes de 512x512.
- Procesamiento por lotes en servidores con GPU moderada: al tener 220,7 M de parámetros y ejecutarse en FP16, puede desplegarse en GPUs consumer para generar máscaras de forma masiva en aplicaciones de marketing o diseño gráfico.
- Integración en APIs de edición de imagen: el modelo puede exponerse como endpoint de segmentación (compatible con endpoints de Hugging Face) para que aplicaciones cliente soliciten máscaras bajo demanda.

## Benchmarks y rendimiento

Resultados en el conjunto DIS-VD (todos los tests en modo FP16, resolución 512x512):

| Dataset | Método | Resolución | maxFm | wFmeasure | MAE | Smeasure | meanEm | HCE | maxEm | meanFm | adpEm | adpFm | mBA | maxBIoU | meanBIoU |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIS-VD | BiRefNet_512x512-epoch_216 | 512x512 | 0,879 | 0,840 | 0,040 | 0,888 | 0,931 | 1526 | 0,941 | 0,864 | 0,938 | 0,857 | 0,732 | 0,747 | 0,726 |
| DIS-VD | BiRefNet-general-epoch_244 | 512x512 | 0,834 | 0,789 | 0,050 | 0,860 | 0,891 | 1589 | 0,905 | 0,817 | 0,902 | 0,816 | 0,708 | 0,698 | 0,669 |
| DIS-VD | BiRefNet_HR-general-epoch_130 | 512x512 | 0,540 | 0,409 | 0,112 | 0,634 | 0,565 | 1647 | 0,682 | 0,428 | 0,690 | 0,576 | 0,585 | 0,384 | 0,309 |

La variante 512x512 supera a la versión general de BiRefNet en todas las métricas reportadas y a BiRefNet_HR en el mismo conjunto a resolución 512x512 (BiRefNet_HR está optimizado para alta resolución, por lo que su rendimiento a 512x512 es inferior). No se han publicado en la información disponible resultados de benchmarks en otros conjuntos como COD o SOD.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP16 para una imagen de 512x512, considerando los 220,7 M de parámetros (unos 441 MB solo en pesos en FP16) más activaciones intermedias.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM. Funciona en GPUs consumer como RTX 3060, RTX 4060, RTX 4090; también en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: la librería `birefnet` (custom code), PyTorch con `pytorch_model_hub_mixin`, endpoints de Hugging Face (compatible con endpoints), y el repositorio GitHub oficial. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput estimados: no disponible en la información proporcionada. Al ser un modelo de 220,7 M de parámetros en FP16 y resolución 512x512, se espera una latencia baja (decenas de milisegundos) en GPUs modernas, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | maxFm (DIS-VD) | Smeasure (DIS-VD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BiRefNet_512x512 | 220,7 M | 512x512 | 0,879 | 0,888 | MIT | Hugging Face (ZhengPeng7/BiRefNet_512x512) |
| BiRefNet (general) | no disponible en la información | 512x512 | 0,834 | 0,860 | MIT | Hugging Face (ZhengPeng7/BiRefNet) |
| BiRefNet_HR (general) | no disponible en la información | 512x512 (optimizado para alta resolución) | 0,540 | 0,634 | MIT | Hugging Face (ZhengPeng7/BiRefNet_HR) |

La variante 512x512 es la mejor opción de la familia BiRefNet para inferencia a baja resolución (512x512), con una mejora de 0,045 en maxFm y 0,028 en Smeasure frente a la versión general. BiRefNet_HR está diseñada para alta resolución y su rendimiento a 512x512 es notablemente inferior. No se dispone de datos de otros modelos comparables (como U2-Net, IS-Net o SAM) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos específicos en la información disponible; al ser un modelo de segmentación entrenado con datasets de imágenes, puede heredar sesgos de los datos de entrenamiento (no detallados).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir máscaras incorrectas en imágenes fuera de distribución o con objetos muy ambiguos.
- Limitaciones de contexto o idioma: el modelo está optimizado para resolución 512x512; a resoluciones muy distintas puede perder precisión. No es un modelo de lenguaje, por lo que no tiene capacidades multilingües.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Caveats para producción: requiere `custom_code` (no es un modelo estándar de transformers), lo que implica cargar código del repositorio; la inferencia se ha probado en FP16, por lo que otros formatos de cuantización no están validados oficialmente. El rendimiento en tareas COD y SOD no está cuantificado en la información disponible. El modelo tiene 752 descargas y 6 likes en Hugging Face, lo que indica una adopción moderada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet_512x512
- Modelo principal BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- Modelo BiRefNet_HR: https://huggingface.co/ZhengPeng7/BiRefNet_HR
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet
- Paper arXiv: https://arxiv.org/pdf/2401.03407
- Paper en revista CAAI AIR: https://www.sciopen.com/article/pdf/10.26599/AIR.2024.9150038.pdf
- Página del proyecto: https://www.birefnet.top
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Colab de inferencia de imagen única: https://colab.research.google.com/drive/14Dqg7oeBkFEtchaHLNpig2BcdkZEogba?usp=drive_link
- Colab de inferencia y evaluación: https://colab.research.google.com/drive/1MaEiBfJ4xIaZZn0DqKrhydHB8X97hNXl#scrollTo=DJ4meUYjia6S
- Carpeta de recursos en Google Drive: https://drive.google.com/drive/folders/1s2Xe0cjq-2ctnJBR24563yMSCOu4CcxM
- Versión en chino del paper: https://drive.google.com/file/d/1aBnJ_R9lbnC2dm8dqD0-pzP2Cu-U1Xpt/view?usp=drive_link
