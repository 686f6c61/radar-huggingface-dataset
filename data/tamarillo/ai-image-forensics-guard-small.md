# Tamarillo/ai-image-forensics-guard-small

## Resumen

Tamarillo/ai-image-forensics-guard-small es un clasificador de imágenes binario (etiquetas `0: artificial`, `1: human`) desarrollado por Tamarillo para la detección forense de imágenes generadas por IA y deepfakes. Se construye sobre el backbone SigLIP2-base-patch16-224 de Google y cuenta con 92,9 millones de parámetros, una entrada de 224×224 píxeles RGB y una licencia Apache-2.0, lo que facilita su integración en pipelines comerciales sin restricciones.

La versión v3 destaca por su entrenamiento con descomposición ortogonal de subespacios SVD (*Effort*-SVD, ICML 2025) y destilación de características penúltimas de 1.024 dimensiones desde un profesor SigLIP2-Large-384 de 316,3 millones de parámetros. El resultado es un detector compacto que logra un EER medio del 18,69 % en cuatro suites externas OOD (ROC-AUC 0,885), superando a modelos más grandes como haywoodsloan-195m (20,06 %) y Ateeqq (23,23 %). Se distribuye en formato transformers y ONNX FP16 (171,8 MB), con un tiempo de inferencia de 97,3 ms en CPU FP32 con 4 hilos.

Su relevancia actual radica en ofrecer una alternativa ligera, de código abierto y sin `trust_remote_code`, pensada para despliegues en producción donde la latencia y el coste computacional son críticos, como moderación de contenido en redes sociales o verificación de imágenes en plataformas de noticias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SiglipForImageClassification (ViT con patch size 16, backbone SigLIP2-base) |
| Parámetros totales | 92.885.762 (92,9 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (clasificación de imagen, entrada 224×224 RGB) |
| Tipos de cuantización | FP16 ONNX (171,8 MB); INT8 dinámico no disponible (descartado por deriva de paridad) |
| Idiomas soportados | No disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | google/siglip2-base-patch16-224 |
| Tamaño del repositorio | 2,0 GB |
| Pipeline | image-classification |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura SiglipForImageClassification, un transformer de visión con patch size de 16 píxeles sobre el backbone SigLIP2-base-patch16-224. La innovación técnica principal es el uso de *Effort*-SVD (Orthogonal Subspace Decomposition, ICML 2025) con `keep_ratio=0.80`, que se fusiona sin sobrecoste en el modelo estándar. Se complementa con destilación de características penúltimas a 1.024 dimensiones y destilación de logits desde un profesor SigLIP2-Large-384 de 316,3 M de parámetros, también entrenado con *Effort*-SVD. El resultado es un clasificador binario de dos clases (artificial/humano) con un único punto de integración (`id2label={0: "artificial", 1: "human"}`) y sin necesidad de `trust_remote_code`.

El entrenamiento se realizó sobre los datasets abiertos Tamarillo/ai-image-forensics-bfree-2026 y Tamarillo/dit-image-forensics-2026, que incluyen imágenes de generadores de difusión y GAN, así como pares emparejados reales/generados. No se detalla en la información disponible el número exacto de tokens o imágenes de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador de visión). La evaluación se realizó sobre suites externas OOD con deduplicación exacta por SHA256, aunque el autor advierte que no se puede descartar al 100 % la presencia de near-duplicates perceptuales o recomprimidos en los corpus de fotos reales extraídas de la web.

## Capacidades

- Clasificación binaria de imágenes: distingue entre imágenes artificiales (generadas por IA) y humanas (fotografías reales).
- Detección de deepfakes y contenido sintético en imágenes de 224×224 píxeles RGB.
- Inferencia rápida en CPU: 97,3 ms por imagen en FP32 con 4 hilos (versión ONNX FP16 de 171,8 MB).
- Integración directa con transformers y ONNX Runtime, sin `trust_remote_code`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Evaluación robusta frente a recompresión social (resize bilineal a 512 px, JPEG Q45, WebP Q55).
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de visión).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Moderación de contenido en redes sociales: el modelo puede filtrar imágenes subidas por usuarios para detectar contenido sintético antes de su publicación, con una latencia de ~97 ms por imagen en CPU que permite procesar lotes grandes en servidores sin GPU.
- Verificación de imágenes en plataformas de noticias y fact-checking: integrado en un pipeline de ingesta, permite marcar automáticamente fotografías sospechosas de ser generadas por IA, con un EER del 16,5 % en el conjunto held-out CommFor-Eval y del 18,69 % en OOD externo.
- Detección de deepfakes en sistemas de verificación de identidad: como primera capa de filtrado en procesos KYC, el modelo identifica imágenes sintéticas antes de pasar a verificaciones más costosas, aprovechando su tamaño reducido (92,9 M) para despliegue en edge.
- Protección de marcas y derechos de autor: escaneo de catálogos de productos o imágenes de marketplace para detectar imágenes generadas por IA que suplanten fotografías reales de producto, con especial buen rendimiento en imágenes recompromidas socialmente (EER 20,46 %).
- Análisis forense en investigación periodística: procesamiento por lotes de archivos de imagen descargados de fuentes abiertas para clasificar su origen, usando la versión ONNX FP16 en estaciones de trabajo sin GPU dedicada.
- Filtrado previo en pipelines de entrenamiento de modelos generativos: detección de imágenes sintéticas en datasets web-scraped para evitar contaminación de corpus de entrenamiento, aprovechando la licencia Apache-2.0 para uso comercial sin restricciones.
- Despliegue en navegador: la variante tiny (21,8 M, 43,9 MB FP16 WASM) del mismo autor permite clasificación en cliente, y el modelo small puede usarse como referencia en servidor para validación cruzada.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) en el model-index son los siguientes:

| Suite | Métrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 0,18691 (18,69 %) |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,88485 |
| OOD OpenFake Core | EER | 0,224 (22,4 %) |
| OOD OpenFake Reddit | EER | 0,23 (23,0 %) |
| OOD Synthbuster | EER | 0,089 (8,9 %) |
| OOD Social-Recompressed | EER | 0,20464 (20,46 %) |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,165 (16,5 %) |

Comparaciones declaradas por el autor frente a otros modelos (según la model card):

| Modelo | 4Z EER | Notas |
|---|---|---|
| Tamarillo guard-small v3 | 18,69 % | Este modelo |
| haywoodsloan-195m | 20,06 % | 2,1× más grande |
| Ateeqq | 23,23 % | — |
| Tamarillo guard-small v2 | 22,79 % | Versión anterior |
| haywoodsloan (clean OpenFake Core) | 13,15 % | Mejor en OpenFake Core limpio |
| Ateeqq (clean OpenFake Core) | 17,05 % | Mejor en OpenFake Core limpio |

El autor reporta también una AUC de 0,644 en el generador no visto `flux.2-klein-9b`, lo que indica dificultades en generadores muy recientes. La model card menciona además una mejora de -4,10 pp en EER 4Z respecto a v2, con mejoras en todas las suites OOD individuales.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,2 GB en FP16 (171,8 MB ONNX FP16); ~0,4 GB en FP32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo está optimizado para CPU (97,3 ms en FP32 con 4 hilos), por lo que no requiere GPU dedicada.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) y en CPUs modernas sin aceleración.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP16, 171,8 MB), integración con endpoints de Hugging Face; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de visión).
- Latencia y throughput estimados: 97,3 ms por imagen en CPU FP32 con 4 hilos (dato del autor); el throughput en GPU no está disponible en la información proporcionada.
- Despliegue en navegador disponible mediante la variante tiny (WASM, 43,9 MB FP16) del mismo autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | 4Z EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-small (v3) | 92,9 M | 224×224 RGB | 18,69 % | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/ai-image-forensics-guard-base | 316,3 M | 384×384 (probable, según nombre) | 18,19 % (reportado como #1) | Apache-2.0 | Hugging Face |
| Tamarillo/ai-image-forensics-guard-tiny | 21,8 M | No disponible | No disponible | Apache-2.0 | Hugging Face, WASM |
| haywoodsloan-195m | ~195 M | No disponible | 20,06 % | No disponible | No disponible |
| Ateeqq | No disponible | No disponible | 23,23 % | No disponible | No disponible |

Los datos de parámetros, contexto y licencia de los modelos comparables externos (haywoodsloan-195m, Ateeqq) no están disponibles en la información proporcionada. El modelo base, google/siglip2-base-patch16-224, es un backbone de visión de propósito general, no un detector forense, por lo que no es directamente comparable en la tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al ser un clasificador entrenado sobre datasets web-scraped, puede heredar sesgos de representación de los corpus de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; el EER del 18,69 % en OOD implica una tasa de error considerable en condiciones reales.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene componente multilingüe; su ámbito es exclusivamente la clasificación de imágenes RGB de 224×224.
- Dificultades en generadores no vistos: el autor reporta AUC de 0,644 en `flux.2-klein-9b`, lo que indica degradación significativa frente a generadores muy recientes no presentes en entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre la precisión en dominios específicos.
- Caveats para producción: la cuantización INT8 dinámica en ONNX fue descartada por deriva de paridad, por lo que solo se recomienda FP16; la deduplicación SHA256 no garantiza ausencia total de near-duplicates perceptuales en los corpus de evaluación; los resultados de benchmarks están declarados por el autor y no verificados de forma independiente.
- El modelo compite en la misma categoría con haywoodsloan (13,15 % en OpenFake Core limpio) y Ateeqq (17,05 %), que superan a este modelo en esa suite concreta, aunque el modelo de Tamarillo es mejor en el agregado 4Z.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset bfree-2026: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset dit-image-forensics-2026: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano tiny: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Modelo hermano base: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base

Nota: los resultados de búsqueda web proporcionados corresponden a la fruta tamarillo (Solanum betaceum) y no guardan relación con este modelo; no se han incluido como enlaces relevantes.
