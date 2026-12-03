# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s20

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s20 es un ajuste fino de tipo "reader" (lector) para tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. Lo publica el usuario ryusuke8318 y parte del modelo base Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 873 millones de parametros. El modelo no es un asistente general, sino un componente especializado: recibe una pregunta y un conjunto de fragmentos (chunks) recuperados y devuelve un JSON con la respuesta y el identificador del fragmento que la sustenta.

La version rl5-s20 se obtiene aplicando un paso de aprendizaje por refuerzo con GRPO sobre un checkpoint previo denominado Reader-s3r8. La recompensa combina al 50 % la coincidencia exacta de la respuesta y al 50 % la coincidencia del chunk_id de evidencia, lo que empuja al modelo a citar correctamente la fuente ademas de acertar el texto. El entrenamiento se hace con LoRA y solo 20 pasos, de ahi el sufijo s20.

Su relevancia es practica: demuestra que un modelo de menos de mil millones de parametros puede especializarse en extraccion de respuestas con atribucion de evidencia para un idioma concreto (japones) y desplegarse en hardware modesto. La licencia Apache-2.0 del modelo base facilita su reutilizacion, aunque los datos de entrenamiento arrastran obligaciones CC BY-SA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), ajustado con LoRA e integrado |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo solo contiene safetensors |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Metodo de ajuste | LoRA integrado + GRPO (20 pasos) sobre Reader-s3r8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer denso de decoder-only. Sobre el se aplica un ajuste fino con LoRA cuyos pesos se integran en el modelo final. La version rl5-s20 no parte directamente del base, sino de un checkpoint intermedio, Reader-s3r8, que a su vez es un "model soup": la media elemento a elemento de tres modelos entrenados por separado (r6, r11 y r8), todos ellos LoRA sobre Qwen3.5-0.8B.

Los datos de entrenamiento combinan JSQuAD (split train, CC BY-SA 4.0), JEMHopQA (train, CC BY-SA 4.0), JaQuAD (train, CC BY-SA 3.0) y el dataset auto-wiki-qa (CC BY-SA 4.0). A partir de ellos se construyen preguntas de dos etapas encadenando la pregunta con el titulo del articulo, y en las variantes r11 y r8 se anaden preguntas en serie con fragmentos negativos o distractores del mismo articulo. El formato de entrada replica el `answer_prompt` del notebook de envio y la salida esperada es un objeto JSON con las claves `answer` y `chunk_id`. La fase de refuerzo usa GRPO con una recompensa compuesta: 0,5 por coincidencia exacta de la respuesta y 0,5 por coincidencia del chunk_id de evidencia, aplicada durante 20 pasos. No se usaron los ficheros de preguntas de la competicion en el entrenamiento.

## Capacidades

- Extraccion de respuestas extractivas sobre fragmentos de Wikipedia en japones.
- Atribucion de evidencia: devuelve el chunk_id del fragmento que sustenta la respuesta en formato JSON.
- Manejo de preguntas de dos etapas (pregunta encadenada con el titulo del articulo).
- Discriminacion ante fragmentos distractores del mismo articulo, gracias a las variantes con negativos.
- Generacion de texto y modo conversacional segun los tags del repo, aunque su uso previsto es el de lector RAG.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue limitada al japones declarado en la model card.

## Casos de uso

- Pipeline RAG sobre Wikipedia japonesa: el modelo recibe la pregunta del usuario y los chunks recuperados por el retriever, y devuelve respuesta mas chunk_id. Es su proposito original y el escenario para el que fue entrenado.
- Verificacion de citas en buscadores internos: al exigir el chunk_id de evidencia, permite mostrar al usuario el pasaje exacto que respalda cada respuesta, reduciendo respuestas sin fuente.
- Preguntas encadenadas en asistentes documentales: soporta el formato de dos etapas (pregunta + titulo de articulo), util en interfaces donde el usuario pregunta primero por una entidad y luego por un atributo.
- Desambiguacion con distractores: en corpus con muchos pasajes similares (por ejemplo, articulos con secciones repetitivas), el entrenamiento con negativos del mismo articulo ayuda a seleccionar el fragmento correcto.
- Despliegue en edge o en CPU: con 873 millones de parametros y 1,8 GB en safetensors, puede servirse en entornos con poca VRAM o incluso en CPU para cargas por lotes, con la latencia que ello implique.
- Prototipado rapido de sistemas RAG en japones: al ser Apache-2.0 y de tamano reducido, sirve como lector por defecto en pruebas de concepto antes de escalar a modelos mayores.
- Evaluacion comparativa de retrievers: al fijar el lector, permite medir el impacto de distintos retrievers o estrategias de chunking sobre la calidad final de la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,8-2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB.
- Cuantizacion a 8 bits: aproximadamente 1 GB de pesos; a 4 bits, en torno a 0,5 GB, con la perdida de calidad que ello implique (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en centro de datos, A100 o H100 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, con holgura, incluso en tarjetas de gama media y en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers con safetensors es la via directa; vLLM, TGI, llama.cpp u Ollama requeririan conversion a los formatos correspondientes, no publicados en el repo.
- Latencia y throughput: no disponibles. Por el tamano, se espera baja latencia en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s20 | 873 M | no disponible | Lector RAG japones con evidencia | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Modelos QA japoneses tipo JSQuAD fine-tunes | variable | no disponible | QA extractivo japones | variable | Hugging Face |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; los modelos citados son referencias genericas de la misma categoria y tamano.

## Limitaciones y advertencias

- Especializado en japones: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Entrenado para un formato de prompt concreto (`answer_prompt`); fuera de ese formato el rendimiento puede degradarse.
- Solo 20 pasos de RL sobre un checkpoint previo: la mejora respecto a Reader-s3r8 puede ser marginal y no hay benchmarks publicados que la cuantifiquen.
- Riesgo de alucinacion: al ser un modelo pequeno, puede generar respuestas plausibles no presentes en los fragmentos; el chunk_id devuelto no garantiza por si solo la correccion.
- Los datos de entrenamiento incluyen JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa bajo CC BY-SA 3.0 y 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual a los derivados, a pesar de la licencia Apache-2.0 del modelo base.
- No se documentan sesgos especificos, pero al entrenar sobre Wikipedia japonesa hereda los sesgos de cobertura y redaccion de esa fuente.
- No hay informacion sobre longitud de contexto maxima ni sobre cuantizaciones validadas; conviene verificar ambos extremos antes de usarlo en produccion.
- El repo tiene 328 descargas y 0 likes: no hay validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
