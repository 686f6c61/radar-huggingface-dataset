# Tamarillo/ai-image-forensics-guard-base

## Resumen

`Tamarillo/ai-image-forensics-guard-base` es un clasificador de imagenes de proposito especifico para forense digital: distingue imagenes generadas por IA (sinteticas) de imagenes autenticas. Lo desarrolla el usuario Tamarillo y se publica bajo licencia Apache-2.0, con un modelo base SigLIP2-Large de Google (`google/siglip2-large-patch16-384`) adaptado mediante ajuste fino y una tecnica que el autor etiqueta como `effort-svd`.

El modelo tiene 316.285.954 parametros, procesa imagenes a 384 px y se distribuye tanto en safetensors (compatible con `transformers`, pipeline `image-classification`) como en ONNX en FP16 (607,9 MB) para inferencia sin PyTorch. Su relevancia actual radica en el escenario de deteccion zero-shot fuera de dominio: el autor declara un EER medio del 18,19 % y un ROC-AUC medio de 0,88991 en un conjunto externo de cuatro suites (OpenFake Core, OpenFake Reddit, Synthbuster y Social-Recompressed), y un EER del 11,65 % en CommFor-Eval retenido con mas de 86 generadores.

Frente a detectores mas pequenos de la misma familia, esta variante `base` prioriza precision sobre latencia (la variante `small` se anuncia con 97 ms en CPU), por lo que esta pensada para despliegue en servidor o GPU en lugar de navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer SigLIP2 (SigLIP2-Large, patch 16, 384 px) con cabecera de clasificacion de imagenes |
| Parametros totales | 316.285.954 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no maneja contexto textual) |
| Tipos de cuantizacion | FP16 (ONNX publicado); FP32 en safetensors/PyTorch |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes, sin salida textual multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16) |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-large-patch16-384`, un vision transformer de tipo SigLIP2 con parches de 16x16 y resolucion de entrada de 384 px. La cabecera original se sustituye por una cabeza de clasificacion binaria (etiquetas `artificial` y `human`) que devuelve logits convertibles en probabilidades. El autor menciona una tecnica denominada `effort-svd` en las etiquetas del repositorio, aunque la model card disponible no detalla su formulacion ni en que capas se aplica.

Los datos de entrenamiento citados en los metadatos son cuatro conjuntos: `Tamarillo/ai-image-forensics-bfree-2026`, `Tamarillo/dit-image-forensics-2026`, `OwensLab/CommunityForensics` y `finedet/openimages`. No se especifica en la informacion disponible el numero total de imagenes, la composicion exacta por generador ni si se empleo RLHF, DPO u otra etapa de alineacion (en un clasificador de imagenes esta ultima no seria aplicable en sentido estricto).

Un detalle operativo relevante es la calibracion de temperatura: el repositorio incluye un `calibration.json` con `T=0.5189` para escalar los logits en inferencia ONNX. El autor declara paridad del 100,0 % entre la ruta ONNX FP16 y la ruta PyTorch.

## Capacidades

- Clasificacion binaria de imagenes: salida `artificial` frente a `human` con probabilidad asociada.
- Deteccion de imagenes generadas por IA y deepfakes en regimen zero-shot sobre dominios no vistos.
- Deteccion robusta en imagenes recomprimidas para redes sociales (suite Social-Recompressed evaluada).
- Inferencia sin PyTorch mediante ONNX Runtime (FP16, 607,9 MB), con SDK Python `tamarillo-guardrails`.
- Integracion directa con el pipeline `image-classification` de `transformers` (una linea de codigo).
- Calibracion de probabilidades mediante escalado de temperatura configurable.
- Ejecucion en CPU y GPU; el autor recomienda GPU para QPS alto.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision multimodal generativa ni audio: es un clasificador de una sola pasada.

## Casos de uso

- Moderacion de contenido en plataformas sociales: puntuar automaticamente imagenes subidas por usuarios para marcar posibles sinteticas antes de revision humana, aprovechando el EER declarado del 20,73 % en imagenes recomprimidas socialmente, que es el regimen real de estas plataformas.
- Verificacion periodistica y fact-checking: prefiltrar lotes de imagenes recibidas por una redaccion y priorizar para verificacion manual aquellas con probabilidad `artificial` alta, escalando el umbral segun el coste de falso positivo del medio.
- Deteccion de fraude en KYC y onboarding: como senal auxiliar en pipelines de verificacion de identidad, marcando imagenes de documento o selfies potencialmente generadas o manipuladas antes de pasar a revision.
- Auditoria de datasets de entrenamiento: detectar imagenes sinteticas contaminantes en corpus recopilados de la web antes de usarlos en el entrenamiento de otros modelos.
- Investigacion academica en forense de imagenes: usar el modelo como linea base reproducible (licencia Apache-2.0, pesos abiertos, ONNX) para comparar con nuevos metodos de deteccion.
- Pipelines de seguridad de contenido en produccion: integrar el ONNX FP16 via ONNX Runtime en un servicio sin dependencia de PyTorch, con despliegue en contenedor ligero y escalado horizontal en CPU o GPU.
- Triaje en herramientas de analisis forense de evidencia digital: preclasificar grandes archivos de imagenes incautadas o aportadas y reducir el volumen que debe inspeccionar un perito.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el `model-index` (no verificados por terceros, campo `verified: false`):

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 18,185 % |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,88991 |
| OOD OpenFake Core | EER | 22,4 % |
| OOD OpenFake Reddit | EER | 21,562 % |
| OOD Synthbuster | EER | 8,05 % |
| OOD Social-Recompressed | EER | 20,729 % |
| Held-Out CommFor-Eval (86+ generadores) | EER | 11,65 % |

El autor reclama el primer puesto en EER medio 4Z (18,19 %) dentro de su familia de modelos. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6-1,2 GB para los pesos (el repo ONNX FP16 pesa 607,9 MB) mas overhead de activaciones y runtime; el repositorio completo ocupa 4,7 GB por incluir tambien pesos en safetensors.
- Cabe con holgura en GPU de consumo: cualquier RTX con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, RTX 4090) ejecuta inferencia sin problema.
- GPU recomendadas para produccion: T4, L4, A10, A100 o H100 segun el QPS objetivo; el autor recomienda GPU para throughput alto.
- Ejecucion en CPU viable mediante ONNX Runtime; el autor cita 97 ms para la variante `small`, no para esta `base`.
- Opciones de despliegue: `transformers` (pipeline `image-classification`, `transformers>=4.49.0`), ONNX Runtime (`onnx/model_fp16.onnx`), SDK `tamarillo-guardrails[onnx,vision]`, y despliegue en Hugging Face Inference Endpoints (metadato `endpoints_compatible`). No se menciona soporte de llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput de esta variante `base`: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto / entrada | 4Z OOD EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base (este) | 316,3 M | 384 px | Imagen | 18,19 % | Apache-2.0 | Hugging Face, ONNX, SDK |
| Tamarillo/ai-image-forensics-guard-small | No disponible | No disponible | Imagen | 18,69 % | Apache-2.0 (misma familia) | Hugging Face |
| Tamarillo/ai-image-forensics-guard-tiny | No disponible | No disponible | Imagen | No disponible (demo cliente) | Apache-2.0 (misma familia) | Hugging Face, Space demo |
| Versiones v2 de la familia guard | 93,2 M | No disponible | Imagen | 19,34 % | Apache-2.0 | Hugging Face (revision fijada) |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada; la comparacion se limita a las variantes de la propia familia, donde se observa la mejora en EER al pasa de la v2 de 93,2 M (19,34 %) a la v3 `base` de 316,3 M (18,19 %).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como `verified: false`; no hay evaluacion independiente.
- EER elevados en dominios concretos: OpenFake Core (22,4 %), OpenFake Reddit (21,56 %) y Social-Recompressed (20,73 %) indican que el modelo falla aproximadamente en una de cada cuatro-cinco decisiones binarias en esos entornos, lo que exige umbrales cuidadosos en produccion.
- Al ser un clasificador de vision, no puede explicar sus decisiones de forma textual; la interpretabilidad se limita a la probabilidad de salida.
- La calibracion de probabilidades depende del escalado de temperatura (`T=0.5189`); usarlo sin aplicar el escalado produce confianzas mal calibradas.
- Es vulnerable a ataques adversariales y a tecnicas de evasion especificas para detectores (compresion agresiva, reencuadre, recaptura), no documentadas en la informacion disponible.
- No se documentan sesgos por demografia, generador o estilo fotografico; la evaluacion OOD sugiere variabilidad alta entre generadores.
- El repositorio no declara rendimiento sobre imagenes de alta resolucion, ilustraciones, render 3D ni imagenes medicas.
- Licencia Apache-2.0 permite uso comercial e investigacion, pero conviene revisar las licencias de los datasets de entrenamiento (`OwensLab/CommunityForensics`, `finedet/openimages`) si se va a redistribuir el modelo entrenado.
- No usar como prueba pericial unica: la salida es una probabilidad, no una conclusion forense.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- SDK Python `tamarillo-guardrails`: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Variante `small`: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Datasets citados: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026 , https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026 , https://huggingface.co/datasets/OwensLab/CommunityForensics , https://huggingface.co/datasets/finedet/openimages
