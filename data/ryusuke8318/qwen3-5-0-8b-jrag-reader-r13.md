# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r13

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r13 es un ajuste fino (fine-tuning) por LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Su proposito es actuar como "lector" (reader) en tareas de generacion aumentada por recuperacion (RAG) sobre la Wikipedia en japones: recibe una pregunta junto con fragmentos de documentos recuperados y devuelve un JSON con la respuesta y el identificador del fragmento (`chunk_id`) que la respalda.

El modelo parte de los 873.438.784 parametros de Qwen3.5-0.8B (segun los metadatos del Hub) y aplica un LoRA de rango 32 con tasa de aprendizaje 0,0002 durante una epoca. Su pipeline declarado es `text-generation`, aunque las etiquetas del Hub incluyen `image-text-to-text`, lo que sugiere que el modelo base es multimodal; la model card no detalla capacidades de vision para este ajuste.

Es relevante como ejemplo de especializacion narrow de un modelo pequeno para una tarea concreta de extraccion de respuestas con atribucion de fuente, y porque documenta de forma transparente sus datos de entrenamiento y sus fuentes (JSQuAD, JaQuAD, JEMHopQA y auto-wiki-qa), todas con licencias CC BY-SA. Se publica bajo Apache-2.0 y ocupa aproximadamente 1,8 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Qwen3.5-0.8B; no detallada en la model card) |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF/AWQ) |
| Idiomas soportados | No disponibles (entrenado para japones según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Qwen3.5-0.8B, mas alla de indicar que se trata del checkpoint oficial de Qwen publicado en el Hub bajo Apache-2.0. El ajuste se realizo mediante LoRA de rango 32, con tasa de aprendizaje 0,0002 y una epoca de entrenamiento. El formato de entrada replica el `answer_prompt` del notebook de entrega del curso "LLM講座2 2026", y la salida esperada es un JSON con las claves `answer` y `chunk_id`.

Los datos de entrenamiento consisten en: JSQuAD train, JEMHopQA train, y preguntas de dos pasos construidas de forma mecanica enlazando preguntas de JSQuAD, JaQuAD y auto-wiki-qa mediante el titulo de articulo; ademas, se anadieron problemas sinteticos con documentos re-recuperados (de una y dos etapas), generados con reglas, en los que aproximadamente el 70 % de los casos se inserta el chunk correcto, la mitad reordena los documentos y se eliminan parentesis en etiquetas de calendario japones. No se menciona el uso de RLHF o DPO.

Las fuentes de datos declaradas son JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y un conjunto de chunks distribuido en el curso. Las modificaciones consistieron en filtrar, combinar por reglas y reformatear para entrenamiento; no se uso generacion por LLM ni revision humana para componer las preguntas de dos pasos.

## Capacidades

- Generacion de respuestas de lectura comprensiva sobre fragmentos de documentos en japones.
- Salida estructurada en JSON con `answer` y `chunk_id` para atribucion de la respuesta a un fragmento concreto.
- Razonamiento de dos pasos (preguntas multi-hop) sobre documentos encadenados.
- Manejo de documentos reordenados y ruido en la recuperacion (entrenado con permutaciones y chunks distractores).
- Generacion de texto conversacional segun el pipeline declarado.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en japones.
- Tool calling, agentes, vision, audio, modo de razonamiento explicito: no disponibles o no documentados en la model card.

## Casos de uso

- Sistemas RAG sobre Wikipedia en japones: el modelo actua como lector final que recibe pregunta y chunks recuperados y devuelve la respuesta junto con el `chunk_id` de mayor evidencia, facilitando la trazabilidad de las citas.
- Question answering con atribucion de fuente: al emitir el identificador de fragmento, permite mostrar al usuario de que documento proviene la respuesta, algo util en buscadores corporativos y bases de conocimiento internas.
- Evaluacion de pipelines de recuperacion: al estar entrenado con documentos reordenados y distractores, sirve para medir la robustez del modulo de ranking sin cambiar el reader.
- Preguntas multi-hop en dominios enlazados: el entrenamiento con preguntas de dos pasos mediante titulo de articulo lo hace apto para consultas del tipo "quien fue X de Y" donde la primera respuesta identifica la entidad de la segunda.
- Prototipado y experimentacion academica: el modelo cabe en una GPU de consumo y permite iterar rapido sobre prompts tipo `answer_prompt` en cursos y hackathones de RAG.
- Extraccion estructurada en pipelines de datos: la salida JSON (`answer`, `chunk_id`) puede consumirse programaticamente por un orquestador que valide el chunk citado contra el indice de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2 GB con pesos en bf16/fp16 (873 M de parametros); alrededor de 0,9-1,1 GB con cuantizacion de 8 bits y 0,5-0,7 GB con cuantizacion de 4 bits (estimaciones teoricas; no se listan variantes cuantizadas publicadas).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bf16 (RTX 3050, RTX 4060, T4); A100/H100 no aportan ventaja relevante para un modelo de este tamano.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en RTX 3060, RTX 4060, RTX 4070 o superiores y en portatiles con 4-8 GB de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con `endpoints_compatible` del Hub, y en principio vLLM/TGI por peso safetensors; llama.cpp/Ollama requeririan convertir los pesos a GGUF, no se distribuyen en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r13 | 873 M | No disponible | Reader RAG japones (JSON con chunk_id) | Apache-2.0 | Hugging Face (157 descargas) |
| Qwen/Qwen3.5-0.8B | 873 M (aprox.) | No disponible | Modelo generalista multimodal/textual | Apache-2.0 | Hugging Face |
| Otros readers RAG japoneses | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion publica sobre modelos comparables especificamente entrenados como readers RAG en japones con salida estructurada de `chunk_id`.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos de Qwen3.5-0.8B y de los corpus de Wikipedia en japones y datos derivados de JSQuAD, JaQuAD y JEMHopQA; la model card no reporta analisis de sesgos.
- Alucinacion: al ser un modelo de 0,8 B especializado en lectura, puede emitir respuestas plausibles pero no presentes en los fragmentos; el `chunk_id` ayuda a verificar, pero no garantiza que la respuesta coincida con el fragmento citado.
- Limitaciones de idioma: el entrenamiento es en japones y la model card no documenta capacidades multilingues; no se recomienda su uso fuera de japones.
- Formato de prompts: el modelo espera el formato del `answer_prompt` del notebook del curso y devuelve JSON; fuera de ese contrato puede degradar.
- Longitud de contexto: no documentada, lo que complica estimar cuantos chunks puede recibir simultaneamente.
- Licencia: los pesos se publican bajo Apache-2.0, pero los datos de entrenamiento son CC BY-SA (4.0 y 3.0), lo que introduce obligaciones de atribucion y comparticion si se redistribuyen derivados del dataset.
- Trazabilidad de entrenamiento: la model card indica que parte de los datos sinteticos se generaron por reglas sin revision humana ni LLM; los errores en esas reglas pueden propagarse al modelo.
- Produccion: no hay benchmarks, ni ficha de tokenizacion detallada, ni versiones cuantizadas verificadas, ni informacion de latencia; deberia validarse con un conjunto propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r13
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
