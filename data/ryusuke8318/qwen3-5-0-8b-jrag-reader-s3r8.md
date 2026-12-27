# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-s3r8

## Resumen

Qwen3.5-0.8B-JRAG-Reader-s3r8 es un modelo lector (reader) para sistemas RAG sobre Wikipedia en japonés, publicado por el usuario ryusuke8318. Tomando como base el modelo Qwen3.5-0.8B de marca Qwen, el autor ha realizado un ajuste fino con LoRA y ha fusionado tres variantes entrenadas por separado (r6, r11 y r8) mediante un *model soup*: la media elemento a elemento de los pesos de las tres, sin entrenamiento adicional.

El modelo resuelve una tarea concreta: dado un prompt en el formato `answer_prompt` de un notebook de competición, devuelve un JSON con las claves `"answer"` y `"chunk_id"`. Es decir, no es un chatbot generalista, sino un componente especializado en extraer la respuesta y localizar el fragmento de documento que la sustenta. Por eso, las variantes se entrenaron con datos emparejados en dos fases sobre JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa, incluyendo negativos difíciles (chunks del mismo artículo y documentos confusos).

Edición apache-2.0 derivada de una licencia de código abierto, con pesos en safetensors y tamaño de repo de 1,8 GB. Es relevante ahora porque muestra hasta dónde se puede llevar a un modelo de menos de mil millones de parámetros cuando se le da un formato de salida estricto y un conjunto de entrenamiento bien construido. A efectos prácticos, conviene tratarlo como un lector de RAG en japonés y no como un modelo generalista.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B; LoRA fusionado + model soup de 3 variantes) |
| Parametros totales | 873.438.784 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en los datos del autor (la base Qwen3.5-0.8B debería admitir cuantización estándar, pero no se confirma en la ficha) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Base: Qwen/Qwen3.5-0.8B (Apache-2.0), un transformer decoder-only de 873 millones de parámetros. Sobre esa base se entrenó con LoRA y los pesos se integraron en el modelo resultante. A partir de ahí, el autor entrenó tres variantes a partir de una línea de datos común y las fusionó:

- **r6**: datos JSQuAD train y JEMHopQA train, más 7.048 preguntas de dos etapas construidas de forma mecánica a partir de preguntas de JSQuAD, JaQuAD y auto-wiki-qa enlazadas por nombre de artículo.
- **r11**: los datos de r6 más 3.090 preguntas de dos etapas en serie construidas con el mismo método, con negativos que incluyen otro chunk del mismo artículo.
- **r8**: los datos de r6 más preguntas de dos etapas con documentos confusos como distractores.

Las tres variantes se combinaron en un *model soup*: media elemento a elemento (1/3 cada una), sin entrenamiento adicional. Ninguna incluye las preguntas ni los chunks de evidencia del conjunto de evaluación propio del autor. No se han publicado ni el número total de tokens de entrenamiento, ni la composición exacta del dataset, ni si se aplicó RLHF/DPO o una etapa de alignment posterior. La conversión de los datos fue mecánica: preguntas y respuestas reetiquetadas al formato de entrenamiento, sin correcciones manuales del contenido.

## Capacidades

- Extracción de respuesta a partir de un contexto: devuelve `{"answer", "chunk_id"}` en JSON.
- Localización del fragmento de documento (chunk) que respalda la respuesta.
- Razonamiento en dos etapas: los datos de entrenamiento incluyen preguntas encadenadas, lo que induce a manejar preguntas que necesitan una primer salto.
- Distinción de negativos difíciles: variantes entrenadas con chunks del mismo artículo y documentos confusos.
- Japonés como único idioma.
- No se documenta tool calling, function calling ni capacidades de agente.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- **Servicio de RAG en japonés sobre Wikipedia:** el modelo ya está formateado para recibir el prompt `answer_prompt` y devolver JSON; se integraría como lector tras un recuperador de chunks. Es el uso para el que fue entrenado y para el que hicieron la fusión de variantes.
- **Preguntas de dos saltos sobre artículos:** las variantes r6/r11/r8 se entrenaron con preguntas que requieren encadenar dos saltos (por ejemplo, localizar primero una entidad y luego un dato dentro de ella). Aplicable a secciones de ayuda o bases de conocimiento donde una respuesta correcta depende de otra.
- **Sistemas con carácter de competición o evaluación:** si se dispone de un notebook con prompts de `answer_prompt`, el modelo se puede sustituir directamente; devuelve un JSON con claves fijas y compatible con ese formato de evaluación.
- **Moderación yihadista: no aplica.** Lo dejo como caso de búsqueda documental en japonés, con una base de 1,8 GB que cabe en GPUs de consumo y permite desplegar el conjunto (recuperador + lector) en una máquina local.
- **Extracción de atribución (provenance):** al emitir el `chunk_id` de la evidencia, se puede auditar de dónde sale la respuesta; útil para detección de alucinación en aplicaciones que requieren trazabilidad.
- **Asistente de consulta sobre documentación japonesa propia:** si el pipeline de RAG recupera chunks y construye el prompt en el mismo formato, el modelo sirve para asistencia técnica o de atención al cliente sobre documentación en japonés, aunque el modelo solo está validado para Wikipedia.
- **Punto de partida para ajuste posterior:** las tres variantes y su fusión son una base razonable para aplicar un LoRA nuevo sobre una tarea específica de extracción en japonés, sin partir del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en datos del autor. Cálculo orientativo para un transformer de ~873 millones de parámetros: ~1,8 GB en bf16/fp16; en 4-bit aproximadamente 0,5-0,6 GB de pesos más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090), en Mac Apple Silicon con MLX y en CPUs con llama.cpp cuantizado; en A100/H100 cabe con holgura.
- Cabe en GPU de consumo: sí, por tamaño (a confirmar por la longitud de contexto real, que no está documentada).
- Opciones de despliegue: no indicadas en la ficha del autor; con pesos en safetensors se puede servir con vLLM, TGI o transformers, y en caso de convertir a GGUF con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor. A nivel de categoría, el modelo se puede clasificar frente a:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-s3r8 | 873M | no disponible | no disponible | Apache-2.0 | HF (282 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Apache-2.0 | HF |
| Otros lectores RAG en japonés del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible en los datos |

## Limitaciones y advertencias

- Modelo especializado: no es un chat generalista; está diseñado para el formato `answer_prompt` de un notebook de competición y devuelve `{answer, chunk_id}` en JSON. Fuera de ese patrón, el comportamiento no está validado.
- Solo japonés; no se ha documentado soporte multilingüe.
- Riesgo de alucinación: al no haber datos de benchmarks publicados, no se conoce su precisión. El `chunk_id` de evidencia ayuda a detectar atribuciones incorrectas, pero no las elimina.
- Sesgos: no se reporta evaluación de sesgo. Los datos de entrenamiento derivan de Wikipedia en japonés, con los sesgos propios de esa fuente.
- Licencia: el modelo se publica bajo Apache-2.0, pero los datasets de entrenamiento (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa) son CC BY-SA (3.0 o 4.0). Conviene revisar las obligaciones de atribución y atribución compartida de los datos antes de uso comercial.
- Riesgo respecto a base: la fusión por media no aplica un ajuste de alignment posterior. Al no haber datos de benchmarks, la calidad exacta en producción no está cuantificada.
- En la ficha no se indica la longitud de contexto del modelo; conviene verificarla antes de diseñar el tamaño de chunks del pipeline RAG.
- Se piden "casos de uso concretos": la ficha original no documenta uso comercial ni benchmarks. Los casos anteriores son propuestas razonables a partir de la descripción del autor.
- El modelo no tiene capacidades de agente, tool calling ni vision; si la aplicación los requiere, hay que cubrirlos por fuera.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-s3r8
- Base Qwen/Qwen3.5-0.8B: no se ha proporcionado el enlace al repositorio en los datos
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Paper, blog, repos o demos adicionales: no disponible en la información proporcionada
