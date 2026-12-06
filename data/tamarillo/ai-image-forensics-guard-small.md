# Tamarillo/ai-image-forensics-guard-small

## Resumen

Tamarillo/ai-image-forensics-guard-small es un clasificador de imágenes especializado en la detección de imágenes generadas por IA y deepfakes, desarrollado por el usuario Tamarillo. Se construye sobre el backbone SigLIP-2 (`google/siglip2-base-patch16-224`) y se distribuye como un modelo nativo de `AutoModelForImageClassification` en Hugging Face, sin necesidad de `trust_remote_code`. Su objetivo es actuar como sustituto directo de detectores previos como `umm-maybe/AI-image-detector` y `Organika/sdxl-detector` manteniendo el mismo esquema de etiquetas (`0: artificial`, `1: human`).

La propuesta de valor del modelo es el equilibrio entre velocidad y precisión forense: con 92,9 millones de parámetros y entrada de 224×224 píxeles, logra una latencia de unos 98,3 ms en CPU en FP32, lo que lo sitúa por debajo de los 100 ms y lo hace viable para microservicios y pasarelas de moderación de alto rendimiento. Frente a su versión anterior (ConvNeXtV2-Tiny a 384 px), reduce el EER agregado de tres corpus de 26,22 % a 21,66 %, y frente al modelo base de 384 px es aproximadamente 3,1 veces más rápido.

El modelo está pensado para entornos de producción donde se necesita filtrar contenido sintético a escala, incluyendo imágenes recomprimidas por redes sociales. Se publica bajo licencia Apache-2.0 y con pesos en safetensors y ONNX (FP32 y FP16), lo que facilita su despliegue tanto en servidores con GPU como en CPU o incluso en el navegador mediante la demo WASM asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión SigLIP-2 (ViT base, patch 16, 224×224) para clasificación de imágenes |
| Parametros totales | 92.885.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 publicados; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo emplea un backbone SigLIP-2 base con parches de 16 píxeles y resolución de entrada de 224×224, adaptado como clasificador binario de dos clases (`artificial` / `human`). La cabeza de clasificación sustituye la salida original de SigLIP-2 y se entrena de forma supervisada sobre un corpus propio de imágenes generadas y reales. El modelo base es `google/siglip2-base-patch16-224`, cuantizado en el proceso según los tags del repositorio.

El entrenamiento utiliza el dataset `Tamarillo/ai-image-forensics-bfree-2026` (14.800 imágenes de entrenamiento más 800 imágenes de test OOD del generador Shuttle-3), complementado con `srishti-kaushik/COCO-2017`, `finedet/openimages` y `OwensLab/CommunityForensics`. La model card no detalla el número total de tokens ni si hubo fases de RLHF o DPO, algo esperable en un clasificador de visión. Sí se documenta una calibración de temperatura con `T = 1.1049` almacenada en `calibration.json`, que permite convertir las probabilidades softmax sin calibrar en probabilidades calibradas sin cambiar el argmax por defecto a 0,50.

Una innovación destacable es el endurecimiento frente a recomprresión de redes sociales: el modelo se evalúa con imágenes recomprimidas a 512 px con JPEG Q45 y WebP Q55, y mantiene un EER de 26,17 % en ese escenario. También se publican dos variantes ONNX con paridad de argmax del 100 % respecto a PyTorch (FP32 y FP16, con una diferencia máxima de probabilidad de 0,00206), lo que garantiza consistencia entre el despliegue en servidor y en el navegador.

## Capacidades

- Clasificación binaria de imágenes en dos etiquetas: `artificial` (generada por IA) y `human` (fotografía real).
- Detección de imágenes sintéticas procedentes de generadores modernos, incluidos flux.2-klein-9b y z-image-turbo según los datos de la model card.
- Detección de deepfakes y contenido manipulado en contextos de moderación.
- Robustez frente a recomprresión de redes sociales (JPEG y WebP con calidad reducida).
- Inferencia nativa en `transformers` mediante `pipeline("image-classification")` sin `trust_remote_code`.
- Exportación ONNX con paridad FP32/FP16 para despliegue en CPU y en navegador (WASM).
- Calibración de probabilidades opcional mediante temperatura (`T = 1.1049`).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Moderación de contenido en plataformas sociales: el modelo puede actuar como puerta de entrada en un pipeline de moderación para marcar imágenes sospechosas de ser generadas por IA antes de una revisión humana, gracias a su latencia inferior a 100 ms en CPU y a su robustez frente a recomprresión.
- Microservicios de verificación de autenticidad: integrado como endpoint de clasificación en un servicio HTTP, permite validar imágenes subidas por usuarios en tiempo real sin necesidad de GPU.
- Detección de deepfakes en verificación de identidad: combinado con otros sistemas biométricos, puede señalar imágenes faciales sintéticas en procesos de onboarding o KYC.
- Filtrado de datasets de entrenamiento: permite limpiar corpus de imágenes reales eliminando muestras generadas por IA antes de entrenar otros modelos, usando el clasificador como etapa de cribado.
- Moderación en el navegador: la variante ONNX FP16 y la demo WASM permiten ejecutar la detección localmente en el cliente, sin enviar imágenes a un servidor, útil para aplicaciones de privacidad.
- Monitorización de campañas publicitarias: detección de creatividades generadas por IA en inventarios publicitarios para cumplir políticas de transparencia.
- Análisis forense de medios: apoyo a equipos de verificación periodística para clasificar rápidamente lotes de imágenes recibidas de fuentes no verificadas.

## Benchmarks y rendimiento

Los datos de la model card permiten comparar el modelo con sus hermanos de familia y con alternativas del ecosistema. Se presentan los agregados publicados:

| Metrica | Valor |
|---|---|
| EER Social-Media Recompressed | 26,17 % |
| EER Synthbuster | 10,70 % |
| EER 3-Corpus Unique [U3] | 21,66 % |
| AUC 3-Corpus Unique [U3] | 0,8589 |
| EER 4-Suite Zero-Touch [Z4] | 22,79 % |
| AUC 4-Suite Zero-Touch [Z4] | 0,8497 |
| EER 5-Suite Public Mean [5S] | 22,65 % |
| EER OpenFake Core | 24,85 % |
| Latencia CPU FP32 ONNX | 98,3 ms |
| Paridad ONNX FP16 vs FP32 | 100 % argmax, delta p max 0,00206 |

Comparativa con modelos de la misma familia y alternativas citadas en la model card:

| Modelo | Backbone | Parametros | Resolucion | EER [U3] | AUC [U3] | EER [Z4] | Latencia CPU |
|---|---|---|---|---|---|---|---|
| guard-tiny (v2) | ViT-small-patch16-224 | 21,8M | 384×384 | 24,70 % | 0,8152 | 25,49 % | 89,3 ms |
| guard-small (este) | SigLIP-2-base-patch16-224 | 92,9M | 224×224 | 21,66 % | 0,8589 | 22,79 % | 98,3 ms |
| guard-base (v2) | SigLIP-2-base-patch16-384 | 93,2M | 384×384 | 19,02 % | 0,8761 | 19,34 % | 304,5 ms |
| Ateeqq-SigLIP | SigLIP | no disponible | no disponible | no disponible | 0,8591 | no disponible | 99,2 ms |
| umm-maybe/AI-image-detector | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 139,5 ms |
| Organika/sdxl-detector | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 139,2 ms |

En el punto de operación por defecto (argmax 0,50) el modelo alcanza un 59,3 % de recall de imágenes falsas y un 8,3 % de FPR sobre fotos reales en OpenFake Core, un 62,3 % de recall y 0,0 % de FPR en Synthbuster, y un 71,2 % de recall y 23,0 % de FPR bajo estrés de recomprresión social.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para el modelo completo (92,9M de parámetros, unos 372 MB de pesos), y alrededor de 186 MB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y permiten procesar lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, e incluso en CPU sin problemas.
- Despliegue: `transformers` (nativo), ONNX Runtime (FP32 y FP16), llama.cpp no aplica (no es un modelo de lenguaje), vLLM no aplica, TGI no aplica. La demo WASM permite ejecución en navegador.
- Latencia: 98,3 ms por imagen en CPU FP32 según la model card; en GPU la latencia será sensiblemente menor aunque no se publica cifra concreta. El throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER [U3] | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-small | 92,9M | Imagen 224×224 | 21,66 % | Apache-2.0 | Hugging Face, ONNX FP32/FP16 |
| Tamarillo/ai-image-forensics-guard-base | 93,2M | Imagen 384×384 | 19,02 % | Apache-2.0 | Hugging Face, ONNX FP32/FP16 |
| Tamarillo/ai-image-forensics-guard-tiny | 21,8M | Imagen 384×384 | 24,70 % | Apache-2.0 | Hugging Face, ONNX FP16/FP32 |
| Ateeqq-SigLIP | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| umm-maybe/AI-image-detector | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Organika/sdxl-detector | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo se posiciona como la opción intermedia de la familia: más preciso que `tiny` y mucho más rápido que `base`, con un EER [U3] de 21,66 % frente al 24,70 % de `tiny` y el 19,02 % de `base`, y una latencia de 98,3 ms frente a 89,3 ms y 304,5 ms respectivamente.

## Limitaciones y advertencias

- El modelo es un clasificador binario y no proporciona explicaciones ni mapas de calor sobre las regiones que motivan la decisión.
- Las probabilidades por defecto no están calibradas; para umbrales de decisión ajustados conviene aplicar la temperatura `T = 1.1049` de `calibration.json`.
- El rendimiento cae en escenarios de recomprresión agresiva: el FPR sobre fotos reales sube al 23,0 % bajo estrés de redes sociales, lo que puede generar falsos positivos en producción.
- No se documentan sesgos demográficos, geográficos ni de tipo de contenido; un clasificador forense puede comportarse de forma desigual según la distribución de las imágenes.
- Riesgo de alucinación no aplica en sentido estricto, pero sí existe riesgo de clasificaciones erróneas confiadas, especialmente en imágenes híbridas o retocadas parcialmente.
- No procesa texto ni audio: su uso está limitado a imágenes.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- El modelo se entrenó con datos de 2026 y generadores concretos; generadores futuros pueden degradar su precisión fuera de la distribución de entrenamiento.
- La model card no publica información sobre el proceso de anotación, posibles duplicados en el corpus ni auditorías de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset asociado: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Modelo hermano tiny: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Modelo hermano base: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Alternativa umm-maybe: https://huggingface.co/umm-maybe/AI-image-detector
- Alternativa Organika: https://huggingface.co/Organika/sdxl-detector
- Dataset COCO-2017: https://huggingface.co/datasets/srishti-kaushik/COCO-2017
- Dataset Open Images: https://huggingface.co/datasets/finedet/openimages
- Dataset Community Forensics: https://huggingface.co/datasets/OwensLab/CommunityForensics

Nota: los resultados de la búsqueda web sobre "Tamarillo" corresponden a la fruta y no guardan relación con el modelo; se han descartado por no ser relevantes.
