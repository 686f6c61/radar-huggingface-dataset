# sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix

## Resumen

NemoChonk-Nano-95B-A7B-Preview-russian-fix es una publicación derivada de Mistral 5 Nano Preview, un modelo de lenguaje multimodal (entrada de texto e imagen, salida de texto) con arquitectura de mezcla de expertos (MoE) desarrollado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. El modelo combina 95.200 millones de parámetros totales con 6.700 millones de parámetros activos por token, lo que permite servir inferencia con una huella reducida de GPU (una sola H100 o H200) manteniendo una ventana de contexto de 1 millón de tokens.

La variante aquí publicada, firmada por el usuario sergei23090, se presenta como una corrección orientada al ruso ("russian-fix") del modelo base, con licencia Mistral 5 Ecosystem Open-Weight y soporte declarado para alrededor de 50 idiomas. Su relevancia práctica reside en el equilibrio entre coste de inferencia (6,7B activos) y capacidad de razonamiento de nivel frontera, con esfuerzo de razonamiento configurable (low, high, max) por petición y soporte de tool calling y flujos agénticos de varios pasos.

El repositorio ocupa 66,6 GB y se distribuye con el etiquetado de pipeline image-text-to-text; la model card no documenta el detalle técnico de la corrección de ruso aplicada respecto al modelo original, por lo que debe tratarse como una variante comunitaria no verificada independientemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; detalles de capas no disponibles |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | 1 millón de tokens |
| Tipos de cuantizacion | MXFP4 (precisión declarada en la model card); FP8 para despliegue en H100/H200 según la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | no disponible (repo de 66,6 GB; no se detalla formato en la información proporcionada) |

Datos adicionales declarados: tokenizador n4-v6 con vocabulario de aproximadamente 262 000 tokens; modalidades de entrada texto e imagen con salida de texto; esfuerzo de razonamiento low / high / max (por defecto high); muestreo recomendado temperature=1.0, top_p=1.0, min_p=0.005.

## Arquitectura y entrenamiento

La información disponible indica que Mistral 5 Nano Preview es un modelo de mezcla de expertos con 95,2 B de parámetros totales y 6,7 B activos, la primera colaboración de preentrenamiento conjunto entre Mistral AI y NVIDIA a través de la Nemotron Coalition. No se detallan el número de capas, el número de expertos, la dimensión oculta ni el presupuesto de tokens de entrenamiento, ni la composición del dataset. Tampoco se documenta si hubo fases de RLHF, DPO u otro tipo de alineamiento.

Como innovaciones técnicas destacables, la model card subraya el esfuerzo de razonamiento ajustable por petición (low, high, max) para intercambiar latencia por precisión, el tokenizador n4-v6 de ~262k entradas, la ventana de 1 M de tokens y la cuantización MXFP4 como precisión declarada. El modelo soporta además entrada de imagen y texto con salida de texto. No se especifica el mecanismo de atención ni si se emplean técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multi-paso con nivel de esfuerzo configurable (low / high / max).
- Comprensión de imagen combinada con texto (entrada image-text-to-text).
- Generación y análisis de código, incluido razonamiento en entornos de terminal y tareas de tipo agente de código (evaluado en Terminal-Bench 4.1, FrontierCode 2.0 y SWE-Atlas-QnA-AA).
- Soporte de tool calling y function calling según las recomendaciones de prompting de la model card para flujos agénticos.
- Flujos de agente con descomposición explícita de tareas y definición de herramientas.
- Capacidades multilingües en alrededor de 50 idiomas, incluidos español, inglés, francés, alemán, ruso, chino, árabe, hindi y otros.
- Procesamiento de documentos largos gracias a la ventana de 1 M de tokens.
- Razonamiento en seguridad defensiva (evaluaciones Cyber Index: localización y parcheo de debilidades, triaje de hallazgos y bugs de memoria).
- Variante comunitaria con ajuste orientado al ruso (detalle del ajuste no documentado).

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial extenso aprovechando la ventana de 1 M de tokens, con esfuerzo de razonamiento low para reducir latencia en consultas simples.
- Copilotos de código en producción: integración mediante tool calling en pipelines de desarrollo, con effort max para tareas complejas de depuración y high para generación rutinaria.
- Agentes de código autónomos: ejecución en arneses tipo Mistral Vibe para tareas de terminal, localización de fallos y propuesta de parches, con evaluación publicada en Terminal-Bench 4.1 (32,8 con effort max).
- Análisis de documentos largos: procesamiento de informes, contratos o expedientes de cientos de miles de tokens sin truncado, combinando texto e imágenes escaneadas.
- Traducción y localización multilingüe: cobertura de alrededor de 50 idiomas, incluido español, para traducción de documentación técnica y contenido de producto.
- Triaje de seguridad defensiva: revisión de código fuente para localizar y priorizar vulnerabilidades (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA) como asistente de equipos de AppSec con revisión humana.
- Investigación y fine-tuning local: modelo de nivel frontera con 6,7B activos que cabe en una GPU H100/H200, adecuado para experimentación académica y ajuste fino.
- Extracción de información multimodal: combinación de capturas, diagramas e imágenes con texto para generar resúmenes estructurados.

## Benchmarks y rendimiento

Datos publicados en la model card para Mistral 5 Nano Preview (effort Max), comparados con modelos de la misma categoría:

| Benchmark | Mistral 5 Nano Preview (Max)<br>95,2B total / 6,7B activos | Inkling 2 Small<br>594B total / 17B activos | Qwen4 35B A3B (xhigh)<br>35B total / 3B activos | Qwen3.8-Flash-Next<br>125B total / 6B activos |
|---|---|---|---|---|
| Intelligence Index total (AA v5.0.2) | 35,6 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

Coding Agent Index v2.1 (media equiponderada de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, en arnés Mistral Vibe):

| Benchmark | Mistral 5 Nano Preview (Max)<br>95,2B / 6,7B | GLM-5.3-Flash (Max)<br>320B / 18B |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

No hay resultados publicados de MMLU, HumanEval ni GSM8K en la información disponible. Para Inkling 2 Small, Qwen4 35B A3B y Qwen3.8-Flash-Next, Artificial Analysis no publica todavía puntuación en el Coding Agent Index. La model card indica que los recuentos de parámetros de Qwen4 35B A3B excluyen un embedding n-gram de 20B y una cabeza MTP de 2B, y los de Qwen3.8-Flash-Next excluyen un embedding n-gram de 51B y una cabeza MTP de 4B. La sección del Cyber Index v1 está truncada en la información disponible y solo se muestra como preliminar, sin tabla completa utilizable.

## Requisitos de hardware

- Precisión declarada MXFP4 con 66,6 GB de repositorio, coherente con un despliegue en una única GPU de gama alta.
- Hardware recomendado por la model card: 1x H100 o 1x H200 en FP8.
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (66,6 GB) da una referencia del espacio de pesos.
- En GPU de consumo (RTX 4090, 24 GB) no caben los pesos del modelo en su precisión declarada; no se documentan opciones de cuantización adicionales que permitan reducir la huella a ese rango.
- Opciones de despliegue: el modelo está etiquetado para vLLM. No se mencionan llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles. El modelo ofrece el modo de razonamiento low para reducir tiempos de respuesta en producción.
- El número de parámetros activos (6,7B) reduce el coste computacional por token frente a modelos densos de tamaño comparable.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento (AA Intelligence Index) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (este modelo, variante russian-fix) | 95,2B / 6,7B | 1M tokens | 35,6 | Mistral 5 Ecosystem Open-Weight | Hugging Face (repo comunitario sergei23090, 0 descargas) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | referenciado en la model card, sin enlace |
| Qwen4 35B A3B (xhigh) | 35B (excluye embedding n-gram de 20B y MTP de 2B) / 3B | no disponible | 24,7 | no disponible | referenciado en la model card, sin enlace |
| Qwen3.8-Flash-Next | 125B (excluye embedding n-gram de 51B y MTP de 4B) / 6B | no disponible | 28,2 | no disponible | referenciado en la model card, sin enlace |
| GLM-5.3-Flash (Max) | 320B / 18B | no disponible | no disponible (solo Coding Agent Index: 36,8) | no disponible | referenciado en la model card, sin enlace |

## Limitaciones y advertencias

- La model card declara que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- AA-Omniscience v1.1 Accuracy es 19,7 (por debajo de Inkling 2 Small, 33,8; Qwen3.8-Flash-Next, 23,5; y Qwen4 35B A3B, 18,9), lo que indica una cobertura factual limitada en ese conjunto de evaluación; la métrica de no alucinación (82,4) es superior a los competidores, pero el riesgo de alucinación persistes y requiere verificación.
- La reproducción de benchmarks corresponde a Mistral 5 Nano Preview en effort Max; esta variante comunitaria ("russian-fix") no tiene resultados propios publicados y se desconoce el alcance del ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.
- Licencia "other" basada en la Mistral 5 Ecosystem Open-Weight License: es necesario revisar el archivo LICENSE.md para confirmar las condiciones de uso comercial, redistribución y restricciones aplicables.
- El contexto de 1 M de tokens puede degradar la calidad en el tramo más alto; no se documentan resultados de evaluación con contexto extremo.
- El idioma y la calidad efectiva en las casi 50 lenguas listadas no está cuantificada; el etiquetado de idiomas no garantiza un rendimiento homogéneo.
- Aunque el modelo acepta imagen, la información disponible no detalla la resolución, el tratamiento de vídeo ni el rendimiento en tareas visuales específicas.
- La sección de Cyber Index está truncada y marcada como preliminar; los datos de seguridad no deben considerarse consolidados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Licencia: archivo LICENSE.md en el repositorio (enlace no disponible como URL completa en la información proporcionada)
- No se proporcionan enlaces a papers, blogs, repositorios de código ni demos en la información disponible.
