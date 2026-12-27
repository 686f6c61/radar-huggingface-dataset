# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s20

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s20 es un modelo de generacion de texto de 873 millones de parametros, desarrollado por el usuario ryusuke8318, que actua como "lector" (reader) en un pipeline de RAG (generacion aumentada por recuperacion) especializado en Wikipedia en japones. Se obtiene por ajuste fino con aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-0.8B, partiendo del modelo s3r8 (una mezcla de pesos de tres variantes LoRA: r6, r11 y r8) y aplicando 20 pasos de RL con LoRA, continuando el trabajo de la variante rl5.

La tarea que resuelve es proposito especifico: dado un prompt de respuesta con contexto de chunks recuperados, el modelo devuelve un JSON con `{"answer", "chunk_id"}`, es decir, la respuesta a la pregunta y el identificador del fragmento que la respalda. La recompensa del entrenamiento combina un 0,5 de coincidencia exacta de la respuesta y un 0,5 de coincidencia del `chunk_id` de la evidencia.

Su relevancia radica en el bajo coste de despliegue (menos de 900 millones de parametros, licencia Apache-2.0) combinado con una salida estructurada y verificable en un dominio y un idioma concretos. La actualizacion mas reciente del repositorio data del 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer derivada de Qwen3.5-0.8B, ajustada mediante LoRA y fusionada; no consta que sea MoE |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,8 GB) |

## Arquitectura y entrenamiento

La arquitectura de partida es el transformer de Qwen3.5-0.8B, sobre el que se aplican ajustes LoRA que luego se integran en los pesos. El modelo base de esta variante es una "model soup": la media elemental 1/3 de tres modelos ajustados por LoRA y fusionados (r6, r11 y r8). El modelo rl6-s20 se obtiene a partir de esa mezcla aplicando aprendizaje por refuerzo con GRPO durante 20 pasos, con una funcion de recompensa compuesta: 0,5 x coincidencia exacta de la respuesta + 0,5 x coincidencia del `chunk_id` de la evidencia. Es continuacion de la variante rl5. En esta fase de RL no se anaden datos nuevos de entrenamiento supervisado.

Los datos de las variantes absorbidas provienen de conjuntos publicos: JSQuAD (JGLUE) train, JEMHopQA train y, desde r6, JaQuAD train y auto-wiki-qa. Ademas se construyeron de forma mecanica preguntas de dos niveles y preguntas de dos niveles en serie (con negativos del mismo articulo y con material confuso), combinando preguntas de JSQuAD, JaQuAD y auto-wiki-qa enlazadas por el nombre del articulo. El formato de entrada coincide con el `answer_prompt` del notebook de envio, y la salida es un JSON con las claves `answer` y `chunk_id`. El conjunto de evaluacion propio no esta incluido en los datos de entrenamiento.

## Capacidades

- Generacion de texto de tipo conversacional orientada a respuestas extractivas sobre contexto recuperado.
- Salida estructurada en JSON con la respuesta y el identificador del fragmento de evidencia (`chunk_id`).
- Seleccion de evidencia entre varios chunks, incluidos casos de pregunta encadenada y de material confuso introducido durante el entrenamiento.
- Capacidad de responder preguntas de dos niveles y de dos niveles en serie construidas de forma mecanica.
- Soporte multilingue limitado al japones (etiqueta `ja`); no consta soporte para otros idiomas.
- No consta soporte de tool calling, funcion calling, agentes, modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Sistemas de RAG sobre Wikipedia en japones: el modelo recibe la pregunta junto con los chunks recuperados y devuelve la respuesta con el `chunk_id` de la evidencia; la salida doble permite auditar y trazar la procedencia de cada respuesta en el pipeline.
- Verificacion de citas en aplicaciones de busqueda documental: gracias a que el 50 % de la recompensa depende del acierto del `chunk_id`, el modelo puede usarse como componente de atribucion que discrimina que fragmento sostiene la respuesta.
- Atencion al cliente en japones con base de conocimiento propia: el esquema de entrada/salida es identico al de un reader de RAG, de modo que se puede sustituir el generador generico por este modelo para reducir longitud de salida y latencia.
- Extraccion de respuestas para flujos de CI de evaluacion: el JSON de salida (`answer`, `chunk_id`) permite comparar de forma automatica contra conjuntos de referencia sin parseo heuristico.
- Aplicaciones embebidas o de borde: con 873 millones de parametros y pesos safetensors de 1,8 GB, se puede desplegar en GPUs de consumo y servicios de baja huella para clasificar y responder consultas frecuentes.
- Prototipado de benchmarks de lectura comprensiva en japones (JSQuAD, JEMHopQA, JaQuAD): las convenciones de entrenamiento encajan directamente con esos formatos, aunque no consta que los resultados del conjunto de evaluacion publico se hayan medido con esta variante de RL.
- Generacion de pares pregunta-evidencia para curar conjuntos de datos docentes: el modelo discrimina el `chunk_id` correcto, lo que permite filtrar candidatos generados por otros modelos.
- Evaluacion de pregunta de dos niveles en bases de conocimiento: su entrenamiento incluye preguntas encadenadas, lo que lo hace adecuado para consultas que requieren localizar primero una entidad y luego un atributo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluaciones propias, ni compara con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parametros, en FP16/BF16 se situa en torno a 1,7-2 GB de pesos mas overhead de artefactos y KV cache; en cuantizacion de 4 bits (GGUF/AWQ no confirmados) podria bajar a aproximadamente 0,5-1 GB. No consta que existan cuantizaciones publicadas en el repositorio (solo safetensors).
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM efectiva para FP16 de forma holgada; GPUs de datacenter (A100, H100) no son necesarias para este tamano.
- GPU de consumo: cabe con holgura en RTX 3060 (12 GB), RTX 4060, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida, dado el tamano (1,8 GB de repo).
- Opciones de despliegue: al no haber cuantizaciones ni configuraciones publicadas en la informacion disponible, la via natural es `transformers` con safetensors y `safetensors`/`accelerate`; vLLM, llama.cpp, Ollama, TGI u otras requieren conversion previa a los formatos respectivos (no consta que se hayan publicado).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s20 | 873.438.784 | no disponible | no disponible | Apache-2.0 | Hugging Face (395 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B (no confirmado en la informacion) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (origen de la mezcla) | no disponible | no disponible | no disponible | Apache-2.0 (heredada del repo) | no disponible como repo separado en la informacion |

No se dispone de datos de benchmarks ni de parametros/contexto de los modelos comparables mas alla de lo indicado; la unica alternativa comparable con informacion solida es el modelo base Qwen/Qwen3.5-0.8B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; el entrenamiento depende de JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa y chunks derivados de Wikipedia en japones, por lo que heredara los sesgos y el sesgo de cobertura de esas fuentes.
- Riesgo de alucinacion: el modelo esta entrenado para extraer respuestas y evidencia de los chunks; fuera de ese formato o con contextos incompletos puede devolver respuestas plausibles pero no respaldadas. No hay datos de evaluacion que cuantifiquen el riesgo.
- Limitaciones de idioma: solo se declara japones (`ja`); las respuestas y la calidad en otros idiomas no estan soportadas ni evaluadas.
- Restricciones de licencia: el modelo se publica con Apache-2.0, pero los datos de entrenamiento provienen de fuentes con CC BY-SA 4.0 (JSQuAD/JGLUE, JEMHopQA, auto-wiki-qa, chunks de Wikipedia) y CC BY-SA 3.0 (JaQuAD); hay que revisar las obligaciones de atribucion y atribucion-libre al reutilizar los pesos o derivados, especialmente si se llega a redistribuir el modelo o los datos.
- Formato rigido de entrada/salida: la entrada espera el formato `answer_prompt` y la salida es un JSON con las claves `answer` y `chunk_id`; cambios en el formato pueden degradar el comportamiento de forma no cuantificada.
- Variabilidad por la mezcla de pesos: la "model soup" promedia tres variantes LoRA; no consta una evaluacion especifica de la variante rl6-s20 frente a s3r8, rl5 o los componentes individuales.
- Caveats de produccion: no hay cuantizaciones publicadas, ni ficha de latencia/throughput, ni configuracion de despliegue documentada; la longitud de contexto no esta declarada y podria no coincidir con la del modelo base.
- Modelo con 0 "likes" y bajo numero de descargas (395): el soporte de la comunidad es escaso frente a variantes de modelos mas populares.

## Enlaces

- https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s20
- https://huggingface.co/Qwen/Qwen3.5-0.8B (modelo base)
- https://github.com/yahoojapan/JGLUE (JSQuAD, CC BY-SA 4.0)
- https://github.com/aiishii/JEMHopQA (JEMHopQA, CC BY-SA 4.0)
- https://github.com/SkelterLabsInc/JaQuAD (JaQuAD, CC BY-SA 3.0)
- https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa (auto-wiki-qa, CC BY-SA 4.0)
- https://creativecommons.org/licenses/by-sa/4.0/
- https://creativecommons.org/licenses/by-sa/3.0/
