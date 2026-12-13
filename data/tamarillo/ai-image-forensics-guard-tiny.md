# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

Tamarillo/ai-image-forensics-guard-tiny es un clasificador de imagenes ViT-Small (21,8 millones de parametros) disenado para detectar imagenes generadas por IA y deepfakes. Lo desarrolla el usuario Tamarillo y se presenta como sustituto directo, en una sola linea de codigo, de detectores previos como umm-maybe/AI-image-detector y Organika/sdxl-detector dentro de pipelines de `image-classification` de Hugging Face. Su esquema de etiquetas es `id2label = {0: "artificial", 1: "human"}` y no requiere `trust_remote_code`.

La version v2.1 se centra en el despliegue en el borde: pesa 0,6 GB en el repositorio, ejecuta inferencia en CPU en torno a 89,3 ms en FP32 y ofrece un ONNX FP16 de 43,9 MB pensado para ejecutarse en el navegador mediante Transformers.js. Esta optimizado para resistir la recompresion tipica de redes sociales (JPEG y WebP con perdida), un escenario donde muchos detectores pierden precision.

El modelo parte de WinKawaks/vit-small-patch16-224, se entrena con el corpus Tamarillo/ai-image-forensics-bfree-2026 y se distribuye bajo licencia Apache-2.0. Es relevante para quienes necesitan un detector ligero, sin dependencias propietarias y ejecutable en cliente, aunque su precision en imagenes limpias sin recompresion es inferior a la de alternativas del mismo tamano y a las variantes SigLIP-2 de la propia familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small, patch16, 768-d con destilacion de caracteristicas desde SigLIP2-384) |
| Parametros totales | 21.812.354 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 384x384 px) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 y FP32) |
| Modelo base | WinKawaks/vit-small-patch16-224 |
| Resolucion de entrada | 384x384 px |
| Etiquetas de salida | 0: artificial, 1: human |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer pequeno (ViT-Small con parches de 16x16) que parte de WinKawaks/vit-small-patch16-224 y se ajusta a 384x384 px. La innovacion principal de la v2.1 es la destilacion de caracteristicas de 768 dimensiones desde SigLIP2-384, lo que permite que un backbone de 21,8 millones de parametros herede representaciones de un modelo mucho mayor. La cabecera es la nativa `ViTForImageClassification`, sin codigo personalizado.

El entrenamiento utiliza el corpus Tamarillo/ai-image-forensics-bfree-2026 (14.800 imagenes de entrenamiento y 800 de test fuera de distribucion del generador Shuttle-3), complementado con srishti-kaushik/COCO-2017, finedet/openimages y OwensLab/CommunityForensics. El autor menciona un endurecimiento frente a recompresion de redes sociales (512 px, JPEG Q45 y WebP Q55) como parte del diseno. No se detalla en la informacion disponible el numero exacto de tokens ni si hubo RLHF o DPO, algo que no aplica a un clasificador de imagenes. Se incluye un fichero `calibration.json` con una temperatura opcional T = 1,6642 para calibrar las probabilidades softmax.

## Capacidades

- Clasificacion binaria de imagenes: distingue entre imagen artificial (generada por IA) e imagen humana (fotografia real).
- Deteccion de imagenes generadas por modelos de difusion y de deepfakes.
- Robustez frente a recompresion de redes sociales (JPEG y WebP con perdida).
- Inferencia en CPU con latencia baja (89,3 ms en FP32, 4 hilos x86).
- Exportacion ONNX FP16 de 43,9 MB con paridad de argmax del 100 por cien respecto a FP32 (delta maxima de probabilidad de 0,00306).
- Ejecucion en navegador mediante Transformers.js v3 con soporte nativo de `ViTForImageClassification`.
- Integracion en pipelines de `image-classification` de Hugging Face como sustituto directo de umm-maybe/AI-image-detector y Organika/sdxl-detector.
- SDK Python ONNX `tamarillo-guardrails` con integraciones NeMo y MCP (segun la model card).
- No soporta tool calling, agentes de texto, vision-lenguaje, audio ni razonamiento multi-paso; es exclusivamente un clasificador de imagenes.

## Casos de uso

- Moderacion de contenido en plataformas: filtrar imagenes sinteticas subidas por usuarios antes de su publicacion, aprovechando la robustez frente a recompresion de redes sociales y la baja latencia en CPU para procesar lotes grandes.
- Verificacion en el navegador: ejecutar el ONNX FP16 de 43,9 MB directamente en el cliente mediante Transformers.js para etiquetar imagenes sin enviar datos a un servidor, util en herramientas de periodismo o verificacion de hechos.
- Sidecar en pipelines de ingesta: integrar el modelo como microservicio CPU junto a un sistema de almacenamiento de imagenes para marcar automaticamente contenido sintetico en el momento de la subida.
- Deteccion de deepfakes en redes sociales: aplicar el detector a imagenes descargadas y recomprimidas, escenario donde el modelo supera a alternativas del mismo tamano segun la model card.
- Filtrado de datasets de entrenamiento: limpiar corpus de imagenes eliminando muestras generadas por IA antes de usarlas para entrenar otros modelos.
- Sustitucion directa en pipelines existentes: reemplazar umm-maybe/AI-image-detector u Organika/sdxl-detector cambiando solo el identificador del modelo, manteniendo el esquema de etiquetas y la firma de `pipeline()`.
- Automatizacion de flujos de cumplimiento: generar registros de procedencia de imagenes en entornos con requisitos de trazabilidad, usando el SDK ONNX y las integraciones MCP para agentes.

## Benchmarks y rendimiento

Datos publicados en la model card (EER menor es mejor; AUC mayor es mejor):

| Metrica | Valor |
|---|---|
| EER en Social-Media Recompressed | 27,83 % |
| EER en Synthbuster | 11,15 % |
| EER / AUC en 3-Corpus Unique [U3] | 24,70 % / 0,8152 |
| EER / AUC en 4-Suite Zero-Touch [Z4] | 25,49 % / 0,8078 |
| EER / AUC en 5-Suite [5S] | 25,78 % / 0,8120 |
| AUC en OpenFake Core (limpio) | 0,7391 |
| AUC en CommFor-Eval | 0,8289 |
| Recall de falsos a umbral 0,50 (OpenFake Core) | 38,4 % (FPR de fotos reales 3,8 %) |
| Recall de falsos a umbral 0,50 (Synthbuster) | 54,4 % (FPR de fotos reales 1,0 %) |
| Recall de falsos a umbral 0,50 (Social-Media Recompressed) | 58,3 % (FPR de fotos reales 15,9 %) |
| Latencia CPU FP32 ONNX (4 hilos x86) | 89,3 ms |

Comparativa con alternativas citadas en la model card:

| Modelo | Parametros | EER [U3] | AUC [U3] | EER [Z4] | AUC [Z4] |
|---|---|---|---|---|---|
| Tamarillo tiny (este modelo) | 21,8 M | 24,70 % | 0,8152 | 25,49 % | 0,8078 |
| buildborderless/CommunityForensics-DeepfakeDet-ViT | 21,8 M | 26,40 % | 0,8072 | 29,78 % | 0,7662 |
| Tamarillo v2 small (SigLIP-2) | 92,9 M | 21,66 % | 0,8589 | 22,79 % | 0,8497 |
| Tamarillo v2 base (SigLIP-2) | 93,2 M | 19,02 % | 0,8761 | 19,34 % | 0,8760 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (21,8 millones de parametros); en FP16 en torno a 44 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona correctamente en A100, H100, RTX 4090 y GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU sin GPU.
- CPU: 89,3 ms por imagen en FP32 ONNX con 4 hilos x86.
- Navegador: ONNX FP16 de 43,9 MB ejecutable con Transformers.js v3.
- Opciones de despliegue: `transformers` (pipeline de image-classification), ONNX Runtime, Transformers.js, SDK `tamarillo-guardrails`; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Throughput estimado: no disponible de forma agregada; a partir de la latencia de 89,3 ms se puede estimar en torno a 11 imagenes por segundo por nucleo de 4 hilos, aunque el dato exacto no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny | 21,8 M | 384x384 | Apache-2.0 | Deteccion de IA, robusta a recompresion | Hugging Face, ONNX, navegador |
| buildborderless/CommunityForensics-DeepfakeDet-ViT | 21,8 M | 384x384 | no disponible | Deteccion de deepfakes | Hugging Face |
| Tamarillo/ai-image-forensics-guard-small | 92,9 M | 224x224 | Apache-2.0 | Deteccion de IA con SigLIP-2 | Hugging Face |
| umm-maybe/AI-image-detector | no disponible | no disponible | no disponible | Deteccion de IA | Hugging Face |
| Organika/sdxl-detector | no disponible | no disponible | no disponible | Deteccion de imagenes SDXL | Hugging Face |

El modelo tiny gana a CommunityForensics-DeepfakeDet-ViT en las suites [U3], [Z4] y [5S], y en escenarios de recompresion social (+14,27 pp) y Synthbuster (+13,95 pp), pero pierde frente a el en OpenFake Core limpio y en CommFor-Eval. Las variantes SigLIP-2 de la misma familia logran menor EER a costa de mayor tamano y latencia.

## Limitaciones y advertencias

- Menor precision en imagenes limpias sin recompresion: AUC de 0,7391 en OpenFake Core frente a 0,8766 de CommunityForensics-DeepfakeDet-ViT.
- Peor rendimiento en su distribucion de entrenamiento (CommFor-Eval, AUC 0,8289) que la alternativa del mismo tamano (0,9711).
- Falsos positivos elevados bajo recompresion fuerte: 15,9 por ciento de FPR en fotos reales a umbral 0,50 en Social-Media Recompressed.
- Las probabilidades softmax no estan calibradas por defecto; se recomienda aplicar la temperatura T = 1,6642 de `calibration.json`.
- El umbral 0,50 puede no ser adecuado para produccion; conviene ajustarlo segun el coste relativo de falsos positivos y falsos negativos.
- No es un modelo multimodal ni de lenguaje: no procesa texto, audio ni video, y no soporta tool calling ni agentes.
- No se detallan sesgos demograficos ni geograficos en la informacion disponible; el rendimiento puede variar segun el generador de imagenes y el tipo de contenido.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantia de exactitud; el modelo debe complementarse con revision humana en contextos de moderacion sensibles.
- El autor no publica datos de robustez frente a ataques adversariales dirigidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX y integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Modelo base: https://huggingface.co/WinKawaks/vit-small-patch16-224
- Dataset COCO-2017: https://huggingface.co/datasets/srishti-kaushik/COCO-2017
- Dataset OpenImages: https://huggingface.co/datasets/finedet/openimages
- Dataset CommunityForensics: https://huggingface.co/datasets/OwensLab/CommunityForensics
- Variante small de la familia: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Variante base de la familia: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo comparable: https://huggingface.co/buildborderless/CommunityForensics-DeepfakeDet-ViT
- Detector sustituible: https://huggingface.co/umm-maybe/AI-image-detector
- Detector sustituible: https://huggingface.co/Organika/sdxl-detector
