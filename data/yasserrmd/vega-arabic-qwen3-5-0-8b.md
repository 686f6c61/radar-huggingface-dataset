# yasserrmd/vega-arabic-qwen3.5-0.8b

## Resumen

vega-arabic-qwen3.5-0.8b es un modelo de decisión tipada para árabe desarrollado por el usuario yasserrmd sobre el lector congelado Qwen/Qwen3.5-0.8B. No es un modelo generativo: responde a tres preguntas tipadas sobre un tuit árabe en una sola lectura (sentimiento con opciones positivo/negativo/neutro, sarcasmo como probabilidad booleana y dialecto entre msa, egyptian, gulf y levantine). El resultado de cada pregunta incluye una probabilidad calibrada.

El modelo pertenece al ecosistema vegaml y se distribuye como un artefacto autónomo y fusionado: el adaptador LoRA afinado se integra en `engine.safetensors`, la calibración en `vega_config.json` y el lector Qwen3.5-0.8B (pesos, configuración y tokenizador) se empaqueta en `backbone/`. Esto permite ejecutarlo completamente offline o en entornos aislados sin descargas adicionales. El repositorio ocupa 1,9 GB.

Su relevancia radica en el enfoque de "decisiones tipadas" con calibración explícita: en lugar de generar texto libre, el motor vega-U resuelve sobre una respuesta con probabilidad calibrada, lo que facilita su integración en pipelines de clasificación y su auditoría. Está entrenado y evaluado sobre el corpus ArSarcasm-v2 y otros conjuntos de árabe dialectal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector transformer congelado (Qwen3.5-0.8B) más motor de decisión vega-U; no generativo |
| Parametros totales | 0,8 mil millones (lector base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`engine.safetensors` más `backbone/` con pesos, config y tokenizador) |

## Arquitectura y entrenamiento

El sistema combina un lector transformer congelado (Qwen3.5-0.8B) con el motor de física de decisión vega-U. El lector procesa el tuit y el motor resuelve una respuesta tipada por pregunta, devolviendo en cada caso una probabilidad calibrada. El ajuste fino se realizó mediante LoRA sobre el lector, y dicho adaptador se fusiona posteriormente en `engine.safetensors`; la calibración se almacena en `vega_config.json`. El modelo se distribuye como un único artefacto fusionado con el backbone incluido.

El entrenamiento se apoyó en el dataset iabufarha/ArSarcasm-v2. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el esquema de decisión tipada con calibración (ECE reportado) y el empaquetado autónomo que permite ejecución offline. El modelo responde a las preguntas definidas en `arabic_questions.json`; el ajuste fusionado se aplica también a otras preguntas, aunque para tareas no relacionadas se recomienda el motor estándar nandakishorm/vega-U.

## Capacidades

- Clasificación de sentimiento en tuits árabes (positivo, negativo, neutro) con probabilidad calibrada.
- Detección de sarcasmo como probabilidad booleana.
- Identificación de dialecto árabe entre msa, egyptian, gulf y levantine.
- Respuesta a múltiples preguntas tipadas en una sola lectura del texto.
- Salida con probabilidades calibradas (ECE reportado por pregunta).
- Ejecución completamente offline o en entornos aislados (air-gapped).
- No genera texto libre; es un modelo de decisión, no de generación.
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Moderación de contenido en redes sociales: clasificar en tiempo real el sentimiento y el dialecto de tuits árabes para enrutar contenido sensible, aprovechando la salida con probabilidad calibrada para fijar umbrales de revisión humana.
- Análisis de opinión regional: segmentar comentarios por dialecto (gulf, egyptian, levantine, msa) y medir sentimiento por región, útil para estudios de mercado en países del Golfo y Levante.
- Detección de sarcasmo en atención al cliente: identificar respuestas sarcásticas en canales de soporte en árabe para priorizar la revisión manual y evitar malinterpretar la intención del usuario.
- Monitorización de reputación de marca: procesar grandes volúmenes de menciones en árabe y agregar sentimiento calibrado por dialecto para paneles de analítica.
- Enriquecimiento de datasets: etiquetar corpus de tuits árabes con sentimiento, sarcasmo y dialecto de forma automática y auditable, gracias a las probabilidades calibradas.
- Despliegue en entornos aislados: al ser un artefacto autónomo con backbone incluido, puede ejecutarse en infraestructura sin acceso a red, como organismos públicos o entornos de investigación restringidos.
- Filtrado previo en pipelines de NLP: usar las decisiones tipadas como etapa de preprocesado antes de modelos generativos o de resumen, reduciendo coste computacional.

## Benchmarks y rendimiento

Resultados en el split de test oficial de ArSarcasm-v2 (2988 tuits), comparando el motor base vega-U zero-shot con el modelo fusionado:

| Pregunta | n | base acc | base macro-F1 | base ECE % | merged acc | merged macro-F1 | merged ECE % |
|---|---|---|---|---|---|---|---|
| sentiment | 2988 | 0.309 | 0.281 | 33.31 | 0.648 | 0.585 | 4.34 |
| sarcasm | 2988 | 0.725 | 0.420 | 2.57 | 0.717 | 0.680 | 5.23 |
| dialect | 2986 | 0.771 | 0.221 | 19.09 | 0.583 | 0.334 | 5.59 |

Slice de dialecto del Golfo del test (319 tuits):

| Pregunta | n | base acc | base macro-F1 | base ECE % | merged acc | merged macro-F1 | merged ECE % |
|---|---|---|---|---|---|---|---|
| sentiment | 319 | 0.370 | 0.280 | 28.86 | 0.583 | 0.543 | 5.36 |
| sarcasm | 319 | 0.821 | 0.451 | 11.31 | 0.762 | 0.688 | 5.89 |
| dialect | 319 | 0.006 | 0.006 | 56.06 | 0.191 | 0.080 | 30.62 |

Comparación con otros sistemas en cinco conjuntos de test (mejor valor en negrita según la model card):

| Sistema | ArSarcasm sentiment acc | ArSarcasm sarcasm F1 | ArSarcasm dialect F1 | QADI dialect F1 | QADI UAE tagged Gulf | iSarcasmEval F1 | iSarcasmEval F1-sarcastic | AJGT acc | HARD acc |
|---|---|---|---|---|---|---|---|---|---|
| vega-arabic Jais-3-0.9B | **0.690** | **0.712** | 0.397 | **0.371** | 0.542 | **0.688** | **0.472** | **0.922** | 0.850 |
| vega-arabic Qwen3.5-4B | 0.685 | 0.709 | **0.399** | 0.310 | 0.349 | 0.679 | 0.448 | 0.902 | 0.840 |
| vega-arabic Qwen3.5-0.8B (este modelo) | 0.648 | 0.679 | 0.335 | 0.264 | 0.328 | 0.645 | 0.392 | 0.825 | 0.816 |
| laya-ara | 0.460 | 0.632 | 0.172 | 0.281 | **0.578** | 0.578 | 0.252 | 0.810 | 0.797 |
| laya-multilingual | 0.505 | 0.524 | 0.216 | 0.239 | 0.406 | 0.496 | 0.076 | 0.790 | 0.773 |
| Qwen3.5-4B, prompted | 0.487 | 0.428 | 0.299 | 0.251 | 0.234 | 0.323 | 0.281 | 0.771 | **0.879** |
| Jais-3-0.9B, prompted | 0.675 | 0.515 | 0.175 | 0.091 | 0.000 | 0.501 | 0.274 | 0.900 | 0.710 |

Conjuntos de test empleados: ArSarcasm-v2 (2988 tuits), QADI (2632 tuits, 14 países, sin MSA en las etiquetas oro), iSarcasmEval árabe tarea A (1400 tuits, 14 % sarcásticos), AJGT (1799 tuits jordanos) y HARD (2000 reseñas de hoteles).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un lector de 0,8 mil millones de parámetros en precisión completa (fp16) el peso ronda los 1,6 GB, y el repositorio completo ocupa 1,9 GB.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs de consumo con suficiente memoria.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del lector (0,8B), aunque no se especifican modelos concretos.
- Opciones de despliegue: la librería vegaml mediante `vegaml.load()`; compatible con ejecución offline copiando la carpeta descargada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vega-arabic-qwen3.5-0.8b (este) | 0,8B | no disponible | Decisión tipada calibrada (sentimiento, sarcasmo, dialecto) | apache-2.0 | Hugging Face |
| vega-arabic Qwen3.5-4B | 4B | no disponible | Decisión tipada calibrada | no disponible | Hugging Face (mismo autor) |
| vega-arabic Jais-3-0.9B | 0,9B | no disponible | Decisión tipada calibrada | no disponible | Hugging Face (mismo autor) |
| laya-ara | no disponible | no disponible | Clasificación árabe afinada | no disponible | Hugging Face |
| Qwen3.5-4B prompted | 4B | no disponible | Prompting directo sin ajuste | no disponible | Hugging Face |

En rendimiento, el modelo de 0,8B queda por debajo de las variantes de 4B y Jais-3-0.9B del mismo autor en la mayoría de métricas, pero supera a laya-ara y laya-multilingual en sentimiento y sarcasmo de ArSarcasm, y a los modelos prompteados en varias columnas.

## Limitaciones y advertencias

- No es un modelo generativo: solo responde a las preguntas tipadas definidas; no produce texto libre.
- La precisión de dialecto puede caer por debajo del motor base en el conjunto completo: el motor base etiqueta casi todo como MSA (77 % del test), lo que infla la accuracy y penaliza el macro-F1; el macro-F1 es la métrica más justa para dialecto.
- En el slice del Golfo, la precisión de dialecto es baja (0,191 de accuracy, 0,080 de macro-F1, ECE del 30,62 %), lo que indica calibración deficiente en ese subconjunto.
- El sentimiento en el slice del Golfo también es limitado (0,583 de accuracy).
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a decisiones mal calibradas; conviene usar umbrales sobre las probabilidades.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: solo árabe; longitud de contexto no disponible; el rendimiento depende del dialecto y del dominio (tuits y reseñas).
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias del lector base (Qwen3.5-0.8B) y de los datasets empleados.
- Para preguntas no relacionadas con las tres tareas, se recomienda el motor estándar nandakishorm/vega-U, ya que el ajuste fusionado se aplica a cualquier pregunta.
- El modelo fue creado y actualizado en noviembre de 2026; verificar la vigencia de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasserrmd/vega-arabic-qwen3.5-0.8b
- Lector base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Motor estándar vega-U: https://huggingface.co/nandakishorm/vega-U
- Repositorio vegaml: https://github.com/NandhaKishorM/vegaml
- Dataset ArSarcasm-v2: https://huggingface.co/datasets/iabufarha/ArSarcasm-v2
- QADI: https://github.com/qcri/QADI
- iSarcasmEval: https://github.com/iabufarha/iSarcasmEval
- AJGT: https://github.com/komari6/Arabic-twitter-corpus-AJGT
- HARD: https://github.com/elnagara/HARD-Arabic-Dataset
