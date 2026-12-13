# Tamarillo/ai-image-forensics-guard-small

## Resumen

Tamarillo/ai-image-forensics-guard-small es un clasificador de imágenes diseñado para detectar imágenes generadas por IA y deepfakes. Lo desarrolla Tamarillo y se apoya en el backbone SigLIP-2 (google/siglip2-base-patch16-224), un transformer de visión con 92.885.762 parámetros y entrada de 224×224 píxeles. El modelo resuelve un problema concreto de moderación y verificación: distinguir contenido sintético de fotografía real en entornos de alta throughput, donde la latencia importa tanto como la precisión.

La propuesta diferencial es su perfil de rendimiento: inferencia en CPU en torno a 98,3 ms en FP32 (ONNX), lo que lo sitúa por debajo de alternativas como umm-maybe (139,5 ms) u Organika (139,2 ms). Se distribuye con pesos safetensors y ONNX (FP32 de 343,4 MB y FP16 de 171,8 MB con paridad de argmax del 100 %), sin necesidad de trust_remote_code, y está pensado como reemplazo directo en pipelines de image-classification de Hugging Face con el esquema de etiquetas {0: "artificial", 1: "human"}.

Es relevante ahora porque la proliferación de generadores de imagen de alta calidad (flux.2-klein-9b, z-image-turbo, SDXL) ha convertido la forensia de imágenes en una necesidad operativa para plataformas sociales, medios y sistemas de verificación. El modelo está endurecido frente a recomposición de redes sociales (JPEG Q45 a 512 px + WebP Q55) y se publica bajo licencia Apache-2.0, lo que facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión SigLIP-2 (google/siglip2-base-patch16-224), clasificación de imágenes |
| Parametros totales | 92.885.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224 píxeles) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); pesos safetensors en precisión original |
| Idiomas soportados | no disponible (clasificador de imágenes, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (model.onnx FP32, model_fp16.onnx FP16) |

## Arquitectura y entrenamiento

El modelo es un SigLIP-2 base con parche de 16 y resolución de entrada 224×224, adaptado mediante fine-tuning como clasificador binario de dos clases (artificial frente a human). La cabeza de clasificación sustituye la salida original del backbone y se expone de forma nativa mediante AutoModelForImageClassification, sin código remoto. El preprocesado se realiza con AutoImageProcessor del propio repositorio.

El entrenamiento se apoya en el corpus Tamarillo/ai-image-forensics-bfree-2026 (14.800 imágenes de entrenamiento más 800 de test OOD generadas con Shuttle-3), complementado con srishti-kaushik/COCO-2017, finedet/openimages y OwensLab/CommunityForensics. La model card no detalla el número total de tokens ni la composición exacta por generador, ni si hubo RLHF o DPO (no aplicable en un clasificador). Sí se documenta una calibración de temperatura opcional (T = 1,1049) almacenada en calibration.json, y un endurecimiento específico frente a recompresión de redes sociales (JPEG Q45 a 512 px y WebP Q55), que es la innovación técnica más destacable junto con la paridad FP16/FP32 en ONNX.

## Capacidades

- Clasificación binaria de imágenes en dos etiquetas: artificial (generada por IA) y human (fotografía real).
- Detección de deepfakes y contenido sintético de generadores recientes (flux.2-klein-9b, z-image-turbo, SDXL y otros).
- Robustez frente a recompresión de redes sociales (JPEG y WebP con pérdida agresiva).
- Inferencia en CPU en menos de 100 ms por imagen en FP32 ONNX (98,3 ms), apta para microservicios.
- Ejecución en navegador mediante el tier tiny de la familia (demo WASM), aunque este repositorio concreto es el tier small.
- Integración directa en pipelines de transformers con pipeline("image-classification") y en SDK ONNX (tamarillo-guardrails) con integraciones NeMo y MCP.
- Soporte de calibración de probabilidades mediante temperatura (calibration.json).
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Moderación de contenido en plataformas sociales: el modelo clasifica cada imagen subida en menos de 100 ms de CPU, lo que permite desplegarlo como microservicio delante de la cola de subida y marcar contenido sintético sin añadir latencia perceptible.
- Verificación de imágenes en medios y agencias: integrado en el flujo de publicación, detecta fotos generadas por IA antes de que se publiquen, con un EER de 10,70 % en Synthbuster y 26,17 % bajo recompresión de redes sociales.
- Pasarela de moderación en GPU de alto throughput: al ser un modelo de 92,9 M de parámetros, se puede batchear en A100/H100 para procesar miles de imágenes por segundo en pipelines de moderación a gran escala.
- Detección de deepfakes en verificación de identidad: como filtro previo en procesos KYC, señala imágenes sintéticas antes de pasarlas a modelos forenses más costosos, reduciendo el coste computacional del pipeline.
- Forensia asistida por agentes: el SDK tamarillo-guardrails y las integraciones MCP permiten que un agente multimodal llame al detector como herramienta y combine el resultado con otras señales (metadatos, análisis de frecuencia) en flujos de investigación.
- Protección de propiedad intelectual y derechos de imagen: permite a creadores y marcas rastrear usos no autorizados de su imagen generados por IA en catálogos y marketplaces, clasificando lotes de imágenes por lotes.
- Despliegue en el navegador o en el borde: la variante ONNX FP16 (171,8 MB) con paridad del 100 % permite ejecutar la detección localmente en el cliente o en dispositivos de borde sin enviar imágenes a un servidor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| EER Social-Media Recompressed | 26,17 % |
| EER Synthbuster | 10,70 % |
| 3-Corpus Unique [U3] EER / AUC | 21,66 % / 0,8589 |
| 4-Suite Zero-Touch [Z4] EER / AUC | 22,79 % / 0,8497 |
| 5-Suite Public Mean [5S] EER | 22,65 % |
| EER OpenFake Core | 24,85 % |
| Recall de falsos / FPR de reales en OpenFake Core (argmax 0,50) | 59,3 % / 8,3 % |
| Recall de falsos / FPR de reales en Synthbuster | 62,3 % / 0,0 % |
| Recall de falsos / FPR de reales bajo recompresión (JPEG Q45 + WebP Q55) | 71,2 % / 23,0 % |
| Latencia CPU FP32 ONNX | 98,3 ms |
| Latencia CPU FP16 ONNX | 100,0 ms (paridad de argmax 100 %, Δp máximo 0,00206) |

Comparación con alternativas citadas en la model card: supera a Ateeqq-SigLIP en EER en los tres agregados (U3, Z4, 5S) y a CommunityForensics-ViT con latencia inferior a 100 ms en CPU; mejora a haywoodsloan-195m en Social-Media Recompressed (26,17 % frente a 26,49 %) y en CommFor-Eval (22,10 % frente a 22,50 %). Frente a su versión v1 (ConvNeXtV2-Tiny-384), reduce el EER U3 de 26,22 % a 21,66 % y el EER de OpenFake Core de 36,25 % a 24,85 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16; el modelo completo ocupa 171,8 MB en ONNX FP16 y 343,4 MB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; A100, H100, L4 o RTX 4090 para despliegues por lotes de alto throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU sin GPU.
- Opciones de despliegue: transformers (pipeline de image-classification), ONNX Runtime (FP32/FP16), SDK tamarillo-guardrails, integraciones NeMo y MCP; vLLM, llama.cpp, Ollama y TGI no aplican a un clasificador de visión de este tipo.
- Latencia: 98,3 ms por imagen en CPU FP32 y 100,0 ms en FP16; el throughput en GPU depende del tamaño de lote y no está documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Entrada | EER Social-Recomp | EER Synthbuster | EER U3 / AUC | Latencia CPU FP32 | Licencia |
|---|---|---|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-small | SigLIP-2 base patch16 | 92,9 M | 224×224 | 26,17 % | 10,70 % | 21,66 % / 0,8589 | 98,3 ms | Apache-2.0 |
| Tamarillo/ai-image-forensics-guard-tiny | ViT-small patch16 | 21,8 M | 384×384 | 27,83 % | 11,15 % | 24,70 % / 0,8152 | 89,3 ms | Apache-2.0 |
| Tamarillo/ai-image-forensics-guard-base | SigLIP-2 base patch16 | 93,2 M | 384×384 | 20,29 % | 9,55 % | 19,02 % / 0,8761 | 304,5 ms | Apache-2.0 |
| umm-maybe/AI-image-detector | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 139,5 ms | no disponible |
| Organika/sdxl-detector | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 139,2 ms | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se apoya en generadores y corpus concretos (COCO-2017, OpenImages, CommunityForensics y el corpus propio); el rendimiento puede degradarse ante generadores no representados en el conjunto de entrenamiento.
- Riesgo de falsos positivos: bajo recompresión agresiva de redes sociales, el FPR sobre fotos reales alcanza el 23,0 %, lo que exige umbrales calibrados y revisión humana en producción.
- Probabilidades sin calibrar: las salidas de pipeline() son softmax sin calibrar; la temperatura opcional (T = 1,1049) debe aplicarse explícitamente desde calibration.json.
- Limitación de resolución: la entrada es de 224×224, inferior a la variante base (384×384), lo que reduce la precisión en imágenes con detalles finos.
- Sin capacidades de texto ni multilingües: no procesa lenguaje natural ni tool calling; su uso en agentes requiere orquestación externa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (COCO-2017, OpenImages) para obligaciones de atribución.
- Caveat de producción: el punto de operación por defecto (argmax 0,50) prioriza recall sobre precisión; en dominios sensibles debe ajustarse el umbral con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Dataset del corpus: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de forensia: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK ONNX tamarillo-guardrails: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Tier tiny de la familia: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Tier base de la familia: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo comparable umm-maybe: https://huggingface.co/umm-maybe/AI-image-detector
- Modelo comparable Organika: https://huggingface.co/Organika/sdxl-detector
