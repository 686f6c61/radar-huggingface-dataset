# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r9

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r9 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318 en Hugging Face y orientado a tareas de RAG (generacion aumentada por recuperacion) sobre Wikipedia en japones. El modelo actua como "lector" (reader) en pipelines de JRAG, es decir, recibe un contexto documental y una pregunta, y produce una respuesta estructurada en formato JSON con la clave `answer` y el identificador del fragmento (`chunk_id`) utilizado como evidencia.

El entrenamiento se ha centrado en "preguntas en serie de dos etapas": consultas encadenadas que requieren combinar informacion de dos fragmentos consecutivos, un patron habitual en tareas de razonamiento multi-salto de JEMHopQA. Para ello se emplearon 3.090 ejemplos de preguntas encadenadas y 1.500 ejemplos adicionales heredados de la iteracion r6, generados mediante reglas y plantillas a partir de los conjuntos de entrenamiento de auto-wiki-qa, JSQuAD y JaQuAD (sin uso de LLM para la generacion).

Con 873.438.784 parametros (aproximadamente 0,87 mil millones), el modelo esta disenado para ejecutarse en hardware modesto, lo que lo hace relevante para equipos que necesitan un lector especializado en japones dentro de un pipeline de recuperacion y generacion sin depender de modelos de gran escala. Su licencia Apache 2.0 facilita su integracion comercial, aunque los datos de entrenamiento proceden de fuentes con licencias CC BY-SA que conviene considerar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, ajuste fino LoRA fusionado) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha ajustado mediante LoRA con rank 32, tasa de aprendizaje 1e-4, una epoca de entrenamiento y precision bf16, tras lo cual los pesos LoRA se fusionaron en el modelo base. La arquitectura subyacente es un transformer autoregresivo estandar heredado de la familia Qwen3.5, con capacidad de generacion de texto y conversacion. No se dispone de informacion sobre la longitud de contexto nativa del modelo base en la informacion proporcionada.

El conjunto de entrenamiento combina 3.090 ejemplos de preguntas en serie de dos etapas y 1.500 ejemplos de la iteracion r6. Las preguntas encadenadas se construyeron de forma determinista, sin LLM, uniendo preguntas de los conjuntos de entrenamiento de auto-wiki-qa, JSQuAD y JaQuAD mediante reglas y plantillas. Los documentos de contexto se seleccionaron a partir de los fragmentos de evidencia de primera y segunda etapa, complementados con fragmentos de otros articulos semanticamente cercanos obtenidos mediante embeddings de Ruri (Ruri embeddings), lo que introduce distractores que el modelo debe aprender a descartar. El conjunto de evaluacion propio (dev/test) no se incluyo en el entrenamiento.

## Capacidades

- Generacion de texto en japones orientada a respuestas extractivas sobre contexto documental.
- Razonamiento multi-salto limitado a preguntas encadenadas de dos etapas.
- Salida estructurada en JSON con el formato `{"answer", "chunk_id"}`, adecuada para integracion programatica en pipelines de RAG.
- Seleccion de fragmento de evidencia (chunk) entre distractores semanticamente cercanos.
- Formato de entrada compatible con el `answer_prompt` del notebook de referencia para la tarea.
- Capacidad conversacional declarada en los tags del Hub, heredada del modelo base.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Lector en pipelines de RAG sobre Wikipedia en japones: el modelo recibe un conjunto de fragmentos recuperados y devuelve una respuesta con el `chunk_id` de evidencia, permitiendo trazabilidad en la respuesta final.
- Atencion al cliente en japones con base de conocimiento: integrado tras un recuperador vectorial, el modelo puede responder consultas concretas citando el fragmento exacto de la documentacion interna.
- Busqueda documental con evidencia: sistemas de compliance o auditoria en japones que necesitan devolver no solo la respuesta sino tambien el documento fuente.
- Preguntas encadenadas sobre documentacion tecnica o normativa: el ajuste especifico en preguntas de dos etapas lo hace adecuado para consultas que requieren combinar dos pasajes.
- Filtrado y re-ranking de fragmentos recuperados: el `chunk_id` de salida permite utilizar el modelo como verificador de relevancia en la etapa de reranking.
- Despliegue en entornos con hardware limitado: con menos de 1.000 millones de parametros, es viable ejecutarlo en CPU o GPU consumer para tareas de lectura de documentos en japones.
- Evaluacion comparativa de tecnicas de JRAG: por su tamano y formato reproducible (LoRA fusionado, Apache 2.0), sirve como linea base en experimentos academicos de RAG en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de un conjunto de evaluacion propio (dev/test) basado en los fragmentos de evidencia y articulos no incluidos en entrenamiento, pero no proporciona cifras de rendimiento (EM, F1, exact match en `chunk_id`, etc.) en la informacion accesible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,8 GB para los pesos (coherente con el tamano del repositorio de 1,8 GB), mas el espacio de activaciones y KV cache; en la practica se recomienda al menos 4 GB de VRAM para contexto moderado.
- En cuantizacion a 8 bits o 4 bits, la huella de memoria se reduce aproximadamente a la mitad y a una cuarta parte respectivamente, aunque no se han publicado checkpoints GGUF especificos en el repositorio.
- Cabe en GPU consumer: RTX 3060 (12 GB), RTX 3070, RTX 4060, RTX 4090 y similares; tambien es viable en CPU para cargas de baja concurrencia.
- GPU de datacenter recomendadas: A100 o H100 para despliegue con alta concurrencia o lotes grandes; T4 o L4 para inferencia economica.
- Opciones de despliegue: al ser pesos safetensors de un modelo Qwen3.5, es compatible con vLLM, Hugging Face Transformers y TGI; la conversion a GGUF para llama.cpp u Ollama seria posible pero no se distribuye en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada. La siguiente tabla recoge los datos disponibles.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r9 | 873.438.784 | No disponible | Lector RAG en japones, LoRA fusionado | Apache 2.0 | Hugging Face (248 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B (aprox.) | No disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en japones; su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- El formato de salida esperado es JSON con `{"answer", "chunk_id"}`; fuera de ese esquema el modelo puede degradarse, por lo que se recomienda validacion estricta en produccion.
- Riesgo de alucinacion: aunque el entrenamiento introduce distractores y exige identificar el fragmento de evidencia, no se han publicado metricas que cuantifiquen la tasa de respuestas incorrectas o de `chunk_id` erroneos.
- El ajuste se ha realizado solo durante una epoca sobre 4.590 ejemplos, lo que limita la cobertura de dominios y estilos de pregunta fuera de los patrones de JSQuAD, JaQuAD, JEMHopQA y auto-wiki-qa.
- Los datos de entrenamiento proceden de JSQuAD (CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), auto-wiki-qa (CC BY-SA 4.0) y fragmentos derivados de Wikipedia en japones (CC BY-SA 4.0). Aunque el modelo se publica bajo Apache 2.0, las obligaciones de atribucion y comparticion de las licencias CC BY-SA de los datos subyacentes deben evaluarse antes de uso comercial o redistribucion.
- La model card no documenta la longitud de contexto nativa ni el esquema de cuantizacion, lo que dificulta planificar despliegues con contexto largo.
- No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K, JGLUE o similares), lo que impide validar su rendimiento frente a alternativas.
- El autor del repositorio es un usuario individual (ryusuke8318) y el modelo tiene 0 likes y 248 descargas, lo que no garantiza mantenimiento continuado ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
