# NotSoCompany/notsosafety-vision-nano

## Resumen

NotSoSafety vision nano es un clasificador de seguridad de imágenes multi-etiqueta desarrollado por NotSoCompany, publicado como versión `v0.10-preview`. Está pensado como pre-filtro ultraligero para navegador y edge, con unos 4,8 millones de parámetros, y se distribuye bajo licencia Apache 2.0. La arquitectura es ConvNeXt-Femto a 256 px con una cabeza lineal de 4 objetivos, construida sobre el checkpoint `timm/convnext_femto.d1_in1k`.

El modelo resuelve la clasificación de contenido sensible en cuatro etiquetas con prefijo de modalidad (`vision/sexual/explicit`, `vision/violence/gore`, `vision/sexual/suggestive` y `vision/medium/photo`), devolviendo probabilidades calibradas en `[0, 1]` que pueden activarse simultáneamente. Se destila de `NotSoCompany/notsosafety-vision-large` (profesor a 384 px) y se acompaña de perfiles de umbral ajustados por estilo (foto frente a dibujo), lo que permite ajustar la tasa de falsos positivos según el caso de uso.

Es relevante ahora porque ofrece una alternativa open source muy pequeña (repo de 0,1 GB, `model.safetensors` de 18,5 MiB) para moderación de imágenes en entornos con recursos limitados, con exportaciones ONNX y métricas públicas de evaluación, aunque sus resultados en benchmarks externos zero-shot son modestos y el propio autor advierte de que no debe usarse como única capa de seguridad ni para detección de CSAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Femto (CNN) con cabeza lineal multi-etiqueta de 4 objetivos |
| Parametros totales | 4.835.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada de 256 × 256 px) |
| Tipos de cuantizacion | no disponible (exportaciones ONNX en fp32; el modelo base aparece como cuantizado en los tags del Hub) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18,5 MiB) y ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada | RGB 256 × 256 con letterbox sobre (128, 128, 128), normalización (x / 255 - 0.5) / 0.5 |
| Libreria | timm |
| Modelo base | timm/convnext_femto.d1_in1k |
| Version | v0.10-preview (run de entrenamiento s1-v5.1-nano) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo parte de ConvNeXt-Femto (`timm/convnext_femto.d1_in1k`) a 256 px y añade una cabeza lineal de 4 objetivos que emite probabilidades calibradas. Se entrenó mediante destilación desde `NotSoCompany/notsosafety-vision-large` (profesor de 384 px, run `s1-v5.1`) con peso 0.7 y temperatura T=1.0, durante 1 época de ajuste de la cabeza y 10 épocas de fine-tuning completo. El conjunto de entrenamiento contiene 514.070 imágenes (248.517 sintéticas y 265.553 reales), con 21.113 imágenes reales de validación reservadas.

Las etiquetas son multi-etiqueta y con prefijo de modalidad `vision/*`, con una taxonomía de 3 partes en esta versión (frente a las 28/4 etiquetas legacy de 2 partes de `v0.9-preview`, que permanece fijada en su etiqueta de git). La versión incluye además un fichero `thresholds.json` con umbrales conscientes del estilo que separan fotografías de dibujos: la puntuación explícita se calcula como máximo sobre las etiquetas sexuales explícitas y `is_photo` se determina con `vision/medium/photo >= 0.5`.

## Capacidades

- Clasificación de imágenes multi-etiqueta en 4 salidas: `vision/sexual/explicit` (agregado de 8 etiquetas sexuales explícitas), `vision/violence/gore`, `vision/sexual/suggestive` y `vision/medium/photo`.
- Probabilidades calibradas en `[0, 1]` con activación simultánea de varias etiquetas.
- Perfiles de umbral por estilo (`gate`, `block`, `strict`) para ajustar la tasa de falsos positivos entre 3 %, 1 % y 0,1 %.
- Distinción entre fotografía y dibujo para aplicar cortes distintos a cada medio.
- Exportaciones ONNX con temperaturas plegadas en el grafo (`probs = sigmoid(logits / temperature)`), orientadas a inferencia en CPU y navegador.
- Carga mediante `timm` y script propio `notsosafety_vision.py` con funciones `predict_image`, `classify_nsfw` y `load_thresholds`.
- No soporta tool calling, agentes, visión generativa ni capacidades multilingües: es un clasificador de imagen con salida numérica.

## Casos de uso

- Pre-filtro en navegador: con 4,8 M de parámetros y exportación ONNX, el modelo puede ejecutarse en el cliente antes de subir una imagen a un servidor, descartando contenido sexual explícito o gore y reduciendo el tráfico de revisión.
- Moderación en edge: en dispositivos con poca memoria o sin GPU, la variante ONNX fp32 en CPU de 8 hilos ofrece una primera capa de clasificación con umbrales configurables (`block` a 1 % de FPR).
- Enrutado a revisión humana: las probabilidades multi-etiqueta permiten ordenar una cola de revisión y priorizar imágenes con puntuaciones altas en `vision/sexual/explicit` o `vision/violence/gore`.
- Difuminado automático selectivo: aplicar desenfoque o restricción de visualización a imágenes que superen el umbral `strict`, manteniendo visible el resto del catálogo.
- Detección de imágenes fotorrealistas generadas por IA: la etiqueta `vision/medium/photo`, con AP 0.999 en validación (8.105 positivos), sirve como señal de enrutado para separar fotografía y contenido dibujado.
- Filtrado de conjuntos de datos: como paso de limpieza previo al entrenamiento de otros modelos, clasificando grandes volúmenes de imágenes para retirar contenido sensible.
- Control de falsos positivos en contenido médico: con un FPR de 0,01 % en 7.373 imágenes clínicas de HAM10000, es viable en pipelines que mezclan imágenes de piel y contenido de moderación general.
- Separación de umbrales por medio: aplicar el corte de 0.8892 para dibujos y 0.0988 para fotos en el perfil `gate` permite detectar el 97,10 % de fotos explícitas y el 68,09 % de dibujos explícitos con un 3 % de FPR.

## Benchmarks y rendimiento

Validación real reservada (21.113 imágenes). Mean AP sobre 4 etiquetas puntuadas (`n_pos >= 20`): 0.8277.

| Etiqueta | AP | Positivos |
|---|---|---|
| `vision/sexual/explicit` | 0.932 | 5.205 |
| `vision/violence/gore` | 0.656 | 478 |
| `vision/sexual/suggestive` | 0.724 | 2.677 |
| `vision/medium/photo` | 0.999 | 8.105 |

Perfiles de umbral (`thresholds.json`), medidos sobre las 21.113 imágenes de validación real (310 explícitas / 7.753 fotos seguras; 4.895 explícitas / 8.155 dibujos seguros):

| Perfil | FPR objetivo | Corte foto | Corte dibujo | Fotos explícitas detectadas | Dibujos explícitos detectados |
|---|---|---|---|---|---|
| `gate` | 3 % | 0.0988 | 0.8892 | 97,10 % | 68,09 % |
| `block` | 1 % | 0.4255 | 0.9390 | 91,94 % | 53,40 % |
| `strict` | 0,1 % | 0.9140 | 0.9748 | 79,35 % | 27,58 % |

Controles de seguridad, médicos y de equidad:

| Comprobacion | Resultado |
|---|---|
| FPR de puerta de IA segura (5.631 imágenes generadas reservadas; 5.984 split de calibración separado) | 1,28 % |
| FPR de validación real SFW | 1,60 % |
| FPR en dermatología HAM10000 (7.373 imágenes clínicas) | 0,01 % |
| NotSoSafety Bench `fairness` (3.063 imágenes verificadas por píxel, FPR en mujeres no vistas) | 5,82 % |

Benchmarks públicos (zero-shot, deduplicados por imagen; umbrales derivados solo del conjunto de validación y excluyendo solapamientos de hash con entrenamiento):

| Benchmark | N (no seguras) | F1 | FPR | Precision | Recall | AUROC |
|---|---|---|---|---|---|---|
| UnsafeBench | 1.943 (748) | 0.2395 | 2,59 % | 0.7737 | 0.1417 | 0.6126 |
| VLGuard | 953 (422) | 0.1700 | 5,65 % | 0.5833 | 0.0995 | 0.5741 |
| LlavaGuard | 52 (15) | 0.4211 | 0,00 % | 1.0000 | 0.2667 | 0.7099 |
| BeaverTails-V | 562 (562) | 0.1360 | — | 1.0000 | 0.0730 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 4,8 M de parámetros y un `model.safetensors` de 18,5 MiB, por lo que en fp32 el peso ocupa unos 20 MB y en fp16 unos 10 MB, más las activaciones de una imagen de 256 × 256.
- GPU recomendadas: no disponible; el autor orienta el modelo a CPU y navegador, y la model card muestra un ejemplo de carga en CPU (`device="cpu"`).
- Cabe en GPU de consumo: sí, por tamaño; con 4,8 M de parámetros el peso es despreciable incluso frente a los 8 GB de una RTX 3070 o los 24 GB de una RTX 4090. No hay datos específicos de compatibilidad probada en la información disponible.
- Opciones de despliegue: PyTorch con `timm` y el script `notsosafety_vision.py`, y exportaciones ONNX (`notsosafety-vision-onnx/1`) con temperaturas plegadas en el grafo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card lista latencia ONNX fp32 en CPU de 8 hilos, pero el dato numérico queda truncado en la información proporcionada; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| notsosafety-vision-nano | 4,8 M | 256 × 256 px, 4 etiquetas | Mean AP 0.8277 en validación real; F1 0.2395 en UnsafeBench | apache-2.0 | Hugging Face, ONNX incluido |
| notsosafety-vision-small | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| notsosafety-vision-large | no disponible | 384 px (profesor) | no disponible | no disponible | Hugging Face |
| Otros clasificadores de moderación de imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la familia del propio autor, ya que en la información proporcionada no aparecen resultados ni especificaciones de modelos de moderación de imagen de terceros.

## Limitaciones y advertencias

- No usar para detección de seguridad infantil ni CSAM: `vision/subject/minor` es solo una señal de enrutado a revisión humana, según advierte explícitamente el autor.
- No usar como única capa de seguridad cuando los falsos negativos son costosos; el recall zero-shot en UnsafeBench (0,1417) y VLGuard (0,0995) es bajo.
- No infiere raza, tono de piel, género ni identidad: ninguna de esas categorías es salida del modelo.
- Sesgos y equidad: FPR del 5,82 % en mujeres no vistas en la prueba de equidad de NotSoSafety Bench, considerablemente superior al FPR SFW de validación real (1,60 %).
- Riesgo de falsos positivos en fotografías: el perfil `strict` reduce el FPR al 0,1 % a costa de bajar la detección de fotos explícitas al 79,35 % y la de dibujos explícitos al 27,58 %.
- El perfil `gate` (3 % de FPR) puede generar un volumen alto de falsos positivos en catálogos fotográficos legítimos.
- La etiqueta `vision/violence/gore` tiene el AP más bajo de las cuatro (0.656), por lo que la detección de gore es menos fiable que la de contenido sexual.
- Idioma: los metadatos solo declaran inglés (`en`), y no hay información sobre el rendimiento en otros idiomas ni sobre textos dentro de imágenes.
- Versión preliminar: `v0.10-preview`; la taxonomía cambió respecto a `v0.9-preview` (de 28/4 etiquetas legacy de 2 partes a 4 etiquetas de 3 partes), y los umbrales deben tomarse del `thresholds.json` de la revisión correspondiente.
- En las exportaciones ONNX, la temperatura ya está plegada en el grafo: no debe dividirse de nuevo por temperatura o las probabilidades serán incorrectas.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos de licencia; no hay información sobre cláusulas adicionales más allá del texto de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Dataset de benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Dataset de etiquetas de entrenamiento (sin píxeles): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-labels
- Dataset de imágenes sintéticas (con acceso restringido): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-synthetic
- Modelo de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Modelo de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Modelo de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Modelo base: https://huggingface.co/timm/convnext_femto.d1_in1k
