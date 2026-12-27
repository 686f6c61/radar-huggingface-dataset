# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s50

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s50 es un modelo de generacion de texto en japones de 0,8B de parametros, derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino con LoRA y aprendizaje por refuerzo. Lo publica el usuario ryusuke8318 en Hugging Face y esta disenado especificamente como lector ("Reader") para tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe una pregunta y un conjunto de chunks recuperados, y devuelve un JSON con la respuesta y el identificador del chunk que sirve de evidencia.

El modelo parte del checkpoint base de Qwen3.5 de 0,8B y aplica una fase adicional de RL con GRPO (50 pasos, continuacion de una ronda previa "rl5") usando una recompensa compuesta: 0,5 por coincidencia exacta de la respuesta y 0,5 por coincidencia del chunk_id de evidencia. Antes de esta fase, el autor habia construido un "model soup" promediando los pesos de tres modelos fine-tuned (r6, r11 y r8) entrenados con datos de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa combinados con preguntas de dos pasos generadas de forma mecanica.

Resulta relevante para desarrolladores que construyen pipelines RAG ligeros en japones con restricciones de recursos: un modelo de menos de mil millones de parametros especializado en localizar evidencia en un contexto dado es util para despliegue en GPU de consumo o CPU, y su formato de salida estructurado ({"answer", "chunk_id"}) facilita la integracion en sistemas de verificacion de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 873.438.784 (aproximadamente 0,87B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation (conversational) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5 (transformer decoder-only), del que se hereda el checkpoint base Qwen/Qwen3.5-0.8B bajo licencia Apache 2.0. Sobre ese base se aplico ajuste fino con LoRA y posterior fusion de pesos. El autor documenta que el punto de partida es un modelo soup: la media aritmetica elemento a elemento (peso de 1/3 cada uno) de tres modelos fine-tuned previamente:

- **r6**: entrenado con JSQuAD train, JEMHopQA train y 7.048 preguntas de dos pasos generadas mecanicanmente a partir de JSQuAD, JaQuAD y auto-wiki-qa (preguntas encadenadas mediante el titulo del articulo).
- **r11**: datos de r6 mas 3.090 preguntas de dos pasos en serie generadas del mismo modo, con ejemplos negativos que incluyen otro chunk del mismo articulo.
- **r8**: datos de r6 mas preguntas de dos pasos en serie con documentos distractores.

Sobre ese soup (s3r8) se ejecuto la fase actual **rl6-s50**: 50 pasos de RL con GRPO usando LoRA, continuacion de una ronda previa (rl5). La funcion de recompensa combina 0,5 por coincidencia exacta de la respuesta y 0,5 por coincidencia del chunk_id de evidencia. El formato de entrada replicar el `answer_prompt` del notebook de envio, y la salida esperada es un JSON con las claves `answer` y `chunk_id`. Los datos de evaluacion propios no se usaron en entrenamiento segun el autor.

Datos de origen de los datasets: JSQuAD (JGLUE, CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0). Los chunks distribuidos derivan de Wikipedia en japones (CC BY-SA 4.0). No se documenta token count total de entrenamiento ni si hubo RLHF/DPO adicionales.

## Capacidades

- Generacion de respuestas extractivas sobre contexto recuperado en japones, con identificacion del chunk de evidencia (`chunk_id`).
- Salida estructurada en JSON con los campos `answer` y `chunk_id`, disenada para serializacion directa en pipelines RAG.
- Razonamiento de dos pasos: las preguntas de entrenamiento incluyen cadenas de dos preguntas encadenadas por articulo, lo que induce a seguir referencias dentro del contexto.
- Manejo de documentos distractores y negativos del mismo articulo (segun los datos de r8 y r11).
- Fase de aprendizaje por refuerzo orientada a exactitud de la respuesta y a la precisión en la seleccion de la evidencia.
- Capacidad conversacional declarada en los tags del Hub (pipeline text-generation, conversacional).
- No disponible: tool calling, function calling, capacidades de agente multi-turno generales, vision, audio ni modo thinking documentados.

## Casos de uso

- **Buscador interno sobre normativa o documentacion corporativa en japones**: el modelo recibe la pregunta y los chunks recuperados y devuelve la respuesta junto con el identificador del fragmento fuente, lo que permite mostrar enlaces verificables al documento original sin post-procesar la salida.
- **Verificacion de citas en pipelines RAG**: como la salida incluye `chunk_id`, puede usarse como etapa de comprobacion que filtra respuestas cuyo chunk de evidencia no coincide con la fuente esperada, util en flujos de control de calidad.
- **Sistemas de preguntas y respuestas sobre Wikipedia en japones**: es su dominio de entrenamiento directo (JSQuAD, JaQuAD, auto-wiki-qa); encaja en notebooks de competicion o demos de QA extractivo con datos de enciclopedia.
- **Asistente de consulta de manuales tecnicos o fichas de producto en japones**: la capacidad de seguir referencias de dos pasos permite responder preguntas del tipo "que modelo usa el articulo X", navegando dentro del contexto recuperado.
- **Despliegue en entornos con GPU limitada o CPU**: con 873M de parametros y pesos safetensors en 1,8 GB, cabe en GPU de consumo (por ejemplo, RTX 3060 de 12 GB en fp16) y puede ejecutarse en servidores sin aceleracion dedicada, lo que reduce coste frente a modelos de 7B o mayores.
- **Etapa de reordenamiento o reranking de chunks en buscadores**: al devolver el chunk_id de evidencia, se puede integrar como componente que selecciona cual de los fragmentos recuperados es el que sustenta la respuesta.
- **Prototipado rapido de RAG en japones**: el formato de salida fijo y el bajo coste de inferencia facilitan iterar sobre el prompt y el esquema de recuperacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye en la model card puntuaciones de evaluacion (JSQuAD F1, exact match ni otros) para esta version rl6-s50; unicamente describe la construccion de la recompensa y los datos de entrenamiento.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 1,7 GB en fp16 (dos bytes por parametro para 873M) mas el coste de la KV cache; en cuantizacion de 8 bits, en torno a 0,9-1 GB; en 4 bits, en torno a 0,5-0,6 GB. Valores orientativos, no publicados por el autor.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en fp16 (por ejemplo, RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, A100, H100). Tambien es viable en CPU, con latencia mayor.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU de gama media actual.
- **Opciones de despliegue**: los pesos se publican en safetensors, por lo que el servidor recomienda inferencia con el stack de Qwen3.5 (transformers, vLLM o TGI). El repo no incluye GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. No se documenta compatibilidad explicita con ninguna de estas opciones.
- **Latencia y throughput**: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s50 | 0,87B | no disponible | Lector RAG JA, salida JSON con chunk_id | Apache 2.0 | Hugging Face (411 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B | no disponible en la informacion | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 | no disponible (soup de 3 checkpoints de 0,87B) | no disponible | Punto de partida del soup antes del RL | Apache 2.0 | Hugging Face (referido en la model card) |

No se dispone de datos de benchmarks ni de redes de modelos comparables de la misma tarea (lector RAG en japones con salida de chunk_id) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma**: el modelo esta entrenado solo para japones; el uso con castellano u otros idiomas no esta soportado y probablemente degradara la calidad de forma significativa.
- **Formato de entrada acoplado**: el prompt sigue el formato `answer_prompt` del notebook de envio del autor; desviarse de ese formato puede producir salidas JSON malformadas o respuestas incorrectas.
- **Alcance de dominio**: esta optimizado para preguntas sobre Wikipedia en japones y datasets similares (JSQuAD, JaQuAD, JEMHopQA); su comportamiento en dominios fuera de esa distribucion (documentos legales, corte, medicina) no esta evaluado.
- **Riesgo de alucinacion**: como todo modelo generativo de 0,87B, puede producir respuestas que no aparecen en el contexto recuperado, aunque la recompensa del RL penalice chunk_id incorrectos; no hay evaluacion publicada de la tasa de alucinacion.
- **Estado de entrenamiento corto**: la fase RL son 50 pasos sobre un soup ya previamente fine-tuned; el autor no publica metricas que cuantifiquen la mejora frente al punto de partida s3r8.
- **Licencia**: los pesos del modelo estan bajo Apache 2.0, pero los datos de entrenamiento estan bajo CC BY-SA 4.0 y CC BY-SA 3.0 (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa, chunks de Wikipedia). Aunque la obra derivada se distribuye como Apache 2.0, conviene revisar las obligaciones de atribucion y comparticion de las licencias CC BY-SA de los datos de origen si se reutiliza el modelo en produccion.
- **Trazabilidad y soporte**: el modelo lo publica un usuario individual (ryusuke8318) con una ficha basada en la de un checkpoint anterior (s3r8), y la descripcion del rl6-s50 es muy breve; no hay informe tecnico, ficha de evaluacion ni mantenimiento documentado.
- **Contexto**: no se publica la longuitud de contexto soportada por el checkpoint ni el tamano de chunk con el que se entreno; en produccion con chunks grandes conviene validar el comportamiento frente a truncamiento por turno.

## Enlaces

- [Modelo en Hugging Face: ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s50](https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s50)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [JSQuAD (JGLUE)](https://github.com/yahoojapan/JGLUE)
- [JEMHopQA](https://github.com/aiishii/JEMHopQA)
- [JaQuAD](https://github.com/SkelterLabsInc/JaQuAD)
- [auto-wiki-qa](https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa)
