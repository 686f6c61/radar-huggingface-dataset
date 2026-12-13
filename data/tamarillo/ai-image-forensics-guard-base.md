# Tamarillo/ai-image-forensics-guard-base

## Resumen

Tamarillo/ai-image-forensics-guard-base es un clasificador de imagenes basado en SigLIP-2 (google/siglip2-base-patch16-384) desarrollado por el usuario Tamarillo, disenado para detectar imagenes generadas por IA y deepfakes en entornos de moderacion y forense digital. Con 93,2 millones de parametros y una entrada de 384x384 pixeles, el modelo se presenta como un reemplazo directo de una linea en pipelines de `image-classification` de Hugging Face respecto a detectores anteriores como `umm-maybe/AI-image-detector` y `Organika/sdxl-detector`, manteniendo el esquema de etiquetas `{0: "artificial", 1: "human"}`.

La propuesta diferencial del modelo es su robustez frente a la recompresion tipica de redes sociales: el autor reporta un EER del 20,29% en el subconjunto de estres `Social-Media Recompressed` (JPEG Q45 a 512 px + WebP Q55) y un EER del 9,55% en `Synthbuster`, con un 0,0% de falsos positivos sobre fotos reales en ese ultimo conjunto. Ademas, se distribuye bajo licencia Apache-2.0, sin necesidad de `trust_remote_code`, y con pesos ONNX en FP32 y FP16 con paridad de argmax del 100%.

El modelo forma parte de una familia de tres tamanos (tiny, small y base) y se publica junto a un corpus abierto de entrenamiento (`Tamarillo/ai-image-forensics-bfree-2026`, 14.800 imagenes de entrenamiento y 800 de test out-of-distribution) y una demo interactiva en el navegador. Su relevancia actual radica en la explosion de generadores de imagen de 2025-2026 (flux.2, z-image-turbo, gpt-image-2) y en la necesidad de filtros de confianza y seguridad desplegables en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP-2 (vision transformer con atencion sigmoide), clasificador de imagenes (`AutoModelForImageClassification`) |
| Parametros totales | 93.177.602 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 384x384 px) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 publicados; cuantizacion adicional no documentada |
| Idiomas soportados | no disponible (clasificacion de imagen, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |
| Modelo base | google/siglip2-base-patch16-384 |
| Resolucion de entrada | 384x384 px |
| Etiquetas de salida | `{0: "artificial", 1: "human"}` |
| Tamano del repositorio | 1,6 GB |
| Descargas (Hugging Face) | 201 |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone SigLIP-2 base con parches de 16x16 y resolucion de 384x384, sobre el que se anade una cabeza de clasificacion binaria. La eleccion de SigLIP-2 frente a ViT clasico se justifica por su funcion de perdida sigmoide, que el autor explota para el ajuste fino en deteccion forense. El modelo es compatible de forma nativa con `transformers>=4.49.0` y no requiere codigo remoto, lo que simplifica su auditoria y despliegue.

El entrenamiento combina cuatro fuentes de datos declaradas en la model card: el corpus propio `Tamarillo/ai-image-forensics-bfree-2026` (14.800 imagenes de entrenamiento y 800 de test cross-generator con Shuttle-3), `srishti-kaushik/COCO-2017`, `finedet/openimages` y `OwensLab/CommunityForensics`. El autor no detalla el numero total de tokens ni la composicion exacta por generador, pero si reporta una mejora sustancial respecto a la version v1 en generadores no vistos de 2026 (flux.2-klein-9b, z-image-turbo, gpt-image-2), lo que sugiere un enfasis deliberado en generalizacion out-of-distribution. Se incluye un factor de calibracion de temperatura T=1,3168 almacenado en `calibration.json` para convertir las probabilidades softmax sin calibrar en probabilidades calibradas.

## Capacidades

- Clasificacion binaria de imagen: distingue entre imagen "artificial" (generada por IA) e imagen "human" (fotografia real), con salida softmax de dos clases.
- Deteccion de deepfakes y de imagenes sinteticas de generadores recientes (flux.2, z-image-turbo, gpt-image-2, Shuttle-3), segun los resultados reportados por el autor.
- Robustez frente a recompresion de redes sociales: entrenado y evaluado con estres de JPEG Q45 a 512 px y WebP Q55.
- Integracion directa en pipelines `image-classification` de Hugging Face como reemplazo de una linea de detectores previos, sin `trust_remote_code`.
- Exportacion ONNX FP32 y FP16 con paridad de argmax del 100% (delta maximo de probabilidad de 0,00151), apta para inferencia en CPU y en navegador via WASM.
- Calibracion de probabilidades opcional mediante temperatura (T=1,3168).
- No soporta tool calling, agentes, razonamiento multi-paso, vision mas alla de clasificacion, audio ni generacion de texto: es exclusivamente un clasificador de imagen.

## Casos de uso

- Moderacion de contenido en plataformas sociales: el modelo puede filtrar imagenes subidas por usuarios para marcar posibles generaciones sinteticas antes de publicacion, gracias a su robustez especifica frente a la recompresion JPEG/WebP que aplican estas plataformas.
- Verificacion periodistica y fact-checking: un redactor puede pasar una imagen sospechosa por el pipeline y obtener una probabilidad calibrada de que sea artificial, con la ventaja de que el modelo corre en CPU en unos 304 ms por imagen.
- Pasarelas de confianza y seguridad (trust-and-safety gateways) en GPU: el modelo puede desplegarse como etapa de filtrado previo en pipelines SOC o de revision forense, descartando imagenes reales antes de un analisis mas costoso.
- Deteccion de deepfakes en imagenes de perfil: integrado en flujos de alta de usuario o de KYC para senalar avatares generados por IA.
- Analisis forense de evidencia digital: como primer filtro en un flujo de revision de imagenes adjuntas a denuncias o investigaciones, con la salvedad de que el EER del 19-20% exige revision humana posterior.
- Demo interactiva en navegador: la variante tiny de la familia corre en WASM 100% local, lo que permite ofrecer una herramienta de verificacion sin enviar imagenes a un servidor.
- Filtrado de datasets de entrenamiento: detectar y eliminar imagenes sinteticas de corpus recolectados de la web antes de usarlos para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (EER = equal error rate; menor es mejor; AUC mayor es mejor):

| Conjunto de evaluacion | EER | AUC | Notas |
|---|---|---|---|
| Social-Media Recompressed | 20,29% | 0,876 | Estres JPEG Q45 512 px + WebP Q55 |
| Synthbuster | 9,55% | 0,973 | 0,0% FPR sobre fotos reales |
| 3-Corpus Unique [U3] | 19,02% | 0,8761 | Media de OpenFake Core, OpenFake Reddit y Synthbuster |
| 4-Suite Zero-Touch [Z4] | 19,34% | 0,8760 | Incluye subconjunto de recompresion social |
| OpenFake Core | 21,00% | 0,853 | Mejora desde 25,55% EER / 0,805 AUC en v1 |

Punto de operacion por defecto (argmax 0,50):

| Conjunto | Recall de falsos | FPR sobre reales |
|---|---|---|
| OpenFake Core (limpio) | 46,3% | 3,6% |
| Synthbuster | 61,8% | 0,0% |
| Social-Media Recompressed | 73,6% | 14,7% |

Comparativa de la familia v2 segun el autor:

| Modelo | Backbone | Parametros | Entrada | EER social | EER Synthbuster | [U3] EER / AUC | [Z4] EER / AUC | ONNX FP32 CPU |
|---|---|---|---|---|---|---|---|---|
| guard-tiny | vit-small-patch16-224 | 21,8M | 384x384 | 27,83% | 11,15% | 24,70% / 0,8152 | 25,49% / 0,8078 | 89,3 ms |
| guard-small | siglip2-base-patch16-224 | 92,9M | 224x224 | 26,17% | 10,70% | 21,66% / 0,8589 | 22,79% / 0,8497 | 98,3 ms |
| guard-base (este) | siglip2-base-patch16-384 | 93,2M | 384x384 | 20,29% | 9,55% | 19,02% / 0,8761 | 19,34% / 0,8760 | 304,5 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (93,2M parametros) y en torno a 0,5 GB en FP16; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para lotes grandes, una RTX 4090 o A100 ofrece mayor throughput; para inferencia unitaria, una GPU integrada es suficiente.
- Cabe en GPU de consumo: si, en toda la gama actual, e incluso en CPU (304,5 ms por imagen en FP32 ONNX segun el autor).
- Opciones de despliegue: `transformers` (pipeline nativo), ONNX Runtime (FP32 y FP16 publicados), despliegue en navegador via WASM (variante tiny de la familia), integracion via el SDK `tamarillo-guardrails` (ONNX) con conectores NeMo y MCP.
- Latencia y throughput: 304,5 ms por imagen en CPU con ONNX FP32; el tamano reducido permite procesar lotes grandes en GPU, aunque el autor no publica cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | EER Synthbuster | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base | 93,2M | 384x384 | 9,55% | Apache-2.0 | ONNX FP32/FP16, sin codigo remoto |
| haywoodsloan-195m (citado por el autor) | 195,2M | no disponible | no disponible | no disponible | Solo GPU, sin ONNX; lidera [U3] con 17,92% EER / 0,9012 AUC |
| umm-maybe/AI-image-detector | no disponible | no disponible | no disponible | no disponible | Reemplazable directamente; mismo esquema de etiquetas |
| Organika/sdxl-detector | no disponible | no disponible | no disponible | no disponible | Reemplazable directamente; mismo esquema de etiquetas |

El autor situa a `haywoodsloan-195m` como referencia de mayor precision en [U3] (17,92% EER frente a 19,02%), a costa de duplicar parametros, carecer de exportacion ONNX y requerir GPU. No se dispone de datos publicos de los otros dos detectores en la informacion proporcionada.

## Limitaciones y advertencias

- El EER global ronda el 19-20%, lo que implica que aproximadamente una de cada cinco imagenes se clasifica de forma erronea en el punto de equilibrio; no es un detector de precision forense definitiva y exige revision humana.
- El FPR sobre fotos reales en el subconjunto de recompresion social alcanza el 14,7%, lo que puede generar falsos positivos en moderacion automatica si se usa el umbral por defecto.
- El recall de imagenes artificiales en OpenFake Core es solo del 46,3% al umbral 0,50, por lo que muchas imagenes sinteticas pasarian sin marcar.
- Las probabilidades softmax no estan calibradas por defecto; el autor recomienda aplicar la temperatura T=1,3168 de `calibration.json` para umbrales ajustados.
- El rendimiento frente a generadores futuros no esta garantizado; los resultados se miden sobre generadores de 2026 y pueden degradarse con modelos posteriores.
- No procesa texto ni audio, y no soporta razonamiento ni tool calling; su unico uso es la clasificacion binaria de imagen.
- La model card no detalla sesgos demograficos, geograficos o de contenido del corpus de entrenamiento, por lo que no puede evaluarse su equidad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre decisiones automatizadas tomadas a partir de sus salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite forense multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX e integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Variante tiny: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Variante small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-384
- Dataset COCO-2017: https://huggingface.co/datasets/srishti-kaushik/COCO-2017
- Dataset Open Images: https://huggingface.co/datasets/finedet/openimages
- Dataset CommunityForensics: https://huggingface.co/datasets/OwensLab/CommunityForensics
