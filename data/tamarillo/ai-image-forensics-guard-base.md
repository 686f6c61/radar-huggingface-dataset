# Tamarillo/ai-image-forensics-guard-base

## Resumen

Tamarillo/ai-image-forensics-guard-base es un clasificador de imagenes disenado para detectar contenido generado por IA y deepfakes en entornos de redes sociales. Lo desarrolla el usuario independiente Tamarillo y se construye mediante fine-tuning sobre el backbone google/siglip2-base-patch16-384, un encoder vision-lenguaje de 93,2 millones de parametros que opera a 384x384 pixeles. El modelo resuelve un problema concreto de trust and safety: distinguir imagenes artificiales de fotografias humanas reales incluso despues de que estas hayan sufrido recompresion agresiva tipica de plataformas sociales (JPEG Q45 y WebP Q55 a 512 px).

La relevancia actual del modelo reside en su posicionamiento como sustituto directo de una linea de codigo de detectores anteriores como umm-maybe/AI-image-detector y Organika/sdxl-detector, manteniendo el esquema de etiquetas id2label = {0: "artificial", 1: "human"}. Frente a su version v1, reduce el error equal error rate (EER) en el conjunto de cuatro suites de 20,79% a 19,34% y en el conjunto de tres corpus disjuntos de 20,62% a 19,02%, con mejoras notables en generadores de 2026 como flux.2-klein-9b, z-image-turbo y gpt-image-2.

El modelo se distribuye bajo licencia Apache-2.0, sin necesidad de trust_remote_code, con pesos en safetensors y ONNX (FP32 y FP16 con paridad de argmax del 100%). Su tamano contenido y su latencia de 304,5 ms en CPU FP32 lo hacen apto para gateways de moderacion en produccion y pipelines de revision forense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP-2 (vision transformer con atencion sigmoide), base-patch16 a 384x384 |
| Parametros totales | 93.177.602 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, no generativo) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 (paridad de argmax 100%, max delta p = 0,00151) |
| Idiomas soportados | no disponible (clasificacion visual, sin procesamiento de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx FP32 de 344,6 MB, model_fp16.onnx de 172,4 MB) |

## Arquitectura y entrenamiento

El modelo parte del backbone google/siglip2-base-patch16-384, un transformer de vision con atencion sigmoide (SigLIP-2) que procesa parches de 16x16 pixeles a una resolucion de entrada de 384x384. Sobre esta base se anade una cabeza de clasificacion binaria con dos etiquetas (artificial y human), produciendo logits que se convierten en probabilidades mediante softmax. El modelo se exporta a ONNX en FP32 y FP16 manteniendo paridad de decision completa.

El entrenamiento utiliza el corpus Tamarillo/ai-image-forensics-bfree-2026 (14.800 imagenes de entrenamiento mas 800 imagenes de test out-of-distribution del generador Shuttle-3), complementado con srishti-kaushik/COCO-2017, finedet/openimages y OwensLab/CommunityForensics. La model card no detalla el numero total de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador). Se incluye un fichero calibration.json con temperatura T = 1,3168 para calibracion opcional de las probabilidades, ya que la salida del pipeline es softmax sin calibrar.

## Capacidades

- Clasificacion binaria de imagen: distingue entre imagen artificial (generada por IA) e imagen humana (fotografia real).
- Deteccion de deepfakes y contenido sintetico de generadores recientes (flux.2-klein-9b, z-image-turbo, gpt-image-2, entre otros).
- Robustez frente a recompresion de redes sociales: mantiene rendimiento bajo JPEG Q45 y WebP Q55 a 512 px.
- Integracion directa con transformers mediante pipeline("image-classification") sin trust_remote_code.
- Compatibilidad con ONNX Runtime en CPU y GPU, con variantes FP32 y FP16.
- Calibracion de probabilidades opcional mediante temperatura almacenada en calibration.json.
- No soporta tool calling, agentes multi-paso, generacion de texto, vision-lenguaje generativa, audio ni razonamiento textual.

## Casos de uso

- Moderacion de contenido en plataformas sociales: el modelo actua como filtro previo que marca imagenes sospechosas de ser generadas por IA antes de la revision humana, con 73,6% de recall de falsos y 14,7% de FPR bajo recompresion agresiva.
- Gateways de trust and safety en GPU: al exportarse a ONNX FP16 (172,4 MB) y ejecutarse en 304,5 ms en CPU FP32, puede desplegarse como microservicio de clasificacion en pipelines de moderacion de alto volumen.
- Revision forense en equipos SOC: sustituto directo de detectores previos en flujos de analisis de evidencia visual, manteniendo el esquema de etiquetas existente sin cambios de codigo.
- Verificacion de autenticidad en periodismo y fact-checking: clasificacion rapida de imagenes recibidas por canales de verificacion para priorizar cuales requieren analisis forense profundo.
- Deteccion de imagenes sinteticas en marketplaces y plataformas de anuncios: filtrado automatizado de imagenes de producto generadas por IA que puedan infringir politicas.
- Demo interactiva en navegador: la familia incluye una demo WASM en Hugging Face Spaces que ejecuta la variante tiny en local, util para pruebas de concepto sin infraestructura.
- Investigacion en deteccion de deepfakes: el corpus companero ai-image-forensics-bfree-2026 y las metricas publicadas permiten reproducir y comparar experimentos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Social-Media Recompressed EER | 20,29% (AUC 0,876) |
| Synthbuster EER | 9,55% (AUC 0,973, FPR real 0,0%) |
| 3-Corpus Unique [U3] EER / AUC | 19,02% / 0,8761 |
| 4-Suite Zero-Touch [Z4] EER / AUC | 19,34% / 0,8760 |
| 5-Suite Public Mean EER / AUC | 19,61% / 0,8786 |
| OpenFake Core EER / AUC | 21,00% / 0,853 |
| Latencia CPU FP32 ONNX | 304,5 ms |

Comparativa interna de la familia v2:

| Modelo | Backbone | Parametros | Resolucion | Social-Recomp EER | Synthbuster EER | [U3] EER / AUC | [Z4] EER / AUC |
|---|---|---|---|---|---|---|---|
| guard-tiny | dinov2-small | 22,1M | 224x224 | 37,12% | 14,40% | 27,53% / 0,7854 | 29,92% / 0,7571 |
| guard-small | siglip2-base-224 | 92,9M | 224x224 | 26,17% | 10,70% | 21,66% / 0,8589 | 22,79% / 0,8497 |
| guard-base (este) | siglip2-base-384 | 93,2M | 384x384 | 20,29% | 9,55% | 19,02% / 0,8761 | 19,34% / 0,8760 |

Referencia externa: el modelo haywoodsloan-195m (195,2M parametros, solo GPU, sin ONNX) obtiene 17,92% EER y 0,9012 AUC en [U3], y 0,8815 AUC en [Z4].

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (93,2M parametros) y aproximadamente 0,4 GB en FP16; el modelo completo en FP32 ocupa 344,6 MB en ONNX y 172,4 MB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); en servidor, A100 o H100 no son necesarias pero funcionan para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime en CPU o GPU, y exportacion a otros runtimes compatibles con ONNX.
- Latencia y throughput: 304,5 ms por imagen en CPU FP32 ONNX; en GPU la latencia es sustancialmente menor (no cuantificada en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | EER [U3] | AUC [U3] | Licencia | ONNX |
|---|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base | 93,2M | 384x384 | 19,02% | 0,8761 | Apache-2.0 | Si (FP32/FP16) |
| Tamarillo/ai-image-forensics-guard-small | 92,9M | 224x224 | 21,66% | 0,8589 | Apache-2.0 | Si (FP32/FP16) |
| haywoodsloan-195m | 195,2M | no disponible | 17,92% | 0,9012 | no disponible | No |
| umm-maybe/AI-image-detector | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Organika/sdxl-detector | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las probabilidades de salida del pipeline no estan calibradas por defecto; para umbrales de decision ajustados debe aplicarse la temperatura T = 1,3168 de calibration.json.
- El recall de falsos en OpenFake Core es del 46,3% con FPR de 3,6% al umbral 0,50, lo que implica una tasa de deteccion moderada en condiciones limpias.
- Bajo recompresion agresiva de redes sociales el FPR sube al 14,7%, con riesgo de falsos positivos sobre fotografias reales.
- No es un modelo generativo: no soporta texto, tool calling, agentes ni razonamiento multi-paso.
- El rendimiento esta optimizado para el dominio de imagenes de redes sociales; otros dominios (imagen medica, satelital, cientifica) no estan cubiertos por los benchmarks publicados.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea ante generadores no vistos o tecnicas de evasion adversarial.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre sesgos demograficos del corpus de entrenamiento.
- La model card no documenta sesgos conocidos por genero, etnia o tipo de imagen; se recomienda auditoria propia antes de desplegar en moderacion automatizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-384
- Dataset companero: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Demo interactiva WASM: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Variante tiny: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Variante small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Detector previo sustituible: https://huggingface.co/umm-maybe/AI-image-detector
- Detector previo sustituible: https://huggingface.co/Organika/sdxl-detector
- Dataset COCO-2017: https://huggingface.co/datasets/srishti-kaushik/COCO-2017
- Dataset OpenImages: https://huggingface.co/datasets/finedet/openimages
- Dataset CommunityForensics: https://huggingface.co/datasets/OwensLab/CommunityForensics
