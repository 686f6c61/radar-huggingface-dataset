# Sec365/sec365-epi-2-train-ckpts

## Resumen

Sec365 EPI-2 (checkpoints de entrenamiento) es un repositorio de Hugging Face publicado por Sec365 Tecnologia em Cibersegurança Ltda. que contiene los checkpoints brutos del detector de objetos EPI-2, orientado a la detección de equipos de protección individual (EPI) en imágenes: guantes, gafas y botas, además de sus clases negativas (sin guante, sin gafas, sin bota). El modelo se basa en RF-DETR Small a resolución 512 y se entrenó sobre el dataset BIDJOE/ppe-14classes, con 28.800 imágenes en formato YOLO remapeadas a 6 clases en formato COCO.

Este repositorio no es el artefacto de inferencia final, sino el archivo de entrenamiento: checkpoints de PyTorch Lightning (.ckpt), variantes EMA/nano (.pth) y una exportación ONNX FP32 de aproximadamente 114 MB. La versión lista para inferencia se publica por separado en Sec365/sec365-epi-2. El checkpoint seleccionado corresponde a la época 2 de 16, elegido por mejor mAP50:95 con pesos EMA, y alcanza mAP50 0,599 y mAP50:95 0,301 en validación.

Su relevancia es acotada: se trata de un modelo de nicho, en portugués y con fines de seguridad laboral, publicado bajo licencia CC-BY-NC-4.0, lo que restringe el uso comercial sin licencia adicional. Es útil para equipos que quieran reproducir el entrenamiento, ajustar el detector o auditar los pesos, más que para desplegarlo directamente en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Small @512 (detector de objetos basado en transformer, Apache-2.0) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos) |
| Tipos de cuantización | ONNX FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | portugués (etiqueta de idioma del repositorio: pt) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | PyTorch Lightning (.ckpt), PyTorch (.pth, variantes EMA/nano), ONNX (.onnx) |
| Tamaño del repositorio | 0,9 GB |
| Resolución de entrada | 512 |
| Clases | luva, oculos, bota, sem_luva, sem_oculos, sem_bota |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea RF-DETR Small a resolución 512, una arquitectura de detección de objetos basada en transformer (DETR) publicada bajo Apache-2.0. El entrenamiento se realizó sobre el dataset BIDJOE/ppe-14classes, compuesto por 28.800 imágenes en formato YOLO que fueron remapeadas a 6 clases en formato COCO: tres clases de presencia de EPI (guante, gafas, bota) y tres clases de ausencia (sin guante, sin gafas, sin bota).

La campaña de entrenamiento duró 16 épocas y se ejecutó en una única RTX 3060 de 12 GB. El checkpoint publicado como mejor modelo se seleccionó en la época 2 según mAP50:95 con pesos EMA, lo que sugiere un ajuste temprano y un posible sobreajuste posterior en el resto de épocas. No se documenta el número total de tokens ni la composición detallada del dataset, ni si hubo técnicas de alineación como RLHF o DPO (no aplicables habitualmente a detección de objetos). Tampoco se describe ninguna innovación técnica adicional más allá del uso de RF-DETR y la exportación a ONNX FP32.

## Capacidades

- Detección de objetos en imágenes con 6 clases: luva (guante), oculos (gafas), bota (bota) y sus negativas sem_luva, sem_oculos y sem_bota.
- Identificación simultánea de presencia y ausencia de EPI, lo que permite generar alertas de cumplimiento.
- Exportación a ONNX FP32 para despliegue en entornos con runtime ONNX.
- Pesos en formato PyTorch Lightning y PyTorch (.pth EMA/nano) para reentrenamiento y ajuste fino.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general ni tool calling: es exclusivamente un detector de objetos.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada a las etiquetas en portugués del dataset; no hay comprensión de lenguaje natural.
- No dispone de modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Auditoría de cumplimiento de EPI en obra: el detector puede procesar imágenes o fotogramas de vídeo para identificar si un trabajador lleva guantes, gafas y botas, y emitir alertas cuando aparecen las clases negativas (sem_luva, sem_oculos, sem_bota).
- Control de acceso en plantas industriales: integrado en cámaras de entrada, el modelo verifica el equipamiento antes de permitir el paso a zonas de riesgo.
- Revisión posterior de grabaciones de seguridad: el ONNX FP32 permite ejecutar el detector en lotes sobre archivos de vídeo para generar informes de incidentes.
- Investigación y reproducción académica: los checkpoints de PyTorch Lightning permiten reproducir el entrenamiento, analizar la evolución por épocas y comparar variantes EMA/nano.
- Ajuste fino con datos propios: los pesos .pth y .ckpt sirven como punto de partida para adaptar el detector a otros EPI o a dominios específicos (por ejemplo, cascos o arneses).
- Despliegue en dispositivos con runtime ONNX: la exportación ONNX FP32 (~114 MB) facilita la integración en pipelines de visión por computador con ONNX Runtime en CPU o GPU.
- Validación de proveedores de EPI: análisis de imágenes de catálogo o de campo para verificar la presencia de los tres tipos de protección.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de validación del checkpoint seleccionado:

| Métrica | Valor |
|---|---|
| mAP50 | 0,599 |
| mAP50:95 | 0,301 |
| Precisión | 0,678 |
| Recall | 0,591 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una RTX 3060 de 12 GB, y la exportación ONNX FP32 ocupa aproximadamente 114 MB en disco.
- GPU recomendadas: no disponible; el autor documenta una RTX 3060 12 GB para el entrenamiento.
- Compatibilidad con GPU de consumo: el entrenamiento cupo en una RTX 3060 12 GB, por lo que la inferencia es viable en GPU de consumo similares o inferiores.
- Opciones de despliegue: ONNX Runtime (exportación ONNX FP32), PyTorch (checkpoints .ckpt y .pth). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio autor indica que la arquitectura base es RF-DETR Small @512 bajo licencia Apache-2.0, pero no se ofrecen métricas de otros detectores para comparar.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 EPI-2 (checkpoints) | no disponible | no aplica | mAP50 0,599; mAP50:95 0,301 | CC-BY-NC-4.0 | Hugging Face |
| RF-DETR Small @512 (base) | no disponible | no aplica | no disponible | Apache-2.0 | upstream |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial sin licencia separada de los titulares de los derechos; el uso comercial requiere negociación adicional.
- El repositorio contiene checkpoints de entrenamiento, no un modelo de inferencia listo para producción; para inferencia debe usarse Sec365/sec365-epi-2.
- El checkpoint seleccionado corresponde a la época 2 de 16, lo que indica un ajuste temprano y sugiere que las épocas posteriores no mejoraron la métrica; conviene validar el comportamiento real antes de desplegar.
- Las métricas de validación son moderadas (mAP50:95 de 0,301 y recall de 0,591), lo que implica falsos negativos frecuentes en la detección de EPI.
- El modelo está orientado a un dominio muy específico (EPI en imágenes de seguridad laboral) y no generaliza a otras tareas de visión.
- Las etiquetas están en portugués y el dataset es de origen brasileño; puede haber sesgos de dominio en condiciones de iluminación, ángulo o vestimenta no representadas.
- No se documentan sesgos demográficos ni análisis de robustez; el riesgo de alucinación no aplica en el sentido de generación de texto, pero sí el riesgo de detecciones falsas o ausencias no detectadas.
- Los componentes upstream (RF-DETR, dataset BIDJOE/ppe-14classes) mantienen sus propias licencias, que no quedan cubiertas por la CC-BY-NC-4.0 del repositorio.
- No se autoriza el uso de datos personales o protegidos por secreto según la propia model card.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/Sec365/sec365-epi-2-train-ckpts
- Modelo de inferencia: https://huggingface.co/Sec365/sec365-epi-2
- Dataset: https://huggingface.co/datasets/BIDJOE/ppe-14classes
- DOI: https://doi.org/10.57967/hf/12701
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
- ORCID de los autores: https://orcid.org/0000-0002-4542-3926 , https://orcid.org/0000-0002-7068-8889 , https://orcid.org/0009-0006-6665-536X , https://orcid.org/0009-0002-4479-1337 , https://orcid.org/0009-0007-7839-0749 , https://orcid.org/0009-0004-4840-0932 , https://orcid.org/0009-0002-9263-4299 , https://orcid.org/0009-0003-2352-5942 , https://orcid.org/0009-0008-9204-9122
