# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s10

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s10 es un ajuste fino de Qwen/Qwen3.5-0.8B (0,87 mil millones de parametros) publicado por el usuario ryusuke8318 en Hugging Face. Su proposito es actuar como "lector" (reader) en tareas de retrieval-augmented generation (RAG) sobre la Wikipedia en japones: recibe el texto de un prompt con contexto recuperado y devuelve un JSON con los campos `answer` y `chunk_id`, es decir, la respuesta y el identificador del fragmento que la respalda.

El modelo se construye en dos fases. Primero se parte de una suerte de "model soup" denominada s3r8: la media aritmetica, elemento a elemento, de tres ajustes previos con LoRA (r6, r11 y r8) que se fusionaron e integraron sobre Qwen3.5-0.8B, cada uno con su propio conjunto de datos sinteticos o semi-sinteticos de preguntas sobre articulos de Wikipedia japonesa. Sobre esa base s3r8 se aplica un entrenamiento de refuerzo con GRPO durante 10 pasos, con una recompensa combinada de coincidencia exacta de la respuesta (peso 0,5) y coincidencia del `chunk_id` de evidencia (peso 0,5).

Es relevante ahora porque muestra una receta muy concreta y reproducible para especializar un modelo pequeno y abierto en calidad de lectura (grounding) en un idioma no ingles, con una senal de recompensa que penaliza explicitamente la desalineacion entre respuesta y fragmento citado. La licencia Apache 2.0 del modelo base facilita su reutilizacion comercial, aunque conviene revisar la procedencia ShareAlike de los datos de entrenamiento empleados en las etapas previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation |
| Tipo de tarea | conversational |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

La ficha del modelo no documenta la arquitectura interna ni la duracion del contexto del modelo base Qwen/Qwen3.5-0.8B; los metadatos indican unicamente la etiqueta de arquitectura `qwen3_5`, el pipeline `text-generation` y la naturaleza conversacional. Lo que si se describe con detalle es el procedimiento de desarrollo sobre ese base.

El punto de partida es s3r8, una combinacion de pesos por model soup: se entrenaron tres variantes con LoRA sobre Qwen3.5-0.8B y sus pesos se integraron al modelo, y finalmente se promediaron elementos a elementos con peso 1/3 cada una. Las tres variantes difieren en el conjunto de datos:

- r6: JSQuAD train y JEMHopQA train, mas 7.048 preguntas de dos turnos construidas de forma mecanica concatenando preguntas de JSQuAD, JaQuAD y auto-wiki-qa con el nombre del articulo.
- r11: los datos de r6 mas 3.090 preguntas de dos turnos en serie, con distractores tomados de otros fragmentos del mismo articulo.
- r8: los datos de r6 mas preguntas de dos turnos en serie con documentos confusos como distractores.

Sobre s3r8 se ejecuta el paso final que da nombre al modelo: 10 pasos de GRPO con LoRA, con recompensa `0,5 × coincidencia exacta de la respuesta + 0,5 × coincidencia del chunk_id de la evidencia`. El formato de salida esperado es un objeto JSON con las claves `answer` y `chunk_id`, y el formato de entrada coincide con el `answer_prompt` del cuaderno de envio empleado en el proceso original.

Los datos de entrenamiento proceden de JSQuAD (JGLUE, CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), auto-wiki-qa (CC BY-SA 4.0) y un conjunto de fragmentos derivado de la Wikipedia japonesa distribuido bajo CC BY-SA 4.0. El autor indica que no se ha hecho correccion manual del contenido, solo filtrado y reformateo mecanico de pregunta y respuesta combinada con el contexto recuperado.

## Capacidades

- Lectura extractiva y generacion de respuestas sobre contexto recuperado en japones.
- Devolucion estructurada en JSON con las claves `answer` y `chunk_id`, lo que vincula la respuesta con su evidencia.
- Tarea especifica de QA con contexto (`answer_prompt`), no un asistente general.
- Capacidad de manejar preguntas de dos turnos o cadenas de razonamiento simple, segun el diseno de los datos de entrenamiento (r6, r11, r8).
- Soporte de conversacion segun el tag del Hub, aunque el uso previsto es el descrito en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilinguismo no documentado; el modelo esta etiquetado solo para japones.

## Casos de uso

- Atencion al cliente o soporte interno en japones sobre una base de conocimiento propia: se recuperan top-k fragmentos y el modelo devuelve la respuesta junto al `chunk_id`, lo que permite mostrar al usuario la fuente exacta y auditar respuestas.
- Pipelines de RAG con verificacion de grounding: el `chunk_id` de salida permite un filtro automatico que descarta respuestas cuyo fragmento no coincide con la fuente recuperada.
- Construccion de conjuntos de respuesta con evidencia para benchmarks internos: dado un corpus de documentos y un prompt formateado, el modelo produce pares (respuesta, fragmento) utiles como datos de evaluacion.
- Simulacion de un lector en arquitecturas RAG multi-etapa: el modelo actua como segunda etapa despues del retriever y alimenta un reordenador o un sistema de puntuacion.
- Verificacion de claims contra Wikipedia japonesa: dado un texto corto y los articulos candidatos, el modelo senala la contestacion y el fragmento de soporte.
- Asistentes de documentacion tecnica interna en japones: integrado en un pipeline con llama.cpp o vLLM, con cuantizacion para reducir requisitos de memoria, y devolviendo JSON parseable.
- Deteccion de contradicciones en corpus japoneses: comparar respuestas del lector con diferentes conjuntos de fragmentos recuperados puede revelar contradicciones o ruido en la base documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los conjuntos de datos de entrenamiento no incluyen las preguntas ni los chunk_id del conjunto de evaluacion propio del autor, pero no proporciona metricas numericas del modelo final (rl5-s10) ni de las variantes base.

## Requisitos de hardware

- Los pesos ocupan aproximadamente 1,8 GB en safetensors, lo que corresponde a un modelo pequeno; comparado con un modelo de 0,8B en precisión bf16, la inferencia cabe en una GPU de consumo, aunque el dato exacto de precisión no esta documentado.
- En una cuantizacion de tipo 4 bits el modelo probablemente ocupe menos de 1 GB de memoria, pero el modelo card no confirma que existan cuantizaciones GGUF ni otros formatos alternativos.
- Recomendado: GPU de gama media con al menos 4 GB de VRAM para bf16/fp16 y mas margen si la longitud de contexto efectiva es elevada; GPU de gama alta (A100, H100, L40S) no es necesaria salvo para servir en lotes grandes.
- Despliegue: al tratarse de un modelo safetensors derivado de Qwen3.5-0.8B, deberia ser compatible con vLLM, TGI y llama.cpp mediante conversion a GGUF, aunque la model card no documenta ni valida estos despliegues.
- Latencia y throughput: no disponibles en la ficha del modelo.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El autor indica que la receta parte de Qwen/Qwen3.5-0.8B, que podria usarse como linea base de referencia, pero no ofrece metricas comparativas. A la ficha se puede anadir como referencia:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s10 | 873.438.784 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Datos de r6, r11, r8 del autor | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

## Limitaciones y advertencias

- Modelo altamente especializado en QA extractiva sobre japones; fuera de ese dominio no hay evidencia de calidad y es previsible una degradacion fuerte.
- El formato de entrada debe seguir el `answer_prompt` original y la salida esperada es JSON con `answer` y `chunk_id`; cualquier desviacion puede romper el parseo.
- No hay benchmarks publicados, por lo que el rendimiento real en produccion debe medirse con un conjunto de evaluacion propio.
- El modelo hereda los sesgos de Qwen3.5-0.8B y los de los corpus de Wikipedia japonesa, ademas de los posibles sesgos introducidos por los datos sinteticos generados de forma mecanica.
- Riesgo de alucinacion: como modelo generativo, puede producir respuestas que no esten respaldadas por los fragmentos recuperados; la recompensa por coincidencia exacta mitiga parcialmente el problema, pero no lo elimina.
- Los datos de entrenamiento incluyen corpus bajo licencias CC BY-SA 4.0 y CC BY-SA 3.0; conviene revisar las obligaciones de atribucion y comparticion (ShareAlike) aunque los pesos se distribuyan bajo Apache 2.0.
- No se documentan cuantizaciones oficiales, modelos convertidos a GGUF ni scripts de despliegue.
- El idioma de trabajo es el japones; el comportamiento en castellano o ingles no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
