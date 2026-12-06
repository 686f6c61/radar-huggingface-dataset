# TheHuggerFacer/Aran-1

## Resumen

Aran-1 es un modelo de decisión de 395,5 millones de parámetros desarrollado por TheHuggerFacer. No es un modelo generativo al uso: su tarea es seleccionar la respuesta correcta entre un conjunto de opciones suministradas. Para ello combina un encoder bidireccional con una cabeza de flujo (*flow matching*) inicializada gaussianamente. Se trata del checkpoint original de decisión, previo a la extensión experimental de ranuras de razonamiento.

El modelo deriva de `tardellirs/crivo-400m` mediante ajuste fino y se distribuye bajo la librería `transformers` con código personalizado (`custom_code`). Está orientado a tareas de clasificación de texto, clasificación zero-shot y selección múltiple, y declara únicamente el idioma inglés.

Su relevancia radica en el nicho que ocupa: modelos pequeños (sub-500M) especializados en selección entre alternativas, un patrón útil para enrutamiento, evaluación automática y clasificación con candidatos dinámicos. El autor publica mediciones propias sobre tres conjuntos de evaluación (JevBench, DecideBench y referencias al Decision Index público), aunque advierte que no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional con cabeza de flow matching (Gaussian-initialized flow head) |
| Parametros totales | 395.497.964 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | tardellirs/crivo-400m |
| Pipeline | text-classification |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

Aran-1 emplea un encoder bidireccional que codifica conjuntamente la consulta y las opciones candidatas, seguido de una cabeza de flujo inicializada con ruido gaussiano. La selección se realiza mediante actualizaciones de flujo: la model card distingue configuraciones de un paso y de ocho pasos, lo que sugiere un proceso iterativo de refinamiento de la puntuación de cada opción. Adicionalmente, el modelo soporta una variante de *pruning* que elimina las opciones débiles, recodifica las supervivientes y reinicia el proceso desde ruido gaussiano, aplicando un margen coseno de 0,15.

El modelo se obtiene por ajuste fino sobre `tardellirs/crivo-400m`. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto soportada. La innovación técnica destacable es el uso de flow matching para la selección entre alternativas, en lugar de una simple capa de clasificación lineal sobre logits.

## Capacidades

- Selección entre opciones suministradas: dado un conjunto de respuestas candidatas, el modelo puntúa y elige la más adecuada.
- Clasificación de texto y clasificación zero-shot sobre etiquetas arbitrarias proporcionadas en tiempo de inferencia.
- Selección múltiple (multiple-choice) con soporte de refinamiento iterativo (uno u ocho pasos de flujo).
- Modo de *pruning* de candidatos débiles con recodificación de los supervivientes.
- Extracción de características (feature-extraction) gracias al encoder bidireccional.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Enrutamiento de consultas: usar el modelo para elegir entre un conjunto fijo de intenciones o departamentos (soporte, ventas, facturación) puntuando cada etiqueta como opción candidata; su tamaño reducido permite desplegarlo como primera etapa de un pipeline.
- Evaluación automática de respuestas: comparar varias respuestas generadas por un LLM mayor y seleccionar la mejor mediante el modelo, aprovechando la modalidad de selección múltiple y el modo de ocho pasos para mayor estabilidad.
- Clasificación zero-shot de documentos: etiquetar tickets, correos o reseñas con categorías definidas en tiempo de ejecución, sin reentrenamiento, gracias a la pipeline de text-classification.
- Filtrado de candidatos en sistemas de recuperación: aplicar el modo de pruning para descartar opciones débiles antes de una etapa más costosa, reduciendo el número de alternativas a evaluar.
- Moderación y triaje de contenido: seleccionar entre categorías de política predefinidas para decidir si un texto requiere revisión humana.
- Extracción de características para downstream: usar el encoder como extractor de embeddings en tareas de similitud o clustering cuando se dispone de pocos recursos de cómputo.
- Selección en pipelines de decisión multi-etapa: integrar el modelo como componente de decisión dentro de sistemas mayores donde las opciones cambian dinámicamente en cada consulta.

## Benchmarks y rendimiento

Resultados publicados por el autor, autoejecutados sobre el checkpoint liberado y no verificados de forma independiente.

| Evaluacion | Preguntas | Un paso | Ocho pasos | Pruning |
|---|---:|---:|---:|---:|
| JevBench easy | 48 | 97,92% | 97,92% | 97,92% |
| JevBench standard | 72 | 88,89% | 88,89% | 90,28% |
| JevBench hard | 111 | 54,05% | 54,95% | 53,15% |
| JevBench overall | 231 | 74,03% | 74,46% | 74,03% |
| DecideBench v1 | 400 | 85,50% | 85,00% | 83,50% |
| DecideBench v2 | 450 | 65,33% | 65,11% | 64,67% |

| DecideBench (pares ambos correctos) | Un paso | Ocho pasos | Pruning |
|---|---:|---:|---:|
| v1 | 72,50% | 71,50% | 68,50% |
| v2 | 36,00% | 36,00% | 36,00% |

Comparativa en JevBench (subconjunto público, 231 preguntas):

| Modelo | Parametros | JevBench overall | Hard |
|---|---:|---:|---:|
| Aran-1 (un paso) | 395,5M | 74,03% | 54,05% |
| Aran-1 (ocho pasos) | 395,5M | 74,46% | 54,95% |
| Crivo-400M | 395,8M | 66,23% | 39,64% |
| GLiDE-0.4B | 394,8M | 77,92% | 58,56% |
| GLiClass-v4-edge | 439,8M | 80,52% | 63,96% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8-1 GB para los pesos (395,5M parámetros), más overhead de activaciones y del proceso de flujo; en la práctica, 2-4 GB suelen ser suficientes.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- GPU de datacenter (A100, H100) no necesarias para inferencia; útiles solo para evaluación a gran escala o fine-tuning.
- Despliegue: al usar `custom_code`, requiere `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza no generativa del modelo hace improbable su integración directa en esos motores.
- Versiones indicadas por el autor: `torch>=2.6`, `transformers==5.22.1`, `safetensors>=0.4`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench overall | DecideBench v1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Aran-1 | 395,5M | no disponible | 74,03% | 85,50% | no disponible | Hugging Face |
| Crivo-400M | 395,8M | no disponible | 66,23% | 73,75% | no disponible | Hugging Face |
| GLiDE-0.4B | 394,8M | no disponible | 77,92% | 84,75% | no disponible | Hugging Face |
| GLiClass-v4-edge | 439,8M | no disponible | 80,52% | 86,25% | no disponible | Hugging Face |
| Vela3-fast | 380,4M | no disponible | no medido | 79,25% | no disponible | Hugging Face |

En el índice público del Decision Index (puntuación agregada corregida por azar, reportada por los autores de cada modelo), las cifras publicadas son: Crivo-400M 39,79; GLiDE-0.4B 51,10; GLiClass-v4-edge 47,49; Vela3-fast 50,36. Aran-1 no tiene medición en ese índice para este checkpoint.

## Limitaciones y advertencias

- Resultados autoejecutados por el autor y no verificados de forma independiente; deben tratarse con cautela.
- JevBench se usó repetidamente durante el desarrollo, por lo que no constituye un test final intacto.
- Riesgo de contaminación de benchmarks upstream no descartado en ninguno de los modelos comparados.
- El modelo no genera texto: solo puntúa y selecciona entre opciones; no sirve para tareas generativas.
- Solo declara inglés; el rendimiento en otros idiomas es desconocido.
- Longitud de contexto no documentada, lo que limita la planificación para entradas largas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Las salidas del modo pruning son puntuaciones de selección, no probabilidades calibradas.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- No se documentan sesgos específicos, pero al ser un modelo de clasificación puede heredar sesgos del corpus de entrenamiento de su base.

## Enlaces

- Hugging Face: https://huggingface.co/TheHuggerFacer/Aran-1
- Modelo base: https://huggingface.co/tardellirs/crivo-400m
- Model card de Crivo-400M (referencia Decision Index): https://huggingface.co/tardellirs/crivo-400m/blob/1620098013c2dd8bb9763e79a76740a2d278ee0e/README.md
- Model card de GLiDE-0.4B: https://huggingface.co/fastino/GLiDE-0.4B/blob/16fb9d63cc34d1b4b5a1fb7cbf2d9d4a3dd5ad71/README.md
- Model card de GLiClass-v4-edge: https://huggingface.co/knowledgator/gliclass-v4-edge/blob/885af1af8a07edf4ed34df83ca0d995ed8201283/README.md
- Model card de Vela3-fast: https://huggingface.co/vllm-sr/vela3-fast/blob/fa60e3aa41132c60bf05a84cabfdced39cb6d4f7/README.md
