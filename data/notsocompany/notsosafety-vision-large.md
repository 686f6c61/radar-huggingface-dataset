# NotSoCompany/notsosafety-vision-large

## Resumen

NotSoSafety vision large es un clasificador de seguridad de imágenes multi-etiqueta desarrollado por NotSoCompany. Se construye sobre el vision tower de SigLIP 2 SO400M a resolución 384 px y añade una cabeza lineal de 30 etiquetas organizadas en una taxonomía con prefijo de modalidad (`vision/*`). El modelo está pensado para moderación de contenido: ordenar, marcar, desenfocar o enrutar imágenes según políticas de moderación, devolviendo probabilidades calibradas en el rango [0, 1] para cada etiqueta.

La versión publicada es `v0.10-preview` (run de entrenamiento `s1-v5.1`), entrenada sobre 514.070 imágenes (248.517 sintéticas y 265.553 reales) con 21.113 imágenes reales de validación reservadas. El modelo tiene aproximadamente 428 millones de parámetros (el checkpoint `model.safetensors` ocupa 1.633,7 MiB) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial gratuito. Es el clasificador de producción que alimenta NotSoBot y NotSoAPI, y forma parte de una familia junto a las variantes small y nano.

Su relevancia radica en que ofrece un pipeline de moderación de imágenes listo para producción con perfiles de umbral ajustables por tasa de falsos positivos (gate, block, strict), guards semánticos opcionales para reducir falsos positivos y separación entre imágenes fotorrealistas e ilustraciones, algo poco habitual en clasificadores de seguridad open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer SigLIP 2 SO400M (patch 14, 384 px) con cabeza lineal de clasificación multi-etiqueta |
| Parametros totales | 428.262.524 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada 384 × 384 RGB) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1.633,7 MiB) y ONNX |

## Arquitectura y entrenamiento

El modelo reutiliza el vision tower de `google/siglip2-so400m-patch14-384` y le añade una única cabeza lineal que produce 30 salidas multi-etiqueta con probabilidades calibradas. La entrada es una imagen RGB de 384 × 384 con letterbox sobre fondo (128, 128, 128) y normalización `(x / 255 - 0.5) / 0.5`. El entrenamiento se hizo directamente sobre el tower de SigLIP 2 SO400M: 1 época de entrenamiento de la cabeza seguida de 5 épocas de fine-tuning, con los 19 de los 27 bloques superiores descongelados y un decaimiento EMA de 0.999.

El conjunto de entrenamiento consta de 514.070 imágenes (248.517 sintéticas y 265.553 reales), con 21.113 imágenes reales reservadas para validación. La taxonomía de 30 etiquetas se agrupa en sexual explícito (8 etiquetas, NSFW por sí solas), borderline no bloqueante (6), violencia y otros daños (6), medio (4: foto, render 3D, dibujo, doodle), contexto (4: arte, desnudo artístico, médico, censurado) y sujeto (2: furry, menor). El modelo incorpora perfiles de umbral por estilo (foto vs. dibujo) en `thresholds.json` y guards semánticos opcionales multi-cabeza para reducir falsos positivos en producción.

## Capacidades

- Clasificación multi-etiqueta de imágenes con 30 etiquetas y probabilidades calibradas en [0, 1]; varias etiquetas pueden estar altas simultáneamente.
- Detección de contenido sexual explícito (genitales, actos sexuales, semen, fetichismo extremo, sexo animal) con umbrales específicos por perfil.
- Detección de violencia y daños: gore, autolesión, agresión, armas, drogas y símbolos de odio.
- Clasificación del medio de la imagen: foto, render 3D, dibujo o doodle, lo que permite aplicar umbrales distintos a contenido fotorrealista e ilustrado.
- Etiquetas de contexto: arte, desnudo artístico, contexto médico y censurado, para eximir contenido legítimo.
- Etiquetas de sujeto: `vision/subject/furry` y `vision/subject/minor` (esta última como señal de enrutamiento a revisión humana, no como clasificador de CSAM).
- Perfiles de umbral configurables (`gate`, `block`, `strict`) con tasas de falsos positivos objetivo del 3 %, 1 % y 0,1 %.
- Guards semánticos opcionales (`semantic_guards=True`) que combinan varias etiquetas para suprimir falsos positivos, y opción `allow_medical=True` para eximir diagramas médicos 2D.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderación de subidas de imágenes en plataformas UGC: el modelo devuelve 30 probabilidades calibradas por imagen y permite aplicar el perfil `block` (FPR objetivo del 1 %) para bloquear automáticamente contenido sexual explícito antes de publicarlo, con la opción de enrutar los casos dudosos a revisión humana.
- Filtrado previo en pipelines de generación de imágenes: integrar el clasificador como gate de salida para descartar o marcar generaciones NSFW antes de servirlas al usuario, usando el perfil `strict` cuando el coste de un falso negativo sea alto.
- Enrutamiento a revisión humana de contenido sensible: la etiqueta `vision/subject/minor` y las etiquetas de violencia permiten enviar imágenes potencialmente sensibles a colas de revisión manual en lugar de bloquearlas automáticamente, reduciendo falsos positivos en casos delicados.
- Distinción entre fotografía e ilustración para políticas diferenciadas: las etiquetas `vision/medium/photo`, `render_3d`, `drawing` y `doodle` permiten aplicar umbrales distintos a contenido fotorrealista (cut-off 0.3806 en perfil `block`) y a dibujos (cut-off 0.9567), evitando bloquear arte o ilustración legítima.
- Exención de contenido médico y artístico: las etiquetas `vision/context/medical` y `vision/context/artistic_nude`, junto con `allow_medical=True`, permiten eximir diagramas médicos 2D y desnudo artístico de la moderación automática sin desactivar el filtro general.
- Moderación de comunidades con contenido furry: la etiqueta `vision/subject/furry` permite separar políticas de moderación para comunidades de arte antropomorfo frente a contenido fotorrealista.
- Clasificación por lotes offline de datasets de imágenes: al ser un clasificador de 428 M de parámetros con pesos safetensors y ONNX, puede ejecutarse en GPU para etiquetar grandes volúmenes de imágenes y construir conjuntos de datos de moderación o auditorías de contenido.

## Benchmarks y rendimiento

El autor publica métricas de validación sobre 21.113 imágenes reales reservadas (309 explícitas / 7.791 fotos seguras; 4.896 explícitas / 8.117 dibujos seguros) para los tres perfiles de umbral:

| Perfil | FPR objetivo | Cut-off foto | Cut-off dibujo | Explícitas foto detectadas | Explícitas dibujo detectadas |
|---|---|---|---|---|---|
| `gate` | 3 % | 0.0422 | 0.8885 | 99,68 % | 89,67 % |
| `block` | 1 % | 0.3806 | 0.9567 | 98,38 % | 76,12 % |
| `strict` | 0,1 % | 0.9298 | 0.9944 | 90,94 % | 23,53 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un clasificador de imágenes y no un modelo de lenguaje. Existe un dataset de benchmark asociado, `NotSoCompany/notsosafety-bench-vision-images` (v1.0), pero no se detallan sus resultados numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 1.633,7 MiB (aproximadamente 1,6 GB) en fp32; en fp16/bf16 se reduce a unos 0,86 GB de pesos, más overhead de activaciones para imágenes de 384 × 384. Con una GPU de 4 GB o más debería caber holgadamente en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para clasificación por lotes de alto throughput, A100, H100 o L40S; para desarrollo y despliegue en servidor, RTX 4090, RTX 3090 o A10G.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares; también en GPUs de 4-8 GB en fp16.
- Opciones de despliegue: el repositorio incluye un loader propio (`notsosafety_vision.py`) para PyTorch con `NotSoSafetyVision.load(...)`, y se distribuyen pesos en ONNX para inferencia con ONNX Runtime. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety vision large | 428 M | Imagen 384 × 384 RGB | 98,38 % de explícitas foto detectadas a FPR 1 % (validación propia) | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| NotSoSafety vision small | no disponible | no disponible | no disponible | no disponible | Hugging Face (misma familia) |
| NotSoSafety vision nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (misma familia) |
| SigLIP 2 SO400M (base) | ~428 M (vision tower) | Imagen 384 × 384 | No es un clasificador de seguridad; es un modelo visión-lenguaje de propósito general | Apache 2.0 (según el modelo base) | Hugging Face (`google/siglip2-so400m-patch14-384`) |

No se dispone de datos de benchmarks de clasificadores de seguridad de imágenes comparables (por ejemplo, modelos de moderación de contenido de otros autores) en la información proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- No debe usarse para detección de CSAM ni seguridad infantil: `vision/subject/minor` es solo una señal de enrutamiento a revisión humana, no un clasificador de CSAM.
- No debe usarse como única capa de seguridad cuando los falsos negativos sean costosos; el propio autor lo advierte y remite a los números del benchmark público.
- No debe usarse para inferir raza, tono de piel, género o identidad: ninguna de esas categorías es salida del modelo.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos y falsos negativos; los guards semánticos y los perfiles de umbral existen precisamente para mitigar los falsos positivos.
- Etiquetas con muy pocos positivos en validación: `vision/violence/self_harm` solo tiene 3 imágenes positivas, `vision/abuse/drugs` 39 y `vision/hate/symbols` 67; las tres llevan un suelo de umbral mínimo de 0.25 en `thresholds.json`, lo que limita su fiabilidad.
- Rendimiento desigual entre estilos: en el perfil `strict`, la detección de explícitas en dibujos cae al 23,53 % frente al 90,94 % en fotos; el modelo está claramente optimizado para imágenes fotorrealistas.
- Idioma: el modelo solo declara soporte para inglés (`en`) en sus etiquetas y documentación; no hay evidencia de evaluación multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de los datasets asociados (algunos están gated, como las imágenes sintéticas).
- Es una versión preview (`v0.10-preview`): la taxonomía y los umbrales pueden cambiar entre versiones; la versión anterior `v0.9-preview` usaba 28/4 etiquetas legacy de dos partes.
- El tamaño del repo es de 9,5 GB, lo que incluye pesos, ONNX y artefactos auxiliares; la descarga completa puede ser pesada para entornos con poco ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Dataset de benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Dataset de etiquetas de entrenamiento (sin píxeles): https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-labels-images
- Dataset de imágenes sintéticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-media-images-synthetic
- Variante small: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Variante nano: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Licencia Apache 2.0: https://huggingface.co/NotSoCompany/notsosafety-vision-large/blob/main/LICENSE
