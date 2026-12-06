# tachara-ai/Decisio-31b-tuned-v1-fp8-calibrated

## Resumen
Decisio-31b-tuned-v1-fp8-calibrated es un modelo derivado de google/gemma-4-31B-it afinado por tachara-ai para la tarea de responder preguntas cerradas sobre un texto o una imagen, devolviendo una probabilidad para cada opción en un único forward pass. No genera texto libre: es un clasificador probabilístico de propósito específico pensado para integrarse en el servidor open source decisio, que convierte un estado (texto o imagen) y un conjunto de preguntas tipadas en respuestas numéricas accionables.

El modelo parte de Gemma 4 31B (31.273.088.876 parámetros reales según safetensors) y se ha afinado mediante un adaptador LoRA fusionado en los pesos, con el que se obtiene la variante "calibrada" en FP8 que ocupa 33,3 GB en el repositorio. Su relevancia radica en que ofrece una precisión declarada superior en preguntas de elección múltiple y en idiomas distintos del inglés, además de una calibración explícita de la confianza: la desviación media entre la confianza declarada y la tasa de acierto real es de 1,9 puntos sobre 4.848 preguntas en otros idiomas.

Está publicado con licencia Apache 2.0, se sirve mediante vLLM en Linux sobre una GPU NVIDIA y está medido en una RTX PRO 6000 de 96 GB. Es una pieza de infraestructura para pipelines de decisión, no un modelo conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4), afinado con LoRA fusionado |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 calibrado (pesos publicados); se mencionan pesos bf16 para comparación |
| Idiomas soportados | no disponible como lista; se evalúa explícitamente en idiomas distintos del inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo es un transformer derivado de Gemma 4 31B con un adaptador LoRA entrenado para la tarea de decisión y posteriormente fusionado en los pesos. La versión publicada es una cuantización FP8 calibrada, generada con la librería compressed-tensors, lo que explica el tamaño de 33,3 GB del repositorio y el consumo de 30,6 GiB del servidor para el modelo (31,7 GiB con imágenes activadas).

El entrenamiento se orienta a un formato de pregunta tipada: preguntas de sí/no (`noul`), elección entre hasta 255 opciones (`choice`) y puntuación sobre una escala definida por el usuario (`score`), pudiendo combinar varias preguntas en una misma petición. La inferencia no genera texto: se lee la distribución de probabilidad directamente de un único forward pass. El autor declara que el conjunto mixto de 800 preguntas y el conjunto de verificación de 1.178 preguntas se usaron para elegir el checkpoint, mientras que las 4.848 preguntas en otros idiomas quedaron fuera de esa selección. No se detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades
- Respuesta a preguntas de sí/no con probabilidad asociada.
- Elección entre hasta 255 opciones con distribución de probabilidades por opción.
- Puntuación sobre una escala definida por el usuario, con nivel esperado y distribución.
- Varias preguntas simultáneas en una misma petición, resueltas en un solo forward pass.
- Procesamiento de imágenes con `--images on`, incluyendo preguntas sobre la imagen y preguntas de cajas (box questions) con solapamiento medio de 0,856.
- Calibración de confianza: desviación media de 1,9 puntos frente a la tasa de acierto real en 4.848 preguntas en otros idiomas.
- Soporte multilingüe evaluado (precisión del 71,3% en preguntas en idiomas distintos del inglés).
- No genera texto libre; no se documentan tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso
- Triaje de tickets de soporte: el modelo clasifica un texto en categorías (facturación, acceso, bug, otros), estima urgencia con una pregunta de sí/no y asigna severidad en una escala, todo en una sola petición y con probabilidades auditables. El ejemplo de la model card (40 empleados sin acceso y nómina pendiente) devuelve 0,925 de urgencia y 0,994 para la categoría "access".
- Moderación y cumplimiento: preguntas de sí/no sobre si un contenido incumple una política concreta, con umbral de confianza configurable para derivar los casos dudosos a revisión humana.
- Enrutamiento automático de documentos: elección entre un conjunto cerrado de departamentos o flujos de trabajo a partir del texto del documento, aprovechando la distribución de probabilidades para detectar ambigüedad.
- Análisis de imágenes en inspección: con `--images on`, responder preguntas sobre una fotografía (por ejemplo, si el cielo está despejado) y localizar regiones mediante preguntas de cajas, adecuado para preclasificación en pipelines de visión.
- Encuestas y formularios estructurados: convertir respuestas en texto libre en puntuaciones de escala calibradas, con distribución completa para análisis estadístico posterior.
- Evaluación de riesgo en tiempo casi real: la latencia medida (mediana de 89 ms y percentil 95 de 218 ms en una RTX PRO 6000 con una petición a la vez) permite integrarlo en flujos de decisión síncronos.
- Filtrado previo en pipelines RAG o de agentes: decidir con una probabilidad si un fragmento recuperado responde a la consulta antes de invocar un modelo generativo, reduciendo coste y alucinación.

## Benchmarks y rendimiento

| Conjunto de preguntas retenidas | Gemma 4 31B | Decisio v3 (12B) | Este modelo |
|---|---:|---:|---:|
| Conjunto mixto, 800, tal como se sirve | no medido así | 81,5% | **84,8%** |
| Otros idiomas, 4.848 | 63,1% | 66,4% | **71,3%** |
| Fuera de la distribución de entrenamiento, 1.178 | 88,5% | 83,9% | **88,8%** |

Lectura directa sin calculadora sobre las mismas 800 preguntas: el base acierta el 70,0% y este modelo el 83,1% (pesos bf16). En imágenes, sobre 257 preguntas de imagen: 90,3% frente a 90,7% en bf16 (misma respuesta principal en el 99,6%); en 358 preguntas de cajas, solapamiento medio de 0,856 en ambos y 93,3% por encima de 0,5 en ambos. Con `--images on`, las respuestas a preguntas de texto pasan a 84,0% frente a 84,8% en las 800 mixtas, con la misma respuesta principal en 782 de ellas.

Rendimiento medido en una RTX PRO 6000 de 96 GB con 500 peticiones: una petición a la vez, mediana de 89 ms y percentil 95 de 218 ms; con 8 simultáneas, mediana de 728 ms y percentil 95 de 1.497 ms, es decir, 10,1 peticiones por segundo.

## Requisitos de hardware
- VRAM: 30,6 GiB para el modelo en FP8; 31,7 GiB con imágenes activadas.
- GPU recomendada: NVIDIA con al menos 32 GB de VRAM efectiva; el autor ha medido en una RTX PRO 6000 de 96 GB.
- GPU de consumo: no se documenta su funcionamiento en GPUs de consumo; 30,6 GiB excede la VRAM de una RTX 4090 (24 GB), por lo que no cabe en las consumer GPU habituales sin cuantización adicional no publicada.
- Despliegue: vLLM a través del servidor decisio (`pip install "decisio[serve]"`, decisio 0.60.0 o posterior), Linux, Python 3.12, una sola GPU NVIDIA.
- Latencia y throughput: mediana de 89 ms y percentil 95 de 218 ms con una petición; 10,1 peticiones por segundo con 8 concurrentes.
- Comparación de coste: frente a Decisio v3 (12B), que responde en 67 ms y 143 ms con 22,8 GiB, este modelo cuesta aproximadamente 1,3 veces la latencia y 8 GiB más de memoria a cambio de unos 3 puntos de precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (otros idiomas, 4.848) | Precisión (mixto, 800) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Decisio-31b-tuned-v1-fp8-calibrated | 31,3B | no disponible | 71,3% | 84,8% | Apache 2.0 | Hugging Face |
| Decisio v3 (12B) | 12B (aproximado) | no disponible | 66,4% | 81,5% | no disponible | Hugging Face (tachara-ai) |
| Gemma 4 31B (base) | 31B | no disponible | 63,1% | no medido así (70,0% en lectura directa) | no disponible | Hugging Face (google) |

## Limitaciones y advertencias
- El modelo no genera texto: solo responde preguntas cerradas tipadas; cualquier uso generativo queda fuera de su diseño.
- La calibración declarada (1,9 puntos de desviación) se ha medido sobre 4.848 preguntas en otros idiomas; no se garantiza la misma calibración en dominios o idiomas no representados.
- El conjunto mixto de 800 preguntas y el de 1.178 se usaron para seleccionar el checkpoint, por lo que sus cifras pueden estar optimistas respecto a datos completamente nuevos.
- La precisión en otros idiomas (71,3%) es notablemente inferior a la del conjunto fuera de distribución (88,8%), lo que sugiere mayor fragilidad en textos no ingleses.
- No se documentan sesgos conocidos, riesgos de alucinación específicos (al no generar texto) ni lista de idiomas soportados.
- Requiere una GPU NVIDIA de más de 30 GiB de VRAM y Linux; no se documenta soporte para otras plataformas ni para GPUs de consumo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propias condiciones que conviene verificar antes de un despliegue en producción.
- El modelo depende del servidor decisio y de un pequeño tagger descargado en un commit fijado; la versión mínima indicada es decisio 0.60.0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-31b-tuned-v1-fp8-calibrated
- Repositorio del servidor decisio: https://github.com/aminry/decisio
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Decisio v3 (12B): https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-fp8-calibrated
