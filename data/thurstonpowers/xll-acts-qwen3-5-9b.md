# thurstonpowers/xll-acts-qwen3.5-9b

## Resumen

XLL Acts es un modelo de lenguaje especializado en el análisis estructural de legislación estadounidense. Desarrollado por el usuario independiente thurstonpowers, se construye mediante ajuste fino supervisado sobre Qwen/Qwen3.5-9B y su tarea concreta es mapear el texto de una ley federal o estatal promulgada a un árbol JSON que representa su estructura jurídica: encabezados, secciones, apartados y disposiciones anidadas. Cada nodo del árbol etiqueta un rango de caracteres del transcript original, de modo que un renderizador puede marcar la estructura sin alterar el texto legal.

El modelo resuelve un problema específico de los pipelines documentales jurídicos: la conversión fiable de texto legal plano en una representación estructurada y verificable. Frente a aproximaciones genéricas, el modelo se ha entrenado con un contrato de salida estricto (`{"tree": [tag, start, end, attributes, children]}`) y un vocabulario de etiquetas cerrado definido en `OUTPUT_CONTRACT.json`, lo que permite validar automáticamente la salida y detectar desviaciones.

La relevancia actual del modelo reside en su rendimiento en el benchmark de Actas completas retenidas: el checkpoint por defecto (paso 8.080) coincide exactamente con 34 de 50 árboles federales y 28 de 50 estatales, y produce árboles con spans válidos en las 100 actas de prueba, con un F1 de nodos de 0,967 y un F1 de aristas padre de 0,953. El modelo tiene 9.409.813.744 parámetros, una ventana de contexto entrenada de 32.768 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B; pesos de lenguaje ajustados, pesos de visión congelados |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens entrenados, incluyendo la completion |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (orientado a legislación estadounidense en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Checkpoint por defecto | paso 8.080 (revisión `acts-8000-20261202`) |
| Dataset de entrenamiento | thurstonpowers/xll-acts-structure-indexed (revisión `acts-8000-20261202`) |
| Tamaño del repo | 75,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text. El ajuste fino se aplicó únicamente a los pesos de lenguaje, con pesos maestros en FP32 y cómputo en BF16; los pesos de visión permanecieron congelados. El entrenamiento se ejecutó durante dos épocas sobre 8.000 actas (4.000 federales y 4.000 estatales), con actas completas y unidades de entrenamiento mapeadas a la fuente, lo que supuso 16.158 ejemplos por época.

La innovación principal no está en la arquitectura sino en el contrato de salida y en la estrategia de datos. La salida es un árbol JSON con nodos de la forma `[tag, start, end, attributes, children]`, donde cada span cubre `transcript[start:end]` en puntos de código Unicode con fin exclusivo, y el nodo raíz `pLaw` abarca el acta completa. Existen dos perfiles de prompt: `PROMPT_TRAINED.txt` para el perfil federal y `PROMPT_STATE_REVISIONS.txt` para el perfil estatal, que marca texto insertado y eliminado con `ins` y `del`. La decodificación recomendada es greedy y con el modo de razonamiento (etiquetas think) desactivado. El transcript debe codificarse como un índice léxico sin pérdida y procesarse con el tokenizador del checkpoint.

## Capacidades

- Extracción de estructura legal: convierte el texto de un acta federal o estatal en un árbol JSON de estructura jurídica con etiquetas, spans y jerarquía padre-hijo.
- Mapeo de spans verificable: cada nodo referencia un rango exacto del transcript original en puntos de código Unicode, lo que permite renderizar la estructura preservando la redacción literal.
- Perfil federal: procesa actas federales completas con el prompt `PROMPT_TRAINED.txt`.
- Perfil estatal con revisiones: procesa actas estatales marcando inserciones y eliminaciones con `ins` y `del` mediante `PROMPT_STATE_REVISIONS.txt`.
- Salida con contrato cerrado: el vocabulario de etiquetas está definido en `OUTPUT_CONTRACT.json`, lo que facilita la validación automática.
- Procesamiento de actas completas: la ventana de 32.768 tokens permite abordar actas enteras en una sola pasada, incluyendo la completion.
- Generación de texto conversacional: heredada del modelo base, aunque no es el propósito del ajuste.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; de hecho, se recomienda desactivar el modo de razonamiento.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en legislación estadounidense.

## Casos de uso

- Estructuración de bases de datos legislativas: el modelo convierte actas federales y estatales en árboles JSON con spans verificables, lo que permite indexar secciones y disposiciones en un motor de búsqueda jurídico sin perder la referencia al texto original.
- Renderizado con marcado estructural: un renderizador puede usar los nodos `[tag, start, end, ...]` para resaltar encabezados, secciones y apartados anidados sobre el transcript literal, manteniendo intacta la redacción oficial.
- Difusión de revisiones estatales: con el perfil `PROMPT_STATE_REVISIONS.txt`, el modelo marca texto insertado y eliminado, lo que resulta adecuado para comparar versiones de una ley estatal y generar vistas de cambios normativos.
- Validación y control de calidad documental: al disponer de un contrato de salida cerrado y de un benchmark con árboles de referencia, el modelo puede integrarse en un pipeline que rechace salidas fuera del vocabulario o con spans inválidos.
- Extracción de metadatos jurídicos: los atributos de cada nodo permiten poblar campos estructurados (título de sección, jerarquía, identificadores) para alimentar sistemas de gestión documental legal.
- Procesamiento por lotes de corpus legislativos: con decodificación greedy y contexto de 32.768 tokens, es viable procesar lotes de actas completas en pipelines offline, priorizando la reproducibilidad del checkpoint fijado (`acts-8000-20261202`).
- Asistencia a la investigación jurídica computacional: los árboles generados sirven como base para análisis de estructura normativa, estudios de técnica legislativa o entrenamiento de modelos auxiliares.

## Benchmarks y rendimiento

El autor publica un benchmark de actas completas retenidas con 100 actas: 50 federales y 10 de cada uno de Massachusetts, Minnesota, Carolina del Norte, Washington y Wisconsin. Todos los modelos recibieron el mismo prompt.

| Modelo | Árboles con spans válidos / 100 | Federal exacto / 50 | Estatal exacto / 50 | F1 de nodos | F1 de aristas padre |
|---|---:|---:|---:|---:|---:|
| XLL Acts, paso 8.080 | 100 | 34 | 28 | 0,967 | 0,953 |
| XLL Acts, paso 5.480 | 80 | 34 | 0 | 0,536 | 0,477 |
| Sol 6.2 | 0 | 0 | 0 | 0,000 | 0,000 |

El match exacto compara el árbol predicho completo con una referencia derivada de la fuente. El F1 de nodos y de aristas padre se promedia por acta, puntuando como cero las salidas fallidas. En el caso de Sol 6.2, 98 respuestas usaron etiquetas fuera del vocabulario XLL y dos devolvieron JSON malformado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9.409.813.744 parámetros, en BF16 se requieren aproximadamente 18,8 GB solo para pesos, más memoria para el contexto de hasta 32.768 tokens; en FP32 serían unos 37,6 GB.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una A100 de 40 GB o 80 GB, una H100 o una L40S son opciones razonables para BF16 con contexto completo.
- GPU de consumo: una RTX 4090 (24 GB) podría alojar los pesos en BF16 con margen limitado, dependiendo de la longitud del acta y de la implementación; en cuantización de 8 bits o inferior el margen aumenta, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repo usa la librería transformers y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni versiones GGUF.
- Latencia y throughput: no disponibles. La decodificación greedy con razonamiento desactivado y contexto de 32.768 tokens condiciona los tiempos; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL Acts (paso 8.080) | 9,41 mil millones | 32.768 tokens | 100/100 árboles válidos; 34/50 federal exacto; 28/50 estatal exacto; F1 nodos 0,967 | Apache 2.0 | Hugging Face |
| XLL Acts (paso 5.480) | 9,41 mil millones | 32.768 tokens | 80/100 árboles válidos; 34/50 federal exacto; 0/50 estatal exacto; F1 nodos 0,536 | Apache 2.0 | Hugging Face (revisión `acts-20261118`) |
| Sol 6.2 | no disponible | no disponible | 0/100 árboles válidos; 0/50 federal exacto; 0/50 estatal exacto; F1 nodos 0,000 | no disponible | no disponible |

No se dispone de comparaciones con otros modelos especializados en estructuración legislativa en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental; no hay garantías de robustez fuera del dominio de actas estadounidenses.
- Cobertura estatal limitada: el benchmark estatal cubre solo cinco estados (Massachusetts, Minnesota, Carolina del Norte, Washington y Wisconsin); el rendimiento en otras legislaturas estatales no está evaluado.
- Match exacto incompleto: incluso el mejor checkpoint solo reproduce exactamente 34 de 50 árboles federales y 28 de 50 estatales; el resto requiere validación o corrección.
- Riesgo de salidas fuera de contrato: aunque el paso 8.080 produjo 100/100 árboles con spans válidos en el benchmark, el modelo puede generar etiquetas fuera del vocabulario o JSON malformado en entradas atípicas, como ocurrió con el modelo comparado.
- Dependencia del prompt y del tokenizador: el uso correcto exige el prompt del perfil correspondiente, la codificación del transcript como índice léxico sin pérdida y el tokenizador del checkpoint; desviarse de este protocolo degrada la salida.
- Modo de razonamiento: se recomienda desactivarlo; no se documenta su comportamiento con etiquetas think activas.
- Idiomas: no se documentan capacidades multilingües; el entrenamiento se centra en inglés jurídico estadounidense.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus son actas legislativas oficiales, con la distribución temática que ello implica.
- Alucinación: no se publican métricas específicas de fidelidad textual más allá del match exacto y el F1 de estructura; los spans deben validarse contra el transcript original.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene revisar antes de producción.
- Longitud: las actas que superen los 32.768 tokens, incluyendo la completion, quedan fuera de la ventana entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Revisión del checkpoint por defecto: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b/tree/acts-8000-20261202
- Revisión del checkpoint anterior: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b/tree/acts-20261118
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed
- Revisión del dataset: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed/tree/acts-8000-20261202
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
