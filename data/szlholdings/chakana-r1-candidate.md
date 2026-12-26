# SZLHOLDINGS/chakana-r1-candidate

## Resumen

`chakana-r1-candidate` (nombre de visualización "Rikch'aq", en quechua) es un adaptador LoRA publicado por SZLHOLDINGS para el modelo de embeddings Qwen/Qwen3-Embedding-0.6B. Su tarea declarada es `feature-extraction`: producción de representaciones vectoriales de texto, no generación de lenguaje. Se trata de un artefacto de la "línea I3" de la familia Rikch'aq, publicado el 26 de noviembre de 2026 y actualizado el 21 de diciembre del mismo año, con etiquetas de auditoría interna (`szl-kind:adapter`, `szl-audit:2026-12-21`).

El modelo resuelve, en principio, la adaptación del encoder de Qwen3 para una tarea de extracción de características definida por su autor. Sin embargo, la model card no documenta la tarea objetivo, el corpus de entrenamiento ni ninguna evaluación de calidad: explícitamente indica "no quality claims made on this card". El único dato medido procede de un fichero de recibo (`model_receipt.json`) que registra 200 pasos de entrenamiento, una pérdida inicial de 17,5, mínima de 0,020 y final de 0,102, con un tiempo de ejecución de 160,9 s sobre una sola GPU.

Su relevancia es limitada y de tipo experimental: con 48 descargas y 0 "likes", y un tamaño de repositorio de 0,0 GB, el artefacto debe considerarse un candidato de laboratorio, no un modelo listo para producción. No obstante, ilustra una práctica interesante de trazabilidad: la publicación de recibos de entrenamiento verificables junto al adaptador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (PEFT) sobre Qwen/Qwen3-Embedding-0.6B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se suelen fusionar o aplicar sobre el modelo base en BF16/FP16, pero no hay datos publicados) |
| Idiomas soportados | Inglés (`en`) según el YAML de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA en formato PEFT; libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (`r16 resume`, según la model card) entrenado sobre la base Qwen/Qwen3-Embedding-0.6B, un encoder de 0,6 mil millones de parámetros del catálogo Qwen3 orientado a embeddings. No se documenta la asignación de módulos (por ejemplo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`), ni el alpha, ni el dropout del adaptador. La model card menciona un "estate training volume harvest (w33 wave, r16 resume)" sin detallar la composición del dataset, el número de tokens ni si hubo etapas de preferencia o instrucción.

El único registro cuantitativo es el recibo `model_receipt.json`, que consigna: `state=ok`, `steps=200`, `loss_first=17.500911712646484`, `loss_min=0.020283243060111998`, `loss_last=0.10223264694213867`, `runtime_s=160.9` y `gpu=1`. La secuencia muestra una convergencia rápida entre el paso inicial y el final (la pérdida final es aproximadamente el 1 % de la inicial, como indica el propio recibo), pero con una pérdida mínima muy inferior a la final, lo que puede sugerir oscilación en las últimas comprobaciones. No hay información sobre métricas de validación desacopladas del conjunto de entrenamiento.

## Capacidades

- Extracción de características textuales: genera embeddings de texto a partir del modelo base Qwen3-Embedding-0.6B y el adaptador LoRA, según el pipeline declarado `feature-extraction`.
- Longitud de contexto: no disponible (heredada del base, pero sin documentar en esta ficha).
- Idiomas: la ficha declara únicamente inglés.
- Razonamiento, generación de código, matemáticas o visión: no disponibles; el pipeline de la ficha es de extracción de características, no de generación.
- Tool calling y function calling: no disponible; no es una capacidad esperable en un modelo de embeddings.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan capacidades adicionales ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica interna: indexar documentación del propio "estate" SZLHOLDINGS con embeddings generados por el adaptador y recuperar por similitud coseno; el adaptador puede reorientar el espacio vectorial del encoder base hacia dominios internos.
- Clasificación de documentos por similitud de prototipos: construir prototipos por categoría y asignar nuevos documentos al prototipo más cercano, aprovechando la baja huella del encoder de 0,6 B.
- Deduplicación y agrupación de contenidos: agrupar pasajes casi idénticos con clustering sobre embeddings, útil en pipelines de ingesta de datos.
- Reranking de candidatos: usar la similitud de embeddings como etapa inicial de recuperación en un pipeline de búsqueda antes de un reranker más costoso.
- Evaluación de modelos de embeddings: el chequeo de recibos de entrenamiento y el adaptador `r16` sirven como banco de pruebas para experimentar con técnicas de ajuste de embeddings y registrar resultados de forma auditable.
- Filtrado de contaminación en conjuntos de entrenamiento: comparar embeddings de candidatos de entrenamiento con embeddings de conjuntos de evaluación para detectar solapamiento antes de entrenar modelos generativos.
- Exploración de investigaciones de interpretabilidad: analizar qué dirección del espacio de embeddings desplaza el adaptador respecto al base, mediante análisis de componentes principales sobre pares de vectores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente "no quality claims made on this card" y el recibo solo contiene pérdida de entrenamiento, pasos y tiempo de ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros no está verificado y el tamaño del repositorio es de 0,0 GB (típico de un adaptador LoRA de rango 16, con pesos del orden de decenas de MB). La VRAM real de inferencia la determina el modelo base Qwen/Qwen3-Embedding-0.6B, cuyos requisitos deben consultarse en la ficha del base.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del base (0,6 B de parámetros), cabría esperar ejecución en GPU de consumo tipo RTX 3090/4090 o incluso RTX 3060 con cuantización, pero no hay medición publicada para este adaptador.
- Cabe en GPU de consumo: plausible por el tamaño del base, sin cifra oficial.
- Opciones de despliegue: `peft` (aplicación del adaptador sobre el modelo base); la model card no menciona vLLM, llama.cpp, Ollama ni TGI. Existen conversiones típicas de Qwen3 a GGUF, pero no se ha verificado la compatibilidad del adaptador LoRA con llama.cpp.
- Latencia y throughput: no disponibles. El recibo solo informa de 160,9 s para 200 pasos de entrenamiento en 1 GPU, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SZLHOLDINGS/chakana-r1-candidate` | No disponible (adaptador LoRA sobre base 0,6 B) | No disponible | Sin benchmarks | Apache-2.0 | Hugging Face, 48 descargas, 0 likes |
| `Qwen/Qwen3-Embedding-0.6B` | 0,6 B | No disponible en este documento (consultar ficha del base) | Métricas publicadas por Qwen, no referenciadas aquí | Apache-2.0 | Modelo de referencia oficial, ampliamente descargado |
| Adaptadores LoRA de la familia Rikch'aq | No disponible | No disponible | Sin benchmarks | Apache-2.0 | No disponible en la información proporcionada |

La comparación más honesta es con el propio modelo base: `chakana-r1-candidate` no aporta ninguna métrica que demuestre ventaja sobre Qwen3-Embedding-0.6B en la tarea de extracción de características. Otras alternativas de la categoría de embeddings de 0,6 B (por ejemplo, la familia BGE) no están documentadas en la información proporcionada y no se incluyen para no inventar datos.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evaluación de calidad, ni en recuperación, ni en clasificación, ni en clustering. Cualquier afirmación de precisión o mejora sobre el base carece de respaldo.
- El recibo de entrenamiento muestra una pérdida mínima (0,020) muy inferior a la final (0,102); esto puede indicar oscilación o sobreajuste a los últimos lotes, y no se acompaña de validación independiente.
- La model card desconocía la "relation" del adaptador con respecto al base (etiqueta UNKNOWN en YAML), lo que impide saber con certeza si el adaptador se entrenó para modificar la tarea o solo para adaptar un dominio concreto.
- El recuento de parámetros no está verificado; el tamaño del repositorio es de 0,0 GB. No se deben inferir pesos totales ni VRAM a partir de ello.
- El modelo declara solo idioma inglés; no hay información sobre comportamiento multilingüe.
- Licencia Apache-2.0: permite uso comercial con atribución, pero hereda las restricciones y avisos del modelo base Qwen3-Embedding-0.6B; hay que revisar la ficha del base.
- Riesgo de alucinación: no aplica de forma directa al ser un encoder de embeddings, pero sí el riesgo de similitudes espurias si el espacio vectorial se ha desplazado tras 200 pasos de ajuste sin validación.
- Estado de gobernanza: el propio autor lo etiqueta como "candidate" y con auditoría interna (`szl-audit:2026-12-21`); no hay evidencia de promoción a producción.
- Procedencia local: la model card indica que la ruta del modelo base estaba en un volumen local del "estate" y no en un ID de Hugging Face, lo que añade una capa de trazabilidad a verificar por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chakana-r1-candidate
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/chakana-r1-candidate/blob/c1acdc7d2086a6ec6176146f450ed4952a22160e/model_receipt.json
- Revisión referenciada en la auditoría de recibos: `c1acdc7d2086` (etiqueta de revisión c1acdc7d2086a6ec6176146f450ed4952a22160e)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
