# rob-x-ai/kai-decider-26b-inkling2-mini-GGUF

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión desarrollado por kroonen-ai (cuantizado y publicado en GGUF por rob-x-ai) que no genera texto libre, sino que lee un estado y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción. Se trata, por tanto, de un modelo de clasificación estructurada orientado a la toma de decisiones, no de un modelo conversacional al uso, pese a estar etiquetado como "conversational" en Hugging Face.

El modelo cuenta con 26.070.385.152 parámetros totales (aproximadamente 26 mil millones) y se distribuye en formato GGUF para su uso con llama.cpp y Ollama. La ficha que nos ocupa corresponde a la cuantización de un modelo base en bf16, e incluye dos archivos: Q8_0 (27,8 GB) y Q4_K_M (17,5 GB). El repositorio ocupa 45,3 GB en total.

Es relevante ahora porque propone una interfaz de decisión tipada (`systemone`) servida directamente por Ollama v0.40.21 o posterior y llama.cpp b12973 o posterior a través del endpoint `POST /v1/systemone`, sin necesidad de Modelfile. El modelo base obtiene una puntuación de decisión de 81,79 en el conjunto de test reservado, frente a 73,56 de su modelo base, según los datos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión; el autor no detalla la arquitectura interna) |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de llama-server (`-c 65536`); no se confirma como máximo oficial |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (los dos archivos publicados) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other" con nombre propio; enlace en el repo) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (no se especifica si es transformer denso, MoE o híbrido). Lo que sí se documenta es su función: el modelo lee un estado y preguntas tipadas de tres clases (`choice`, `noul`, `score`) y devuelve una probabilidad por opción. Cada archivo GGUF incluye la plantilla de decisión (`tokenizer.chat_template.systemone`) y las claves `decision.*`, con temperaturas por tipo: `choice` 0,979, `noul` 0,882 y `score` 1,07.

Sobre el entrenamiento, la model card remite íntegramente a la del modelo base (kroonen-ai/kai-decider-26b-inkling2-mini) para datos, exposición a benchmarks y licencia. Sí se documenta con detalle el proceso de descontaminación: antes del entrenamiento, cada fila se comprobó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y todo el Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y coincidencia de cualquier secuencia de 13 palabras; se descartaron 45.385 filas. Se advierte, no obstante, de solapamiento a nivel de fuente con datasets como BANKING77, CLINC150, ARC, MedQA o xLAM, por lo que las puntuaciones en esos benchmarks no son zero-shot a nivel de dataset.

## Capacidades

- Clasificación de decisión estructurada: responde preguntas de tipo `choice` (elegir entre opciones con criterios), `noul` (sí/no) y `score` (puntuación), devolviendo probabilidades por opción.
- Procesamiento de estados largos: validado con trazas de agente extensas en el conjunto Typed Decisions (200 preguntas).
- Servido nativo por endpoint `POST /v1/systemone` en Ollama y llama.cpp, sin Modelfile.
- Integración con `pipeline("decision")` de transformers sobre los pesos bf16 del modelo base.
- Idiomas: únicamente inglés.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la propia model card muestra un ticket de facturación con una pregunta `noul` (¿se solicita reembolso?) y una `choice` (¿qué equipo lo gestiona: billing, shipping o tech?), devolviendo probabilidad por equipo.
- Clasificación de intención sobre conjuntos cerrados de etiquetas: los benchmarks del Decision Index usan BANKING77 (77 opciones) y CLINC150 (151 opciones), lo que refleja su idoneidad para enrutamiento de intenciones con muchos candidatos.
- Moderación y análisis de sentimiento: los benchmarks BEV cubren detección de spam, sentimiento, emoción y moderación, tareas que el modelo puede abordar como decisión tipada.
- Verificación de afirmaciones y detección de alucinaciones: los benchmarks HoVer y RAGTruth (a nivel de respuesta) indican uso en verificación factual y control de calidad de respuestas generadas por otros sistemas.
- Preferencia y calidad de respuestas: los benchmarks basados en HelpSteer2 y UltraFeedback sugieren su uso como evaluador de calidad en pipelines de RLHF o selección de respuestas.
- Razonamiento lógico y espacial: los benchmarks RuleTaker/ProofWriter y SpartQA apuntan a tareas de inferencia lógica y espacial planteadas como decisión.
- Decisión sobre trazas de agente: el conjunto Typed Decisions usa estados consistentes en trazas largas de agente, lo que permite usarlo como árbitro de decisiones en sistemas multi-paso.

## Benchmarks y rendimiento

Los datos publicados en la model card del GGUF son los siguientes:

| Benchmark / metrica | Resultado |
|---|---|
| Decision score (bf16, test reservado) | 81,79 |
| Decision score del modelo base (bf16) | 73,56 |
| Acuerdo top-option GGUF Q8_0 vs bf16 en OpenDecisions (40) | 100% (gap medio 0,003) |
| Acuerdo top-option GGUF Q8_0 vs bf16 en JevBench (40) | 100% (gap medio 0,009) |
| Acuerdo GGUF Q8_0 vs bf16 en Typed Decisions (200) | 94% (gap medio 0,035, máximo 0,19) |
| Precisión en Typed Decisions (GGUF vs bf16) | 0,675 vs 0,670 |

El autor advierte de que el GGUF se desvía más del modelo bf16 en entradas largas que otros archivos de sus otras publicaciones. El desglose por familia de benchmarks, los benchmarks públicos y los límites se remiten a la model card del modelo base.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 27,8 GB y el Q4_K_M 17,5 GB; a ellos hay que sumar la memoria de contexto (el ejemplo usa 65.536 tokens con `-ngl 999`).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, Q8_0 requiere GPUs de 32 GB o más (A100 40 GB, H100, RTX 5090/A6000 de 48 GB); Q4_K_M encaja en GPUs de 24 GB (RTX 4090, A6000 24 GB) con contexto moderado.
- GPU de consumo: Q4_K_M es viable en RTX 4090 (24 GB) y, con contexto reducido, en GPUs de 24 GB; Q8_0 no cabe en GPUs de consumo de 24 GB.
- Despliegue: llama.cpp (llama-server, b12973 o posterior) y Ollama (v0.40.21 o posterior); también transformers con `pipeline("decision")` sobre los pesos bf16 del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, el propio autor compara contra su modelo base:

| Modelo | Parametros | Contexto | Decision score | Licencia | Formato |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini (GGUF, este) | 26B | 65.536 (ejemplo) | 81,79 (bf16) | muse-spark-open | GGUF |
| kroonen-ai/kai-decider-26b-inkling2-mini (base) | 26B | no disponible | 73,56 | no disponible | safetensors (bf16) |

Alternativas de la misma categoría (modelos de decisión o clasificación estructurada): no disponible.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- No es un modelo generativo: no produce texto libre ni código; su salida son probabilidades sobre opciones predefinidas.
- Deriva de cuantización: en entradas largas (trazas de agente), el GGUF Q8_0 se aleja del bf16 (94% de acuerdo, gap máximo 0,19), lo que puede alterar decisiones en contextos extensos.
- Solapamiento de fuentes en benchmarks: aunque se eliminaron 45.385 filas duplicadas, el mix de entrenamiento comparte datasets con benchmarks como BANKING77, CLINC150, ARC, MedQA o xLAM; las puntuaciones en esos benchmarks no son zero-shot a nivel de dataset.
- Estado vacío: Ollama rechaza `"state": ""`; llama-server lo acepta, lo que introduce diferencias de comportamiento entre backends.
- Licencia muse-spark-open: es una licencia "other" con nombre propio; deben revisarse sus términos en el archivo LICENSE-MUSE-SPARK-OPEN.md antes de uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible para este modelo de decisión; el propio modelo se usa en benchmarks de detección de alucinaciones (RAGTruth), no como generador.
- Datos de arquitectura, contexto máximo oficial y rendimiento de hardware no disponibles; conviene consultar la model card del modelo base antes de producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini#results
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
