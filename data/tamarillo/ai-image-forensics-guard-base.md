# Tamarillo/ai-image-forensics-guard-base

## Resumen

Tamarillo/ai-image-forensics-guard-base es un clasificador de imagenes binario disenado para detectar imagenes generadas por IA (forense visual y deepfake detection). Lo desarrolla el usuario Tamarillo y se construye mediante fine-tuning supervisado sobre el backbone SigLIP-2 de Google (google/siglip2-base-patch16-384), un transformer de vision con atencion tipo ViT y patch size 16 a resolucion de entrada 384x384. El modelo resuelve el problema de distinguir contenido sintetico de fotografias reales en entornos de moderacion y trust-and-safety, y su relevancia actual radica en que se presenta como sustituto directo de una linea (drop-in replacement) de detectores populares como umm-maybe/AI-image-detector y Organika/sdxl-detector, manteniendo el esquema de etiquetas id2label = {0: "artificial", 1: "human"}.

Con 93,2 millones de parametros y licencia Apache-2.0, el modelo esta endurecido frente a recomprimir en redes sociales (recompresion JPEG/WebP agresiva), un escenario donde muchos detectores pierden rendimiento. Se distribuye en formato nativo de transformers (safetensors) y ademas en ONNX FP32 y FP16 con paridad de argmax del 100%, lo que facilita su despliegue en CPU y en gateways de inferencia sin dependencia de codigo remoto (zero trust_remote_code). Es la variante "base" de una familia de tres tamanos (tiny, small, base) y esta pensada para pipelines de revision forense y clasificacion de imagenes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision (ViT) SigLIP-2, patch size 16, resolucion 384x384 |
| Parametros totales | 93.177.602 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 publicados; cuantizacion adicional no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-384, un codificador de vision SigLIP-2 basado en transformer con atencion global sobre parches de 16x16 pixeles a 384x384 de resolucion, y anade una cabeza de clasificacion de imagen con dos clases (artificial / human). No emplea generacion autoregresiva ni contexto textual: es un clasificador puro de imagen a etiqueta. La model card indica que el fine-tuning se realizo sobre el corpus Tamarillo/ai-image-forensics-bfree-2026 (14.800 imagenes de entrenamiento y 800 de test OOD cross-generator del generador Shuttle-3), complementado con srishti-kaushik/COCO-2017, finedet/openimages y OwensLab/CommunityForensics. No se detalla en la informacion disponible el numero total de tokens ni si hubo RLHF/DPO, algo que no aplica a un clasificador de este tipo.

La innovacion tecnica destacable es el endurecimiento frente a recompresion de redes sociales (subset Social-Media Recompressed con JPEG Q45 a 512 px y WebP Q55) y la publicacion de calibracion de temperatura (T = 1.3168) en calibration.json para convertir logits en probabilidades calibradas. Ademas se ofrecen pesos ONNX FP32 (344,6 MB) y FP16 (172,4 MB) con paridad de argmax del 100% y delta maximo de probabilidad de 0,00151, lo que permite desplegar en CPU (304,5 ms por imagen en FP32) sin GPU.

## Capacidades

- Clasificacion binaria de imagen: distingue entre imagen artificial (generada por IA) e imagen humana (fotografia real).
- Deteccion de deepfakes y de imagenes sinteticas de generadores recientes (flux.2-klein-9b, z-image-turbo, gpt-image-2, entre otros citados en la model card).
- Robustez frente a recompresion de redes sociales (JPEG/WebP con perdida).
- Inferencia nativa con transformers (AutoModelForImageClassification) y con ONNX Runtime, sin trust_remote_code.
- Sustituto directo de detectores existentes con el mismo esquema de etiquetas (id2label = {0: "artificial", 1: "human"}).
- Soporte de calibracion de probabilidades mediante temperatura almacenada en calibration.json.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio o texto: no disponibles (no es un modelo generativo ni multimodal de lenguaje).

## Casos de uso

- Moderacion de contenido en redes sociales: clasificar imagenes subidas por usuarios para marcar contenido sintetico antes de su publicacion, aprovechando el endurecimiento frente a recompresion JPEG/WebP que sufren las imagenes al circular por plataformas.
- Revision forense en equipos de trust-and-safety: priorizar casos sospechosos en colas de revision humana, usando la salida calibrada (P(artificial) >= 0,50) como umbral operativo ajustable segun la tasa de falsos positivos tolerada.
- Verificacion periodistica y fact-checking: comprobar si una imagen viral es sintetica antes de publicarla, con un modelo ligero que cabe en CPU y puede ejecutarse en el portatil del redactor.
- Pasarela de confianza en pipelines de generacion de imagen: integrar el detector como filtro previo o posterior en un flujo de sintesis para auditar salidas de modelos generativos (flux.2-klein-9b, z-image-turbo, gpt-image-2).
- Deteccion de deepfakes en aplicaciones de identidad: senalar imagenes de perfil o documentos potencialmente generados por IA en procesos de onboarding, usando el modelo como primera capa de cribado.
- Despliegue en el navegador o en el borde: la variante tiny de la familia (43,9 MB FP16 ONNX) permite ejecucion WASM en el navegador; la variante base puede desplegarse en servidores CPU con ONNX Runtime (304,5 ms por imagen en FP32) para clasificacion a gran escala sin GPU.
- Auditoria de datasets: etiquetar automaticamente grandes colecciones de imagenes para separar muestras reales de sinteticas antes de entrenar otros modelos.

## Benchmarks y rendimiento

Los datos publicados en la model card (familia v2) son los siguientes. EER = equal error rate (menor es mejor); AUC mayor es mejor.

| Metrica | guard-base (este modelo) | guard-small | guard-tiny | haywoodsloan-195m |
|---|---|---|---|---|
| Parametros | 93,2M | 92,9M | 21,8M | 195,2M |
| Resolucion de entrada | 384x384 | 224x224 | 384x384 | no disponible |
| Social-Recomp EER | 20,29% | 26,17% | 27,83% | no disponible |
| Synthbuster EER | 9,55% | 10,70% | 11,15% | no disponible |
| 3-Corpus Unique [U3] EER / AUC | 19,02% / 0,8761 | 21,66% / 0,8589 | 24,70% / 0,8152 | 17,92% / 0,9012 |
| 4-Suite Zero-Touch [Z4] EER / AUC | 19,34% / 0,8760 | 22,79% / 0,8497 | 25,49% / 0,8078 | no disponible (AUC 0,8815) |
| 5-Suite Public Mean EER / AUC | 19,61% / 0,8786 | no disponible | no disponible | no disponible |
| Latencia CPU FP32 ONNX | 304,5 ms | 98,3 ms | 89,3 ms | no disponible |
| ONNX publicado | 172,4 MB FP16 / 344,6 MB FP32 | 171,8 MB / 343,4 MB | 43,9 MB / 87,5 MB | no (solo GPU) |

Puntos operativos citados en la model card: en OpenFake Core, 46,3% de recall de falsos con 3,6% de FPR sobre fotos reales; en Synthbuster, 61,8% de recall de falsos con 0,0% de FPR; bajo estres Social-Media Recompressed, 73,6% de recall de falsos con 14,7% de FPR. El modelo base mejora a la v1 en OpenFake Core (EER 25,55% -> 21,00%; AUC 0,805 -> 0,853) y en 3-Corpus Unique (20,62% -> 19,02%). No se han publicado resultados de benchmarks genericos tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 93,2M de parametros, en FP32 ocupa aproximadamente 0,37 GB de pesos; en FP16, unos 0,19 GB. La VRAM total depende del tamano de lote y del backend, pero es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM; tambien en CPU.
- Opciones de despliegue: transformers (pipeline image-classification), ONNX Runtime (FP32 y FP16), y despliegue en navegador mediante la demo WASM de la variante tiny. vLLM, llama.cpp, Ollama y TGI no aplican (no es un modelo generativo de lenguaje).
- Latencia y throughput: 304,5 ms por imagen en CPU con ONNX FP32 (guard-base); las variantes small y tiny bajan a 98,3 ms y 89,3 ms respectivamente. Throughput en GPU no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | EER Social-Recomp | EER Synthbuster | Licencia | Formato |
|---|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base | 93,2M | 384x384 | 20,29% | 9,55% | apache-2.0 | safetensors + ONNX FP32/FP16 |
| Tamarillo/ai-image-forensics-guard-small | 92,9M | 224x224 | 26,17% | 10,70% | apache-2.0 | safetensors + ONNX |
| Tamarillo/ai-image-forensics-guard-tiny | 21,8M | 384x384 | 27,83% | 11,15% | apache-2.0 | safetensors + ONNX FP16/FP32 |
| haywoodsloan-195m | 195,2M | no disponible | no disponible | no disponible | no disponible | solo GPU, sin ONNX |

Frente a umm-maybe/AI-image-detector y Organika/sdxl-detector, la model card afirma que guard-base es un sustituto directo compatible con el mismo esquema de etiquetas, pero no se aportan metricas comparativas directas con esos dos detectores en la informacion disponible. La comparativa de rendimiento con haywoodsloan-195m muestra que este ultimo obtiene mejor EER en 3-Corpus Unique (17,92% frente a 19,02%) y mejor AUC en 4-Suite Zero-Touch (0,8815 frente a 0,8760), pero guard-base es 2,1 veces mas pequeno y ofrece ONNX para CPU.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al entrenarse con generadores concretos puede tener sesgo hacia familias de generadores sobrerrepresentadas en el corpus.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero existe riesgo de falsos positivos (clasificar fotos reales como artificiales) y falsos negativos (no detectar imagenes sinteticas), con tasas variables segun el escenario (3,6% de FPR en OpenFake Core, 14,7% bajo estres de recompresion).
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo solo procesa imagenes y no tiene capacidades multilingues.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (COCO-2017, OpenImages, CommunityForensics) por si imponen condiciones adicionales.
- Advertencias para produccion: las probabilidades de pipeline() no estan calibradas; para umbrales operativos se recomienda aplicar la temperatura T = 1.3168 de calibration.json. El rendimiento cae bajo recompresion agresiva, por lo que el umbral de decision debe ajustarse al canal de distribucion. La deteccion es probabilistica y no debe usarse como unica prueba en contextos forenses o legales.
- El modelo no es generativo ni multimodal de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-384
- Variante tiny: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Variante small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Demo interactiva en navegador (WASM): https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Dataset companero: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset COCO-2017: https://huggingface.co/datasets/srishti-kaushik/COCO-2017
- Dataset OpenImages: https://huggingface.co/datasets/finedet/openimages
- Dataset CommunityForensics: https://huggingface.co/datasets/OwensLab/CommunityForensics
