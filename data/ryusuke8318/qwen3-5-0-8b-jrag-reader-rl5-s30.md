# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s30

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s30 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318 en Hugging Face. Se trata de un "reader" (lector) especializado en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe una pregunta junto con un conjunto de chunks recuperados y devuelve un JSON con la respuesta y el identificador del chunk que la respalda. El modelo parte de un "model soup" previo (s3r8) y se entrena adicionalmente con aprendizaje por refuerzo (GRPO) durante 30 pasos.

La relevancia del modelo es acotada y muy especifica: no es un modelo de proposito general, sino un componente de un pipeline RAG japones, probablemente orientado a una competicion o benchmark concreto. Su tamano reducido (873 millones de parametros) lo hace desplegable en hardware modesto, y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

Arquitectura y contexto del modelo base no estan documentados en la informacion proporcionada; solo se conoce la familia (qwen3_5) y el numero exacto de parametros del checkpoint publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, detalles no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B (Apache-2.0), ajustado mediante LoRA e integrado en los pesos finales. El punto de partida es s3r8, un "model soup": la media elemento a elemento de tres ajustes previos (r6, r11 y r8), cada uno entrenado con LoRA sobre el mismo modelo base. Sobre ese punto de partida se aplica un entrenamiento adicional de refuerzo con GRPO durante 30 pasos, usando una recompensa compuesta: 0,5 x coincidencia exacta de la respuesta + 0,5 x coincidencia del chunk_id de evidencia. El entrenamiento de refuerzo tambien se realiza con LoRA.

Los datos de entrenamiento de los modelos previos combinan JSQuAD (train), JEMHopQA (train), JaQuAD (train) y auto-wiki-qa, con generacion mecanica de preguntas de dos saltos a partir de nombres de articulos y chunks. Las fuentes estan bajo licencias CC BY-SA 3.0 y 4.0. El formato de entrada replica el `answer_prompt` del notebook de envio, y la salida es un JSON con las claves `answer` y `chunk_id`. No se han utilizado los ficheros de preguntas de la competicion en el entrenamiento.

## Capacidades

- Generacion de respuestas extractivas sobre contexto recuperado en japones.
- Seleccion del chunk de evidencia (`chunk_id`) que respalda la respuesta.
- Salida estructurada en JSON con dos campos (`answer`, `chunk_id`).
- Razonamiento de dos saltos sobre documentos (entrenado con preguntas multi-salto generadas mecanicamente).
- Manejo de contextos con chunks distractores o confusos (incluidos en el entrenamiento de r11 y r8).
- Uso como componente "reader" dentro de un pipeline RAG.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Pipeline RAG sobre Wikipedia japonesa: el modelo recibe la pregunta del usuario junto con los chunks recuperados por un retriever y devuelve la respuesta y el chunk de evidencia, integrandose como etapa final del pipeline.
- Atencion al cliente en japones con base documental: se puede usar para responder preguntas frecuentes a partir de una base de conocimiento interna, devolviendo ademas la referencia exacta del documento consultado.
- Verificacion de citas y trazabilidad: al devolver el `chunk_id`, permite auditar que fragmento respalda cada respuesta, util en entornos donde se exige justificar la informacion.
- Preguntas de dos saltos sobre documentacion tecnica: adecuado para consultas que requieren combinar informacion de varios fragmentos, gracias al entrenamiento con preguntas multi-salto.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parametros, puede ejecutarse en CPU o en GPU de consumo, lo que facilita prototipos y entornos edge.
- Evaluacion de calidad de retrievers: al medir la coincidencia del `chunk_id` devuelto frente al esperado, sirve como juez para comparar estrategias de recuperacion.
- Extraccion de respuestas en tareas de question answering japones: util para procesar lotes de preguntas sobre corpus documentales y generar pares pregunta-respuesta-evidence.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8 GB en fp16/bf16 para los 873 millones de parametros; en cuantizacion de 8 bits o 4 bits se reduce por debajo de 1 GB (estimacion a partir del tamano del repo, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente en fp16.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de consumo, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp/Ollama si se generan pesos GGUF (no confirmado), vLLM y TGI (compatibilidad no confirmada para esta familia).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s30 | 873 M | no disponible | Apache-2.0 | Reader RAG japones |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Modelo general |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (punto de partida) | ~0,8 B | no disponible | Apache-2.0 | Reader RAG japones |
| Modelos reader RAG japoneses de tamano similar | no disponible | no disponible | variable | RAG/extractivo |

La comparativa con alternativas externas no puede completarse con la informacion disponible; los unicos puntos de referencia documentados son el modelo base y el checkpoint previo s3r8.

## Limitaciones y advertencias

- Modelo altamente especializado: no esta pensado para generacion abierta ni conversacion general; su rendimiento fuera del formato de `answer_prompt` no esta documentado.
- Solo japones: no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de alucinacion: aunque devuelve un `chunk_id`, no hay garantia de que la respuesta sea fiel al chunk citado; conviene validar en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Entrenamiento de refuerzo muy corto (30 pasos): el impacto real del ajuste RL no esta cuantificado.
- Datos de entrenamiento derivados de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa bajo CC BY-SA; aunque el modelo se distribuye con Apache-2.0, conviene revisar las obligaciones de atribucion de las fuentes de datos si se redistribuye.
- La model card esta redactada en japones y la documentacion tecnica es escasa; no se detallan hiperparametros, contexto maximo ni formato exacto de prompt mas alla de la referencia al notebook.
- Sin informacion sobre sesgos especificos; al entrenarse sobre Wikipedia japonesa, puede heredar los sesgos de esa fuente.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
