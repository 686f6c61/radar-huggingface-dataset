# thurstonpowers/xll-bills-qwen3.5-9b

## Resumen

`thurstonpowers/xll-bills-qwen3.5-9b` es un fine-tune completo de `Qwen/Qwen3.5-9B` orientado a una tarea muy concreta: predecir árboles de estructura legal en forma de JSON con desplazamientos Unicode de base cero (`{"tree":[tag,start,end,attributes,children]}`) para proyectos de ley, resoluciones y memoriales de ámbito federal y estatal de Estados Unidos. Lo desarrolla el usuario de Hugging Face `thurstonpowers` dentro de un conjunto de cinco modelos de estructuración documental (Bills, Acts, Statutes, Regulations y Registers) que comparten exactamente el mismo contrato de entrada y salida, denominado `xll-indexed-structure-v1`.

El modelo no genera prosa legal ni XML: su salida es exclusivamente la estructura anotada, y un renderizador determinista recorta `source[start:end]` para reconstruir el documento sin deriva textual. El checkpoint publicado (`bills-standard-tree-20261231`) se entrena durante una época sobre 27.305 unidades de entrenamiento distribuidas en 21.398 familias, cubriendo el gobierno federal y 29 estados, con un vocabulario armonizado de 74 etiquetas estructurales.

La relevancia práctica es acotada pero clara: sustituye reglas heurísticas o parsers frágiles en pipelines de digitalización legislativa por un modelo que devuelve offsets exactos sobre el texto original, lo que permite verificabilidad total del resultado. Los pesos completos del Hub suman 9.409.813.744 parámetros y el repositorio ocupa 112,1 GB, ya que conserva varias releases fijadas y artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-9B`, revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`); multimodal image-text-to-text en el modelo base, con pesos de visión congelados durante el fine-tune |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens empleados en la evaluación; no se especifica la longitud máxima de entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`), según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y aplica un fine-tune completo (full fine-tune) congelando los pesos de visión. El entrenamiento consta de **1 época** sobre **27.305 unidades** y **21.398 familias** procedentes de legislación federal (`US`) y de **29 estados**; Connecticut queda excluido y cinco estados (`ID`, `ND`, `OR`, `UT`, `WY`) se mantienen estrictamente fuera de train/dev/test como holdout no visto. Se realizaron **5.461 actualizaciones del optimizador** con `accumulation=5`, `lr=5e-6`, **Adafactor factorizado en FP32** sobre los pesos de lenguaje en FP32 con cómputo en BF16 y `skipped_updates=0`.

El vocabulario estructural se armonizó a **74 etiquetas** (frente a 93 en versiones anteriores, que estaban fragmentadas). El contrato `xll-indexed-structure-v1` es idéntico en los cinco modelos XLL: mismo system prompt, mismo mensaje de usuario indexado (`{"profile":"xll-indexed-structure-v1","metadata":{...},"text_length":N,"indexed_text":"start:end|\"fragment\"\n...","observations":[]}`) y misma salida JSON compacta. Cada token no espacio y cada secuencia de salto de línea se lista con su offset `[start, end)` exacto; las posiciones no listadas son espacios ASCII (`0x20`). Los offsets de salida se refieren siempre al texto fuente original, no al mensaje indexado. La etiqueta `g` corresponde a GPO USLM, `u` a House USLM y `h` a XHTML. Aunque el formato de intercambio es común, cada género legal tiene sus propios pesos y su propio vocabulario de etiquetas.

## Capacidades

- Predicción de árboles de estructura legal con etiquetas anidadas y offsets Unicode absolutos de base cero, con intervalo final exclusivo.
- Procesamiento de documentos completos (cubriendo la fuente entera) y de fragmentos o chunks, donde completa el nodo raíz suministrado sin reabrir ancestros.
- Cumplimiento estricto de un contrato de salida JSON compacto, sin emitir prosa legal ni XML.
- Clasificación estructural sobre tres convenciones de marcado distintas: GPO USLM (`g`), House USLM (`u`) y XHTML (`h`).
- Generación de texto y conversación (`text-generation`, `conversational`) como capacidades heredadas del modelo base.
- Capacidad multimodal heredada del base (`image-text-to-text`, pipeline de origen del checkpoint), aunque los pesos de visión permanecen congelados y no hay evidencia de uso efectivo en esta tarea.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Digitalización de proyectos de ley federales: el modelo recibe el texto indexado con offsets y devuelve el árbol de secciones y subsecciones, que un renderizador convierte en XML verbatim sin deriva de texto. Es adecuado porque los offsets permiten validar automáticamente que cada fragmento recortado coincide carácter a carácter con la fuente.
- Normalización de corpus estatales heterogéneos: con 29 estados en entrenamiento y tres convenciones de marcado, permite unificar documentos procedentes de fuentes GPO, House USLM y XHTML en un único esquema de 74 etiquetas.
- Control de calidad de transcripciones existentes: comparar el árbol predicho por el modelo con el árbol de un documento ya marcado permite detectar secciones mal cerradas o jerarquías erróneas antes de publicar.
- Encadenamiento por chunks para documentos muy largos: el contrato define cómo completar un nodo raíz parcial sin reabrir ancestros, lo que habilita procesar leyes de gran extensión en segmentos con una ventana de 32.768 tokens.
- Recuperación estructurada para buscadores legales: los offsets por etiqueta permiten indexar secciones y subsecciones con límites exactos, mejorando la precisión de fragmentos devueltos en consultas semánticas o booleanas.
- Evaluación de generalización geográfica: el holdout estricto de cinco estados (`ID`, `ND`, `OR`, `UT`, `WY`) permite medir el comportamiento sobre legislación no vista durante el entrenamiento antes de ampliar cobertura.
- Integración en pipelines de CI documental: al emitir JSON compacto y determinista, la salida se puede comparar por diff contra una referencia almacenada para detectar regresiones tras actualizar el modelo.

## Benchmarks y rendimiento

Se publica una evaluación head-to-head de 466 casos (`bills-bench466-20261230-01`), ejecutada en Solo lectura sobre `spark1` con GPU NVIDIA GB10, decodificación BF16 greedy, contexto de 32.768 tokens, límite de 8.192 tokens de finalización, SDPA, guarda de repetición y fecha límite de lote de 1.200 s. Los casos inválidos, truncados por límite y agotados por tiempo permanecen en el denominador con cero crédito. Para la comparación, las salidas válidas del checkpoint anterior `bills-standard-tree-20261223` se proyectan mediante el mismo mapa determinista `harmonize_tree` aplicado a `30k-06`. Los valores numéricos de esa comparación no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos (9,41 mil millones de parámetros), más caché KV para 32.768 tokens de contexto.
- VRAM estimada en cuantizaciones de 8 bits: alrededor de 9,5 GB de pesos; en 4 bits, alrededor de 5 GB de pesos. No se publican cuantizaciones oficiales del modelo.
- GPU recomendadas: NVIDIA GB10 (usada en la evaluación publicada), así como A100 y H100 para despliegues con contexto completo y concurrencia.
- Cabe en GPU de consumo de gama alta (RTX 4090 de 24 GB) únicamente en BF16 con contexto reducido o en cuantizaciones de 8/4 bits; en tarjetas de 16 GB solo en 4 bits.
- Opciones de despliegue: `transformers` con SDPA como configuración documentada; el Hub marca el repositorio como `endpoints_compatible`. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Como referencia de la evaluación, el límite de lote fue de 1.200 s y el cap de finalización de 8.192 tokens, con decodificación greedy y guarda de repetición.

## Comparativa con modelos similares

No se dispone de resultados numéricos comparativos en la información proporcionada más allá de la referencia interna al checkpoint `bills-standard-tree-20261223`. Sí está documentada la relación con los otros cuatro modelos del mismo autor, que comparten el contrato `xll-indexed-structure-v1` pero se aplican a géneros legales distintos:

| Modelo | `document_type` | Release actual | Licencia | Contexto documentado |
|---|---|---|---|---|
| `xll-bills-qwen3.5-9b` | `legislation` | `bills-standard-tree-20261231` | Apache-2.0 | 32.768 en evaluación |
| `xll-acts-qwen3.5-9b` | `acts` | `acts-standard-tree-20261222` | no disponible en la información | no disponible |
| `xll-statutes-qwen3.5-9b` | `statutes` | `v3.0.0` | no disponible en la información | no disponible |
| `xll-regulations-qwen3.5-9b` | `regulations` | `v3.0.0` | no disponible en la información | no disponible |
| `xll-registers-qwen3.5-9b` | `registers` | `registers-standard-tree-20261224` | no disponible en la información | no disponible |

No se han identificado en la información disponible alternativas de terceros comparables para esta tarea de extracción de estructura legal.

## Limitaciones y advertencias

- Cobertura geográfica incompleta: el entrenamiento abarca el gobierno federal y 29 estados; Connecticut está excluido y cinco estados se reservan como holdout, por lo que el rendimiento en esas jurisdicciones no está garantizado.
- Dominio restringido: el modelo no genera ni resume texto legal, solo árboles de estructura. Cualquier uso fuera del contrato `xll-indexed-structure-v1` (incluidos prompts arbitrarios) queda fuera de lo garantizado por el autor.
- Idioma: la model card declara únicamente inglés (`en`); no hay evidencia de comportamiento en documentos en otras lenguas.
- Riesgo de salida inválida: la evaluación penaliza explícitamente casos inválidos, truncados por el límite de 8.192 tokens y agotados por tiempo, lo que indica que existen en la práctica y se contabilizan como fallos.
- Contexto efectivo condicionado: aunque se evaluó con 32.768 tokens, los documentos que exceden los 8.192 tokens de salida requieren partición en chunks y uso del modo de completado parcial del nodo raíz.
- Carga operativa del repositorio: la descarga ocupa 112,1 GB porque incluye releases anteriores fijadas y artefactos de entrenamiento, no solo los pesos del checkpoint actual.
- Adopción reducida: 98 descargas y 0 likes en el momento de la consulta, sin revisión externa publicada.
- Licencia Apache-2.0 sobre el checkpoint del autor, sujeta en cualquier caso a las condiciones del modelo base `Qwen/Qwen3.5-9B` y de los datos fuente (documentos legislativos de EE. UU.).
- No hay documentación de sesgos, tasas de alucinación estructural ni auditoría de errores por etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed
- Dataset, rama de la release: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed/tree/bills-standard-tree-20261231
- Rama de la release anterior (`bills-standard-tree-20261223`): https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b/tree/bills-standard-tree-20261223
- Rama legacy (`federal-state-20261118`): https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b/tree/federal-state-20261118
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía web y ejemplo de legislación: https://thurstonpowers.info/xll/legislation/
- Modelos hermanos: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b, https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b, https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b, https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b
- Datasets hermanos: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed, https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset, https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset, https://huggingface.co/datasets/thurstonpowers/xll-registers-dataset
- Guías web de los modelos hermanos: https://thurstonpowers.info/xll/acts/, https://thurstonpowers.info/xll/statutes/, https://thurstonpowers.info/xll/regulations/, https://thurstonpowers.info/xll/registers/
- Artefactos citados en la model card (rutas relativas al repo): `TRAINING_REPORT.json`, `training-manifest.json`, `PROMPT_TRAINED.txt`
