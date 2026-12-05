# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

Tamarillo/ai-image-forensics-guard-tiny es un clasificador de imagenes de 22,1 millones de parametros disenado para detectar imagenes generadas por IA y deepfakes. Lo desarrolla el usuario independiente Tamarillo y se construye sobre el backbone facebook/dinov2-small, afinado para la tarea de forensia de imagenes (image forensics) con enfasis en robustez frente a la recompresion tipica de redes sociales. Se publica bajo licencia Apache-2.0 y con la etiqueta pipeline image-classification, por lo que es un reemplazo directo de una linea para detectores como umm-maybe/AI-image-detector y Organika/sdxl-detector, manteniendo el esquema de etiquetas id2label = {0: "artificial", 1: "human"}.

La relevancia del modelo esta en su perfil de coste: es la variante "tiny" de una familia de tres tamanos (tiny, small, base) y esta optimizada para inferencia en CPU de borde y en navegador mediante Transformers.js y ONNX. Segun la model card, alcanza 74,2 ms por imagen en CPU FP32 y se distribuye en un ONNX FP16 de 44,4 MB, lo que lo situa como la opcion mas rapida evaluada por el autor y permite ejecutar la deteccion de forma totalmente local en el cliente.

El modelo acepta entradas de 224x224 pixeles, no requiere trust_remote_code y esta pensado para integrarse en pipelines de transformers >= 4.40. Su punto debil declarado es la precision: el autor reconoce que las variantes small y base (basadas en SigLIP-2) obtienen EER sustancialmente menores, por lo que tiny debe elegirse cuando la latencia o el tamano de descarga en navegador sean prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small) para clasificacion de imagenes |
| Parametros totales | 22.058.114 (22,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 224x224 px) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); no se detallan otras en la informacion disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y ONNX (FP16 44,4 MB / FP32 88,5 MB) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer derivado de facebook/dinov2-small, reentrenado como clasificador binario de dos clases ("artificial" / "human") con la cabeza de clasificacion nativa de AutoModelForImageClassification. La entrada es de 224x224 pixeles y la salida es un vector de dos logits; no emplea codigo remoto personalizado (zero trust_remote_code). La model card indica que la inferencia usa softmax sin calibrar por defecto, con una temperatura opcional T = 1.0810 almacenada en calibration.json para quien quiera probabilidades calibradas.

El entrenamiento se apoya en un corpus propio, Tamarillo/ai-image-forensics-bfree-2026 (14.800 imagenes de entrenamiento mas 800 de test OOD cross-generator "Shuttle-3"), y en datasets publicos: srishti-kaushik/COCO-2017, finedet/openimages y OwensLab/CommunityForensics. La model card destaca un endurecimiento especifico frente a la recompresion de redes sociales (por ejemplo, JPEG Q45 a 512 px y WebP Q55), lo que explica que se evaluen variantes "Social-Recompressed". No se detalla en la informacion disponible el numero total de tokens ni si hubo RLHF/DPO, algo que no aplica a un clasificador de vision.

## Capacidades

- Clasificacion binaria de imagenes: distingue entre imagen artificial (generada por IA) y humana (fotografia real).
- Deteccion de deepfakes e imagenes sinteticas en pipelines de image-classification de Hugging Face.
- Robustez declarada frente a recompresion social (JPEG/WebP de baja calidad) y frente a generadores no vistos en entrenamiento (evaluacion OOD cross-generator).
- Inferencia en CPU de borde y en navegador: compatible con Transformers.js y ONNX, con paridad de argmax del 100% entre FP32 y FP16 (delta maximo de probabilidad 0,00249).
- Sustitucion directa de detectores existentes con el mismo esquema de etiquetas, sin cambios de codigo.
- Calibracion opcional de probabilidades mediante temperatura (T = 1.0810).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar imagenes subidas por usuarios para marcar posibles sinteticas antes de revision humana, aprovechando los 74,2 ms por imagen en CPU que permiten procesar lotes grandes sin GPU.
- Verificacion en el navegador: integrar el ONNX FP16 de 44,4 MB en una web con Transformers.js para avisar al usuario de que una imagen es probablemente generada por IA, sin enviar la imagen a un servidor.
- Sidecar de borde en dispositivos: desplegar el modelo en CPU de bajo consumo (por ejemplo, en un servicio local o en un dispositivo IoT) para filtrar imagenes antes de reenviarlas a un sistema central.
- Deteccion en redes sociales: usar la variante endurecida frente a recompresion para analizar imagenes descargadas de plataformas que aplican JPEG/WebP agresivo, escenario en el que el autor reporta EER del 37,12%.
- Triaje en redaccion y fact-checking: preclasificar imagenes recibidas por un equipo de verificacion para priorizar las que requieren analisis forense manual.
- Pipeline de preprocesado en datasets: etiquetar automaticamente grandes colecciones de imagenes para separar fotografia real de sintetica antes de usarlas en entrenamiento o evaluacion.
- Sustitucion de detectores en produccion: reemplazar umm-maybe/AI-image-detector u Organika/sdxl-detector por este modelo manteniendo el mismo id2label y reduciendo el coste de inferencia.

## Benchmarks y rendimiento

Datos publicados en la model card (EER, menor es mejor; AUC, mayor es mejor):

| Metrica | tiny v2 | tiny v1 | small v2 | base v2 |
|---|---|---|---|---|
| Social-Recomp EER | 37,12% | no disponible | 26,17% | 20,29% |
| Synthbuster EER | 14,40% | 18,05% | 10,70% | 9,55% |
| OpenFake Reddit EER | 28,88% | 30,69% | no disponible | no disponible |
| CommFor-Eval EER | 26,70% | 29,30% | no disponible | no disponible |
| 3-Corpus Unique [U3] EER / AUC | 27,53% / 0,7854 | 28,26% / 0,7871 | 21,66% / 0,8589 | 19,02% / 0,8761 |
| 4-Suite Zero-Touch [Z4] EER / AUC | 29,92% / 0,7571 | 30,79% / 0,7612 | 22,79% / 0,8497 | 19,34% / 0,8760 |
| 5-Suite Public Mean [5S] EER / AUC | 29,28% / 0,7689 | 30,49% / 0,7655 | no disponible | no disponible |
| Latencia CPU FP32 ONNX | 74,2 ms | no disponible | 98,3 ms | 304,5 ms |
| Tamano ONNX FP16 | 44,4 MB | no disponible | 171,8 MB | 172,4 MB |

Puntos de operacion a umbral 0,50 (argmax) reportados por el autor: 43,9% de recall de falsos y 20,2% de FPR sobre fotos reales en OpenFake Core; 59,4% de recall de falsos y 2,0% de FPR en Synthbuster; 59,5% de recall de falsos y 33,9% de FPR en recompresion social agresiva. Comparativas de latencia: 1,88x mas rapido que umm-maybe/AI-image-detector (139,5 ms, 353,7 MB), y mas rapido que CommunityForensics-ViT (91,7 ms) y Ateeqq (99,2 ms). No se publican resultados de MMLU, HumanEval ni GSM8K por no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cabe en CPU. En FP32, los pesos ocupan aproximadamente 88,5 MB; en FP16, 44,4 MB.
- GPU recomendadas: cualquiera con soporte CUDA es suficiente; el modelo esta pensado para CPU. En GPU, cualquier tarjeta consumer moderna (RTX 4090, RTX 3060, etc.) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, aunque su ventaja esta en CPU.
- Despliegue: transformers >= 4.40 (pipeline image-classification), ONNX Runtime, Transformers.js para navegador, y cualquier servidor compatible con modelos de Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision.
- Latencia y throughput: 74,2 ms por imagen en CPU FP32 ONNX; 44,4 MB de descarga en navegador con FP16 y paridad de argmax del 100% respecto a FP32.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Entrada | EER [Z4] | Latencia CPU | Licencia |
|---|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny (este) | DINOv2-small | 22,1 M | 224x224 | 29,92% | 74,2 ms | Apache-2.0 |
| Tamarillo/ai-image-forensics-guard-small | SigLIP-2 base 224 | 92,9 M | 224x224 | 22,79% | 98,3 ms | Apache-2.0 |
| Tamarillo/ai-image-forensics-guard-base | SigLIP-2 base 384 | 93,2 M | 384x384 | 19,34% | 304,5 ms | Apache-2.0 |
| umm-maybe/AI-image-detector | no disponible | no disponible | no disponible | no disponible | 139,5 ms | no disponible |
| Organika/sdxl-detector | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la propia familia del autor y a los detectores que la model card cita como alternativas de sustitucion; no se dispone de datos de EER de umm-maybe/AI-image-detector ni de Organika/sdxl-detector en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada: el propio autor reconoce que las variantes small y base obtienen EER sustancialmente menores (22,79% y 19,34% frente a 29,92% en [Z4]); tiny solo debe elegirse por latencia o tamano.
- En imagenes limpias de OpenFake Core, la version v1 supera a v2 (36,05% frente a 39,30% de EER), por lo que la mejora de v2 no es uniforme.
- Falsos positivos elevados en fotos reales bajo recompresion social agresiva: 33,9% de FPR a umbral 0,50.
- Probabilidades sin calibrar por defecto; para uso en produccion conviene aplicar la temperatura T = 1.0810 o calibrar con datos propios.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datasets publicos (COCO, OpenImages, CommunityForensics) puede heredar sesgos de composicion y de generadores representados.
- Riesgo de alucinacion: no aplica como tal, pero si existe riesgo de clasificacion erronea en generadores no vistos o en imagenes muy editadas.
- Limitaciones de idioma: no aplica; es un modelo de vision sin capacidades linguisticas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos a los evaluados.
- Caveat de produccion: el umbral 0,50 no es adecuado para todos los casos; debe ajustarse segun el coste relativo de falsos positivos y falsos negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Dataset companero: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Variante small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Variante base: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Detector sustituible umm-maybe: https://huggingface.co/umm-maybe/AI-image-detector
- Detector sustituible Organika: https://huggingface.co/Organika/sdxl-detector
- Dataset COCO-2017: https://huggingface.co/datasets/srishti-kaushik/COCO-2017
- Dataset OpenImages: https://huggingface.co/datasets/finedet/openimages
- Dataset CommunityForensics: https://huggingface.co/datasets/OwensLab/CommunityForensics
