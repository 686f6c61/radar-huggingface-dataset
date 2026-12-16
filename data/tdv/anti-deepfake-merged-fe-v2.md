# TDV/anti-deepfake-merged-fe-v2

## Resumen

El repositorio TDV/anti-deepfake-merged-fe-v2 agrupa tres detectores independientes de deepfake y face-swap entrenados por el autor TDV sobre el corpus merged_fe_v2 (1.612 vídeos). Cada subcarpeta contiene un backbone distinto afinado: DINOv3-ConvNeXt-Tiny a 256² (28,1 M de parámetros), DINOv2-ViT-S/14 con 4 registros a 224² (unos 22,1 M) y DINOv3-ViT A0 a 256² (28,7 M). La tarea es clasificación de vídeo a nivel de fotograma agregado: decidir si un vídeo contiene una cara manipulada.

El modelo recomendado, dinov3_convnext, reporta 1,0000 de AUC macro en el conjunto de test (N=312) y 0,9977 de ROC-AUC en el conjunto externo DLC v2 (N=260, 124 países), con un 99,6 % de recall a un umbral operativo de 0,555. Los otros dos backbones priorizan alternativas ViT: dinov2_reg4 ofrece mayor recall a costa de más falsos positivos, y dinov3_vit_a0 alcanza 0,0 % de FPR en el conjunto OOD Suite C.

Es relevante porque propone un pipeline de detección de deepfakes de bajo coste (repositorio de 0,3 GB, backbones de 22-29 M de parámetros) con calibración documentada y licencia Apache 2.0, lo que facilita su integración en plataformas de moderación de contenido sin depender de modelos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres backbones independientes: DINOv3-ConvNeXt-Tiny, DINOv2-ViT-S/14 con 4 registros y DINOv3-ViT A0 |
| Parametros totales | 28,1 M (dinov3_convnext), ~22,1 M (dinov2_reg4), 28,7 M (dinov3_vit_a0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 224² o 256² por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificador de vídeo, sin componente lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Los tres modelos son clasificadores de imagen/vídeo de una sola etapa construidos sobre backbones de visión preentrenados: DINOv3-ConvNeXt-Tiny (arquitectura convolucional híbrida de DINOv3), DINOv2-ViT-S/14 con cuatro tokens de registro y DINOv3-ViT A0. Cada uno se afinó de forma independiente (sin ensamblado multi-modelo) sobre el corpus merged_fe_v2, compuesto por 1.612 vídeos que cubren FE Real, Raw DeepLiveCam 720², DLC+GFPGAN 512² y DreamID-V 200².

El muestreo de dominios fue equilibrado: 50 % real, 25 % DLC+GFPGAN, 12,5 % Raw DLC y 12,5 % DreamID-V. El early stopping se aplicó estrictamente sobre el split val/ con patience=3, y los umbrales de decisión (τ_val de 0,555, 0,805 y 0,900) se fijaron únicamente sobre la captura de validación para preservar el aislamiento del test. La inferencia opera sobre fotogramas completos sin recorte facial (face_crop=False), con pooling temporal configurable (por ejemplo, mean sobre 16 fotogramas).

## Capacidades

- Clasificación binaria vídeo real frente a vídeo manipulado (deepfake / face-swap).
- Detección de manipulaciones generadas por DeepLiveCam (raw y con postproceso GFPGAN) y DreamID-V.
- Agregación temporal de predicciones por fotograma con pooling configurable (mean u otras estrategias expuestas por la API).
- Salida con veredicto y probabilidad media de falsedad (fake_prob_mean).
- Umbral de decisión calibrado y configurable por backend.
- Generalización zero-shot a conjuntos externos (DLC v2 con 124 países).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Moderación de contenido en plataformas sociales: ejecutar el detector sobre vídeos subidos por usuarios para marcar posibles face-swaps antes de publicación; el bajo coste (28 M de parámetros) permite procesar lotes en GPU consumer.
- Verificación de identidad en onboarding remoto: usar dinov3_vit_a0 cuando se prioriza un 0,0 % de FPR en conjuntos OOD, reduciendo rechazos falsos de usuarios legítimos.
- Auditoría de campañas de desinformación: analizar vídeos virales con el detector recomendado (dinov3_convnext) y revisar manualmente los casos con probabilidad intermedia.
- Detección en pipelines de noticias y fact-checking: integrar el predictor en un servicio que reciba vídeos y devuelva veredicto y probabilidad para triaje editorial.
- Investigación en forense digital: comparar los tres backbones sobre muestras propias para estudiar sensibilidad a distintos generadores (DLC, GFPGAN, DreamID-V).
- Filtrado previo en datasets de entrenamiento: descartar vídeos sintéticos antes de construir corpus de visión o de reentrenar modelos generativos.
- Monitorización de contenido en directo (con muestreo de fotogramas): aplicar el modelo a fotogramas extraídos cada N segundos para alertar de posibles emisiones manipuladas.

## Benchmarks y rendimiento

Resultados sobre merged_fe_v2/test (N=312) y OOD Suite C (N=24):

| Modelo (τ_val) | Test Macro AUC | Combined AUC | Raw DLC AUC (Rec) | DLC+GFPGAN AUC (Rec) | DreamID-V AUC (Rec) | OOD Suite C AUC (FPR) |
|---|---|---|---|---|---|---|
| dinov3_convnext (0,555) | 1,0000 | 1,0000 | 1,0000 (100,0 %) | 1,0000 (100,0 %) | 1,0000 (100,0 %) | 1,0000 (25,0 %) |
| dinov2_reg4 (0,805) | 0,9325 | 0,9407 | 0,9167 (91,7 %) | 0,9434 (97,9 %) | 0,9375 (95,8 %) | 0,8125 (75,0 %) |
| dinov3_vit_a0 (0,900) | 0,9247 | 0,9055 | 0,8889 (91,7 %) | 0,8991 (84,2 %) | 0,9861 (100,0 %) | 1,0000 (0,0 %) |

Resultados zero-shot sobre DLC v2 (124 países, N=260 no vistos):

| Modelo (τ_op) | DLC v2 ROC-AUC | DLC v2 PR-AUC | Recall @ τ_op | F1 @ τ_op | Δ AUC vs. DLC v1 |
|---|---|---|---|---|---|
| dinov3_convnext (0,555) | 0,9977 | 0,9998 | 99,6 % (235/236) | 0,981 | -0,0023 |
| dinov2_reg4 (0,805) | 0,9237 | 0,9900 | 97,5 % (230/236) | 0,964 | -0,0197 |
| dinov3_vit_a0 (0,900) | 0,8902 | 0,9875 | 88,6 % (209/236) | 0,925 | -0,0089 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en fp32 con cualquiera de los tres backbones (22-29 M de parámetros); en fp16/bf16 la huella es aún menor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3050, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con CUDA; también es viable en CPU para procesamiento por lotes no crítico en latencia.
- Opciones de despliegue: la model card solo documenta inferencia vía script predict_video.py y API Python con huggingface_hub y PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de visión de este tamaño).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TDV dinov3_convnext (este repo) | 28,1 M | 256² por fotograma | 1,0000 Test Macro AUC; 0,9977 DLC v2 ROC-AUC | Apache 2.0 | Hugging Face |
| TDV dinov2_reg4 (este repo) | ~22,1 M | 224² por fotograma | 0,9325 Test Macro AUC; 0,9237 DLC v2 ROC-AUC | Apache 2.0 | Hugging Face |
| TDV dinov3_vit_a0 (este repo) | 28,7 M | 256² por fotograma | 0,9247 Test Macro AUC; 0,0 % FPR en OOD Suite C | Apache 2.0 | Hugging Face |
| Otros detectores de deepfake públicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con detectores externos de deepfake (por ejemplo, modelos de la literatura tipo Xception o EfficientNet afinados), por lo que la comparación se limita a los tres backbones del propio repositorio.

## Limitaciones y advertencias

- Los umbrales τ_val se calibraron sobre una única captura de validación (19 capturas, dispositivo 3e257fa8); en producción se recomienda recalibrar el umbral con datos reales propios sin reentrenar pesos.
- El recorte facial (face_crop=True) degrada la precisión y está desactivado por defecto; los pipelines que recorten caras antes de la inferencia pueden obtener resultados peores.
- El rendimiento se ha medido sobre un corpus concreto (FE Real, DeepLiveCam, GFPGAN, DreamID-V); la generalización a otros generadores no está documentada.
- dinov3_convnext presenta un 25,0 % de FPR en OOD Suite C, por lo que en escenarios con muchos negativos reales conviene revisar falsos positivos.
- dinov2_reg4 muestra un FPR del 75,0 % en OOD Suite C y un AUC de 0,8125 en ese conjunto; no es adecuado para despliegues con requisitos estrictos de falsos positivos.
- dinov3_vit_a0 tiene menor recall en Raw DLC (91,7 %) y DLC+GFPGAN (84,2 %) que el resto.
- Es un clasificador binario de visión: no genera explicaciones, no localiza la región manipulada y no ofrece probabilidad calibrada más allá del umbral documentado.
- No hay información sobre sesgos demográficos, étnicos o de género en el entrenamiento; el conjunto DLC v2 cubre 124 países, pero no se reportan métricas desagregadas por subgrupo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los backbones preentrenados subyacentes (DINOv2, DINOv3) antes de un despliegue productivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de validación independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/TDV/anti-deepfake-merged-fe-v2
- Repositorio clonable: https://huggingface.co/TDV/anti-deepfake-merged-fe-v2 (git clone)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, demos o repositorios externos.
