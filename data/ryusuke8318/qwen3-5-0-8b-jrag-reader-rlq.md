# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rlq

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rlq es un ajuste fino del modelo Qwen/Qwen3.5-0.8B (873.438.784 parámetros, licencia Apache-2.0) publicado por el usuario ryusuke8318. Está especializado en una única tarea: actuar como "lector" (reader) en un pipeline de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. Dado un prompt con la pregunta y los fragmentos recuperados, el modelo devuelve un JSON con la respuesta y el identificador del chunk que la respalda.

El modelo no se entrenó desde cero ni se sometió a un nuevo ciclo de entrenamiento completo en esta publicación: sus pesos son el resultado de promediar elemento a elemento (model averaging) tres variantes previamente entrenadas con LoRA sobre el mismo modelo base. El autor documenta la mezcla como s3r8:0.5 + rl5s50:0.3 + r13:0.2, donde s3r8 es a su vez la media de tres consolidaciones LoRA (r6, r11, r8) y rl5s50 incorpora 50 pasos de aprendizaje por refuerzo con GRPO.

Es relevante por dos motivos. Primero, ilustra una técnica de bajo coste (promediado de pesos y consolidación de LoRA) para componer especializaciones sin reentrenar. Segundo, es un ejemplo muy concreto de modelo pequeño y de dominio estrecho (extracción de respuestas con cita de evidencia) para japonés, un idioma con menos recursos. El contexto, los idiomas soportados y los detalles de arquitectura del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento y la tarea son en japones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer de aproximadamente 873 millones de parámetros. La información proporcionada no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto del modelo base. La tarea declarada es image-text-to-text y text-generation, lo que sugiere que el modelo base admite entradas multimodales, aunque el ajuste publicado se centra en texto.

El entrenamiento de este checkpoint es un promediado de pesos (no un nuevo entrenamiento). La mezcla combina tres componentes: (1) s3r8 con peso 0.5, que es la media a partes iguales de tres consolidaciones LoRA SFT sobre Qwen3.5-0.8B (r6, r11 y r8); (2) rl5s50 con peso 0.3, obtenido desde s3r8 mediante 50 pasos de GRPO con recompensa basada en coincidencia exacta de la respuesta y coincidencia del chunk de evidencia, usando solo los problemas sintéticos más difíciles; y (3) r13 con peso 0.2, un SFT LoRA de una época sobre datos de r6 más problemas sintéticos con material recuperado adicional. Los datos de entrenamiento provienen de JSQuAD, JaQuAD y JEMHopQA (JGLUE), el dataset auto-wiki-qa de cl-nagoya y el corpus de chunks de Wikipedia japonesa del curso, con preguntas de dos saltos sintetizadas por reglas y plantillas, sin generación por LLM ni corrección manual.

## Capacidades

- Generación de texto orientada a respuesta extractiva: el modelo produce un JSON con las claves "answer" y "chunk_id".
- RAG con cita de evidencia: selecciona el fragmento que respalda la respuesta, no solo el texto.
- Comprensión lectora en japonés sobre artículos de Wikipedia.
- Preguntas de dos saltos (multi-hop) sintetizadas mediante reglas sobre títulos de artículos.
- Formato de entrada alineado con el answer_prompt del notebook de entrega del curso.
- No se documentan capacidades de tool calling, uso de agentes, visión efectiva tras el ajuste ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el entrenamiento está centrado en japonés.

## Casos de uso

- Respuesta extractiva sobre Wikipedia japonesa: el modelo recibe la pregunta y los chunks recuperados y devuelve la respuesta junto con el chunk_id, lo que permite construir un pipeline RAG con trazabilidad de la evidencia.
- Evaluación de sistemas de recuperación: al devolver el chunk_id, se puede medir si el retriever colocó la evidencia correcta en el contexto y comparar configuraciones de búsqueda.
- Preguntas de dos saltos: adecuado para consultas que requieren combinar información de dos artículos, ya que se entrenó con preguntas sintetizadas mediante reglas y plantillas.
- Prototipado de bajo coste: con menos de 900 millones de parámetros, se puede desplegar en hardware modesto para experimentar con pipelines RAG antes de escalar a modelos mayores.
- Generación de conjuntos de evaluación con cita: útil para crear pares pregunta-respuesta-chunk verificables en dominios donde la evidencia debe ser auditable.
- Filtrado de respuestas sin respaldo: si el chunk_id devuelto no coincide con la evidencia esperada, el sistema puede descartar o marcar la respuesta para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de evaluación (exact match, F1, accuracy de chunk) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB según longitud de contexto y lote.
- En cuantización de 8 bits, el peso ronda 0,9 GB; en 4 bits, unos 0,5 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería ser suficiente; también cabe en GPUs de datacenter (A100, H100) para despliegues por lotes.
- Cabe en GPU consumer: sí, con margen amplio en fp16 y aún más en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para servir; llama.cpp u Ollama solo si se generan pesos GGUF, que no se incluyen en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rlq | 873 M | no disponible | RAG extractivo en japones | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Generacion general y multimodal | Apache-2.0 | Hugging Face |
| Modelos reader RAG en japones de tamano similar | no disponible | no disponible | RAG | no disponible | no disponible |

La comparación con alternativas concretas de la misma categoría (readers RAG en japonés de menos de 1 000 millones de parámetros) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en el formato de salida JSON con chunk_id y el entrenamiento sobre datos de comprensión lectora en japonés.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: está diseñado para responder preguntas sobre chunks de Wikipedia japonesa y puede degradarse fuera de ese formato o idioma.
- Riesgo de alucinación: aunque el entrenamiento con GRPO premia la coincidencia exacta con la respuesta y el chunk, no hay garantía de que el chunk_id devuelto sea siempre correcto; conviene validar la evidencia en producción.
- Idiomas soportados no documentados: el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea muy inferior al japonés.
- Sesgos: no se documentan análisis de sesgo; los datos provienen de Wikipedia y de datasets de JGLUE, con los sesgos propios de esas fuentes.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0) que imponen obligaciones de atribución y compartir igual sobre las obras derivadas de esos datos; conviene revisar la compatibilidad antes de un uso comercial.
- El autor indica que no usó el conjunto de preguntas del concurso para entrenar, pero no publica métricas que lo verifiquen.
- El promediado de pesos puede producir un modelo con comportamiento menos predecible que un SFT convencional; no hay evaluación publicada de estabilidad.
- No se documentan cuantizaciones oficiales ni pesos GGUF; el despliegue en llama.cpp u Ollama requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rlq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
