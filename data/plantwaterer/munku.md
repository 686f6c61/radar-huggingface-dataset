# plantwaterer/munku

## Resumen

munku (𒁵𒄩) es un modelo de lenguaje de 31.273.088.876 parámetros desarrollado por el usuario plantwaterer, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un merge por promedio aritmético (0,50/0,50 en fp32) de dos modelos: por un lado, plantwaterer/eshbar-lulilla; por otro, un fine-tune completo (FS1F) inicializado desde google/gemma-4-31B-it con el vision tower congelado. El modelo está especializado en toma de decisiones y preguntas de opción múltiple, y se distribuye junto con un motor de inferencia propio (`munku:Engine`) que se ejecuta en proceso desde el propio repositorio.

El modelo resuelve el problema de la evaluación fiable en tareas de decisión (choice entre opciones, preguntas sí/no, razonamiento sobre conocimiento factual) mediante un pipeline específico: atención de documento empaquetada, promedio de la respuesta sobre 4 órdenes de opciones, softmax de logits de letra con temperatura ajustada (T = 1,2786) y una posterior de Laplace integrada para decisiones binarias. Según la model card, alcanza la puntuación completa 71,25 en el Decision Index 0.4.1 (posición 11 de 345 modelos), con 71,10 en el suite público.

Es relevante ahora porque introduce un patrón poco habitual: el modelo no se usa con `transformers` de forma convencional, sino a través de un engine propio con ficheros fijados por MD5 en `PINS.json` y verificados al cargar. Además, incorpora componentes de terceros (un ejecutor derivado de LOOM y una tabla de conocimiento con licencia CC BY-SA 4.0), lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4, con capas de atención completa bidireccional y capas locales causales de 1.024 tokens |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (capas locales de 1.024 tokens; contexto global no especificado) |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y código del repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

munku es un merge por promedio igual (0,50/0,50, en fp32 sobre todos los tensores) de plantwaterer/eshbar-lulilla y un fine-tune completo denominado FS1F, inicializado desde google/gemma-4-31B-it (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`) con el vision tower congelado. La arquitectura subyacente es la de Gemma 4 31B: un transformer multimodal con capas de atención completa bidireccional dentro de un prompt y capas de ventana deslizante causales de 1.024 tokens. El entrenamiento de FS1F consistió en 6.011 actualizaciones con batch global 64, equivalentes a una pasada sobre 384.663 preguntas (`pack_tokens = 8.192`, semilla 0), con AdamW fusionado en fp32 (betas 0,9/0,95, weight_decay 0,0, clip 1,0), LR pico 2,5e-6, warmup de 100 pasos y decaimiento coseno hasta 0,1 del pico.

La innovación técnica principal no está en el entrenamiento sino en el motor de inferencia: `munku:Engine` se ejecuta en proceso desde el repositorio, con ficheros de engine, head, store y executor fijados por MD5 en `PINS.json` y comprobados al cargar. La inferencia usa bf16, atención de documento empaquetada y, para peticiones bajo un límite de longitud, promedia la respuesta sobre 4 órdenes de opciones. Las elecciones ordinarias usan el softmax de los logits de letra a temperatura T = 1,2786; las decisiones sí/no usan una posterior de Laplace integrada. El knowledge store y la ruta de respuestas ejecutadas (un store de estadísticas por país y un ejecutor de aritmética exacta escrito en Python) están desactivados en este modelo (`--option route=off`), de modo que toda respuesta proviene de la primera pasada. El entrenamiento de FS1F usó soft targets de eshbar-lulilla con peso 0,15 en 281.765 filas, soft targets de XiaomiMiMo/MiMo-V2.6-Pro-RL (MIT) en 5.354 filas (5.000 ítems PubMedQA con etiquetas artificiales y 354 ítems sintéticos de creencia) y claves de respuesta de SuperGPQA verificadas con Qwen/Qwen3-32B (Apache-2.0).

## Capacidades

- Generación de texto y razonamiento sobre preguntas de opción múltiple y decisiones binarias (sí/no).
- Toma de decisiones con calibración específica: softmax de logits a temperatura fija y posterior de Laplace para binarias.
- Procesamiento de imagen y texto (pipeline image-text-to-text; vision tower congelado durante el fine-tune).
- Respuesta promediada sobre 4 órdenes de opciones para peticiones cortas, lo que reduce la sensibilidad al orden.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: knowledge store y ejecutor de aritmética exacta presentes en el engine pero desactivados en este modelo.

## Casos de uso

- Evaluación automática de exámenes tipo test: el modelo está entrenado y calibrado para responder preguntas de opción múltiple (SuperGPQA, PubMedQA), promediando sobre 4 órdenes de opciones, lo que lo hace adecuado para corregir o generar respuestas en bancos de preguntas académicas.
- Clasificación y triaje de decisiones binarias: la posterior de Laplace integrada permite obtener decisiones sí/no con incertidumbre cuantificada, útil en flujos de aprobación o verificación.
- Investigación sobre calibración de modelos: el repositorio documenta temperatura, posterior y promedio de órdenes, lo que facilita reproducir y auditar experimentos de calibración en decisiones.
- Preguntas sobre conocimiento factual estructurado: aunque el store está desactivado, el modelo conserva capacidad de responder preguntas factuales de la primera pasada, útil para tareas de QA sin necesidad de ejecución de código.
- Análisis de documentos con imagen y texto: al mantener el vision tower de Gemma 4, puede procesar entradas multimodales en tareas de decisión sobre contenido visual.
- Benchmarking interno de modelos de decisión: sirve como referencia reproducible (con `PINS.json` y engine propio) para comparar contra otros modelos del Decision Index en el mismo pipeline.
- Prototipado de pipelines de decisión con verificación de integridad: la comprobación MD5 de ficheros al cargar permite desplegar el modelo en entornos donde se exige trazabilidad de artefactos.

## Benchmarks y rendimiento

| Benchmark | munku | eshbar-lulilla | Fine-tune FS1F solo |
|---|---|---|---|
| Decision Index 0.4.1, Full score | 71,25 (rank 11) | 70,30 | no disponible |
| Decision Index, same-skill | 67,40 (rank 11) | no disponible | no disponible |
| Decision Index, new-domain | 60,57 (rank 12) | no disponible | no disponible |
| Public suite score | 71,10 (rank 24, self-run) | 70,27 | no disponible |
| Prefijo público fijo (31.198 filas) | 71,34 | 70,39 | 70,50 |

Datos de latencia (una RTX PRO 6000 Blackwell, muestra de 1.000 peticiones, una a la vez, `--option route=off`): mediana 291 ms, media 652 ms, p80 871 ms, p95 1.848 ms. En una segunda muestra de 1.000 preguntas retenidas: mediana 192 ms, media 267 ms, p80 292 ms. No se incluyen carga del modelo ni warm-up (hasta unos tres minutos).

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 75 GB en bf16 (pesos de 62 GB).
- GPU recomendadas: una RTX PRO 6000 (96 GB) es suficiente; cabe en una única GPU de 80 GB o superior (A100 80 GB, H100 80 GB) siempre que se cumpla el mínimo de 75 GB.
- Consumer GPU: no cabe en ninguna GPU de consumo actual (RTX 4090 24 GB, RTX 5090 32 GB) en bf16.
- Opciones de despliegue: el motor propio `munku:Engine` del repositorio, invocado mediante `python -m decision_index run --engine munku:Engine`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana 291 ms y p95 1.848 ms en la muestra pública de 1.000 peticiones; el ejecutor incluye kernel precompilado para sm_75 a sm_120.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index Full | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| munku | 31,27 B | no disponible | 71,25 | Apache-2.0 | Hugging Face |
| plantwaterer/eshbar-lulilla | no disponible | no disponible | 70,30 | no disponible | Hugging Face |
| google/gemma-4-31B-it | 31 B (aprox.) | no disponible | no disponible (base sin ajuste) | no disponible | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Pro-RL | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de MMLU, HumanEval o GSM8K en la información proporcionada para establecer comparaciones adicionales.

## Limitaciones y advertencias

- El modelo requiere un motor propio (`munku:Engine`) y no se puede cargar con `transformers` de forma estándar; el flujo de uso está acoplado a `decision_index` y a `PINS.json`.
- El knowledge store y la ruta de respuestas ejecutadas están desactivados: toda respuesta proviene de la primera pasada, sin verificación aritmética ni consulta a la tabla de estadísticas.
- El promedio de respuestas sobre 4 órdenes de opciones solo se aplica a peticiones bajo un límite de longitud; no se especifica el límite exacto.
- El vision tower quedó congelado durante el fine-tune, por lo que las capacidades visuales no se han ajustado específicamente.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad fuera del suite de decisión; el modelo está optimizado para opción múltiple, no para generación abierta verificada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Restricciones de licencia: los pesos y el código son Apache-2.0, pero `store_table.json` es CC BY-SA 4.0 (con datos de Our World in Data CC BY 4.0 y V-Dem CC BY-SA 4.0) y el ejecutor deriva de LOOM (Apache-2.0, modificado); es necesario conservar atribuciones y avisos.
- Para producción: se exige una GPU de al menos 75 GB, lo que descarta hardware de consumo; la carga y el warm-up pueden tardar hasta unos tres minutos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/munku
- Modelo base eshbar-lulilla: https://huggingface.co/plantwaterer/eshbar-lulilla
- Modelo base Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Modelo base haimation: https://huggingface.co/plantwaterer/haimation
- Soft targets MiMo-V2.6-Pro-RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Verificador Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Board Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Kit decision-index: apolinario/decision-index (commit 9eb2dbe2a358004c8782c66e40a83ac07b953fec)
- Ejecutor LOOM: https://github.com/mkturkcan/Loom
