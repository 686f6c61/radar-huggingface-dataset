# tinnel123/tinnel-jev-27b

## Resumen

tinnel-jev-27b es un modelo de decisión de 27.000 millones de parámetros desarrollado por el usuario tinnel123, construido como un ajuste fino sobre el backbone híbrido Qwen3.5-27B (Gated DeltaNet combinado con atención completa). A diferencia de un modelo generativo convencional, está diseñado para resolver preguntas de opción múltiple en un único pase forward: recibe un estado de consulta y un conjunto de opciones, y devuelve la opción seleccionada mediante una cabeza de lectura de código en FP32 con 255 ranuras.

El modelo se enmarca en la categoría que su autor denomina "System One", es decir, decisiones rápidas de un solo paso, y se evalúa con el kit Decision Index 0.3 sobre un conjunto de 37 benchmarks repartidos en cinco áreas (conocimiento y razonamiento, comprensión del lenguaje, recuperación y clasificación, herramientas y automatización, y artes y gusto humano). El pipeline declarado es text-classification y la arquitectura de atención es no causal completa.

Su relevancia radica en que ofrece una interfaz estandarizada (`/v1/systemone` vía HTTP o `model.system_one()` en Python) para tareas de selección entre opciones, con resultados publicados de forma reproducible en un dataset de Hugging Face. El repositorio ocupa 30,7 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención completa, con cabeza de lectura de código FP32 de 255 ranuras (formato `d3-code-readout-v1`); atención no causal completa |
| Parametros totales | 27B (heredados del backbone Qwen3.5-27B; no se detalla el recuento exacto tras el ajuste) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 para el backbone y FP32 para la cabeza de lectura) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-00001..00011.safetensors` en BF16 y `readout.safetensors` en FP32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un backbone híbrido que combina capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención completa. Sobre ese backbone, el autor añade una cabeza de lectura de código en FP32 con 255 ranuras que, en un único pase forward, proyecta el último token sobre los códigos de opción válidos y selecciona el máximo (`argmax`). La atención es no causal completa, lo que permite que cada token atienda a toda la secuencia de entrada.

El formato de inferencia `d3-code-readout-v1` implica que cada pregunta se resuelve en un solo pase forward, con códigos de opción de un solo token y sin truncamiento (0 truncados, 0 rechazados, 0 no soportados según la model card). Se aplica una temperatura de 1.02 y se permite un máximo de 255 opciones por pregunta; el promediado por permutaciones está desactivado. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Selección de opción múltiple en un único pase forward: dado un estado de consulta y un conjunto de opciones (hasta 255), devuelve la opción elegida mediante `argmax` sobre la cabeza de lectura.
- Clasificación de texto: el pipeline declarado es text-classification, orientado a tareas de decisión entre alternativas.
- Cobertura evaluada en cinco áreas: conocimiento y razonamiento, comprensión del lenguaje, recuperación y clasificación, herramientas y automatización, y artes y gusto humano.
- Interfaz HTTP dedicada: servidor `/v1/systemone` para integración remota.
- Uso directo vía `transformers` con `trust_remote_code=True` y el método `model.system_one(state=..., questions=...)`.
- Integración con el kit oficial Decision Index para evaluación reproducible.
- No se documentan capacidades de generación libre de texto, tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación estandarizada de modelos de decisión: permite ejecutar el kit Decision Index 0.3 sobre los 37 benchmarks y comparar la puntuación (73,79 de índice equilibrado) con la de otros modelos, gracias a la interfaz reproducible y al dataset de resultados publicado.
- Clasificación de tickets de soporte: el modelo puede recibir el texto de una incidencia y un conjunto de categorías predefinidas, y devolver la categoría asignada en un solo pase forward, lo que simplifica el pipeline de triaje.
- Enrutamiento de consultas en sistemas de recuperación: dado un estado de consulta y opciones de índice o colección, selecciona la ruta de recuperación adecuada, apoyándose en la puntuación de 72,42 en el área de recuperación y clasificación.
- Selección de herramienta o acción en automatización: con 88,71 de skill en el área de herramientas y automatización, puede elegir entre un conjunto acotado de acciones o herramientas en flujos de automatización, aunque no se documenta tool calling generativo.
- Moderación y etiquetado de contenido: clasificación de textos en categorías discretas (por ejemplo, tipo de contenido o nivel de riesgo) mediante opción múltiple, adecuada por su naturaleza de clasificador de un solo paso.
- Preguntas de opción múltiple en entornos educativos: resolución de cuestionarios con hasta 255 alternativas y sin truncamiento, útil para evaluación automática de exámenes tipo test.
- Investigación sobre atención híbrida: sirve como caso de estudio de un backbone Gated DeltaNet + atención completa adaptado a una tarea de decisión, con pesos y resultados públicos.

## Benchmarks y rendimiento

Resultados publicados por el autor con el kit Decision Index 0.3 (Text Public Suite), sobre 140.178 de 140.178 solicitudes puntuables (312.320 preguntas, 37 benchmarks, 0 errores):

| Metrica | Puntuacion |
|---|---:|
| Decision Index (Balanced Skill) | 73,79 |
| Balanced Raw | 80,21 |
| Breadth Skill | 73,32 |
| Solicitudes completadas | 140.178 / 140.178 |

| Area | Benchmarks | Skill | Raw |
|---|---:|---:|---:|
| Knowledge & Reasoning | 11 | 65,32 | 71,66 |
| Language Understanding | 9 | 77,89 | 84,36 |
| Retrieval & Classification | 6 | 72,42 | 79,24 |
| Tools & Automation | 5 | 88,71 | 90,12 |
| Arts & Human Taste | 6 | 60,56 | 75,38 |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 30,7 GB en el repositorio (backbone BF16 más cabeza de lectura FP32), por lo que se requiere al menos esa cantidad de memoria más el espacio para activaciones y el estado de atención no causal.
- GPU recomendadas: A100 80 GB o H100 para ejecución cómoda en BF16; una RTX 4090 (24 GB) no puede alojar el modelo completo en BF16 sin cuantización o descarga a CPU.
- Cabe en GPU de consumo: no en BF16 con los 24 GB habituales; se necesitaría cuantización, para la que no se documentan formatos disponibles.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, servidor propio `d3_server.py` (endpoint `/v1/systemone`) y el motor in-process del kit Decision Index; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica `batch_size=8` como ejemplo de configuración en la evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinnel-jev-27b | 27B | no disponible | Decisión de un solo pase (System One) sobre Qwen3.5-27B | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-27B (modelo base) | 27B | no disponible | Generación de texto híbrida Gated DeltaNet + atención completa | no disponible en la información | Hugging Face |
| Modelos de clasificación tipo BERT/RoBERTa | 0,1-0,4B | 512 tokens típicamente | Clasificación supervisada clásica | variable | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de decisión en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre ni razonamiento explícito, solo selecciona entre opciones predefinidas; no debe emplearse para tareas de generación.
- El límite de 255 opciones por pregunta restringe los escenarios con un espacio de decisión mayor.
- El rendimiento en conocimiento y razonamiento (65,32) y en artes y gusto humano (60,56) es notablemente inferior al de herramientas y automatización (88,71), lo que limita su uso en tareas de conocimiento general.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- El tamaño de 30,7 GB y la atención no causal completa implican requisitos de memoria elevados y un coste de cómputo cuadrático con la longitud de secuencia.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los archivos LICENSE y NOTICE.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y su evaluación procede únicamente del autor, sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinnel123/tinnel-jev-27b
- Dataset de resultados: https://huggingface.co/datasets/tinnel123/tinnel-jev-27b-results
- Repositorio de código y documentación: https://github.com/tinnel123666888/tinnel-jev-27b
- Kit Decision Index: https://github.com/apolinario/decision-index/commit/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
