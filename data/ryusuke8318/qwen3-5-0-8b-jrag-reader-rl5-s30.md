# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s30

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s30 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B orientado a tareas de lectura dentro de un pipeline de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. Lo publica el usuario ryusuke8318 en Hugging Face y esta disenado para recibir un contexto con fragmentos numerados (`chunk_id`) y devolver un JSON con la respuesta y el identificador del fragmento que la respalda.

El modelo parte de una variante previa denominada s3r8, construida como promedio de pesos (model soup) de tres ajustes LoRA independientes sobre Qwen3.5-0.8B. Sobre esa base se aplica un entrenamiento adicional de refuerzo con GRPO durante 30 pasos, con una recompensa que combina al 50 % la coincidencia exacta de la respuesta y al 50 % la coincidencia del `chunk_id` citado. El resultado es un modelo de 873 millones de parametros con licencia Apache 2.0 y salida estructurada.

Su relevancia es acotada pero concreta: es un componente especializado de extraccion de respuestas con atribucion de evidencia para recuperacion japonesa, de tamano muy reducido (repo de 1,8 GB), lo que permite desplegarlo en entornos con recursos limitados o con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-0.8B, de aproximadamente 0,87 millardos de parametros. Sobre ese base se aplico un ajuste LoRA integrado en los pesos. La version s3r8 es un model soup: se promedian elemento a elemento, con peso 1/3 cada uno, los pesos de tres modelos previamente ajustados (r6, r11 y r8) sobre el mismo base, sin entrenamiento adicional en ese paso de mezcla.

Los datos de entrenamiento de las tres ramas provienen de conjuntos de lectura y QA en japones: JSQuAD (train), JEMHopQA (train), JaQuAD (train) y auto-wiki-qa, ademas de preguntas de dos etapas generadas mecanicamente uniendo consultas a nombres de articulo y preguntas en serie con fragmentos negativos de distractor (7.048 y 3.090 ejemplos segun la rama). El modelo final rl5-s30 anade 30 pasos de RL con GRPO sobre s3r8 usando LoRA y una recompensa compuesta por coincidencia exacta de respuesta y coincidencia del `chunk_id` (0,5 cada termino). El formato de entrada replica el `answer_prompt` del notebook de envio y la salida esperada es un objeto JSON con las claves `answer` y `chunk_id`.

## Capacidades

- Extraccion de respuestas extractivas sobre fragmentos numerados de Wikipedia en japones.
- Devolucion de salida estructurada en JSON con los campos `answer` y `chunk_id`.
- Identificacion del fragmento de evidencia (`chunk_id`) que respalda la respuesta.
- Manejo de preguntas de dos etapas y de contextos con fragmentos distractores, segun los datos de entrenamiento descritos.
- Generacion de texto y modo conversacional, segun los metadatos del pipeline.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso generico, vision ni audio.
- Capacidad multilingue limitada al japones declarado en los metadatos.

## Casos de uso

- Buscador de preguntas y respuestas sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados numerados y devuelve la respuesta junto al `chunk_id`, lo que permite enlazar la respuesta con la fuente exacta en la interfaz.
- Sistemas RAG con atribucion obligatoria: al exigir `chunk_id` en la salida, encaja en pipelines donde cada afirmacion debe estar trazada a un pasaje concreto para auditoria o verificacion.
- Evaluacion automatica de calidad de recuperacion: la coincidencia del `chunk_id` emitido sirve como metrica indirecta de si el retriever coloco el fragmento correcto en el contexto.
- Asistente de consulta documental interna en japones: por su tamano de 0,87 millardos de parametros puede ejecutarse en una unica GPU de consumo y atender solicitudes con baja latencia.
- Entrenamiento y ajuste de componentes de RAG: sirve como punto de partida o linea base reproductible para experimentos de RL sobre tareas de lectura con recompensa compuesta de respuesta y evidencia.
- Despliegue en entornos con restricciones de memoria: el repo de 1,8 GB en safetensors permite cargarlo en instancias sin GPU de datacenter, incluyendo escenarios de prototipado y educacion.
- Filtrado de respuestas sin respaldo: si el modelo no encuentra evidencia en los fragmentos proporcionados, se puede usar su `chunk_id` inconsistente como senal de abstenerse en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de evaluacion propio y describe que las ramas de entrenamiento no incluyen preguntas ni fragmentos de ese conjunto, pero no se reportan cifras de exactitud, EM ni F1.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; para un modelo de 0,87 millardos de parametros en FP16 se puede estimar en torno a 1,7-2 GB solo de pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: no se especifican; por tamano es viable en cualquier GPU con 4 GB o mas de VRAM.
- GPU de consumo: el modelo cabe en tarjetas como RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o equivalentes; tambien en iGPU recientes con suficiente memoria compartida si se cuantiza.
- Opciones de despliegue: solo se confirma formato safetensors; no se documentan artefactos GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s30 | 873.438.784 | no disponible | Apache 2.0 | Hugging Face (ryusuke8318) | Ajuste RAG japones con salida JSON y `chunk_id` |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | no disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo generalista; no especializado en atribucion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion de otros modelos comparables en la busqueda proporcionada |

## Limitaciones y advertencias

- Alcance restringido al japones: los metadatos solo declaran `ja`; su uso en otros idiomas no esta documentado ni validado.
- Especializacion en un formato concreto: espera el formato de `answer_prompt` del notebook de envio y devuelve JSON con `answer` y `chunk_id`; fuera de ese esquema su comportamiento no esta garantizado.
- Sesgos de la fuente: entrenado con datos derivados de Wikipedia japonesa y conjuntos como JSQuAD/JEMHopQA, por lo que hereda sesgos y huecos de cobertura de esas fuentes.
- Riesgo de alucinacion: aunque la recompensa penaliza la falta de coincidencia del `chunk_id`, no hay garantia de que la respuesta sea correcta; conviene validar el `chunk_id` contra el contexto recibido.
- Licencias de datos: los conjuntos de origen tienen licencias CC BY-SA (4.0 y 3.0) y el base es Apache 2.0; la distribucion final se declara Apache 2.0, pero la obligacion de atribucion de los datos originales debe tenerse en cuenta si se redistribuyen derivados.
- poca evidencia de robustez: solo se han realizado 30 pasos de RL sobre una mezcla previa; no se publican metricas que permitan evaluar saturacion, sobreajuste o degradacion en dominios fuera de las fuentes citadas.
- Contexto maximo no especificado: no se indica la ventana soportada, lo que dificulta dimensionar pipelines RAG con muchos fragmentos.
- Repositorio con 0 likes y 383 descargas: no hay comunidad que haya reportado fallos o casos de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s30
- Modelo base: Qwen/Qwen3.5-0.8B (referenciado en la model card)
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
