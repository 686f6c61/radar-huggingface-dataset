# theboulder123/kenyan-llama-3.2-1b-lora

## Resumen

`theboulder123/kenyan-llama-3.2-1b-lora` es un repositorio de Hugging Face publicado por el usuario theboulder123 que, segun su model card, contiene un stack de entrenamiento local e inferencia RAG para un asistente conversacional multilingue orientado a ingles, suajili (kiswahili), kikuyu (gikuyu), luo (dholuo) y kamba (kikamba). El objetivo declarado es reducir alucinaciones mediante recuperacion aumentada por generacion (RAG) residente en CPU y una etapa de alineacion ORPO/DPO que penaliza cifras inventadas, respuestas sin respaldo documental y cambios de idioma.

Existe una discrepancia relevante entre el identificador del repositorio, que sugiere un ajuste LoRA sobre Llama 3.2 1B, y el contenido de la model card, que describe el uso de `Qwen/Qwen2.5-3B-Instruct` como modelo base con QLoRA de 4 bits en NF4. El repositorio ocupa 1,4 GB, lo que es coherente con pesos de un modelo de 1B en safetensors, pero no con un modelo de 3B completo. No se especifica que artefacto concreto contiene el repositorio (adaptador LoRA, pesos fusionados o mezcla de ambos).

El proyecto esta disenado para ejecutarse en un portatil con NVIDIA RTX 4060 de 8 GB de VRAM y 32 GB de RAM, lo que lo situa en el segmento de experimentacion local de bajo coste. El numero de descargas (13) y de likes (1) indica que se trata de un proyecto personal con muy poca adopcion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con ajuste LoRA/QLoRA (base declarada en la model card: Qwen2.5-3B-Instruct; el ID del repo sugiere Llama 3.2 1B) |
| Parametros totales | no disponible (el ID apunta a 1B; la model card menciona una base de 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento SFT (`max_seq_length=1024`); contexto de inferencia no disponible |
| Tipos de cuantizacion | QLoRA 4 bits NF4 para entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles, suajili (kiswahili), kikuyu (gikuyu), luo (dholuo) y kamba (kikamba), segun la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag del repositorio); tamano del repo 1,4 GB |

## Arquitectura y entrenamiento

La model card describe un pipeline de ajuste en tres etapas sobre un modelo base instruido. La primera etapa es un SFT multitarea con un dataset que limita la tarea de traduccion a aproximadamente el 30 % para evitar el colapso del modelo hacia traductor, y que mezcla conversaciones multi-turno en contextos kenianos, cambio de codigo (code-switching), preguntas y respuestas verificadas con contexto de referencia (`[REFERENCE CONTEXT]`) y ejemplos de absteccion localizada en los cinco idiomas. La perdida se calcula unicamente sobre las respuestas del asistente (assistant-only completion loss), con `max_seq_length=1024` y checkpointing automatico con reanudacion (`--resume`).

La segunda etapa es una alineacion ORPO/DPO que penaliza la fabricacion de numeros, las conjeturas sin respaldo y la deriva de idioma. La tercera componente es un sistema RAG hibrido residente en CPU que combina BM25 con el modelo de embeddings `intfloat/multilingual-e5-small`, verifica numeros de varios digitos y el idioma de la respuesta antes de emitirla, y se abstiene cuando falta evidencia. El entrenamiento se plantea con QLoRA de 4 bits en NF4 y el optimizador `paged_adamw_8bit`, disenado para caber en 8 GB de VRAM.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y en cuatro lenguas kenianas (suajili, kikuyu, luo y kamba).
- Traduccion entre los idiomas cubiertos, aunque limitada a proposito a alrededor del 30 % del dataset para evitar el colapso de la tarea conversacional.
- Manejo de cambio de codigo (code-switching) entre ingles y lenguas locales.
- Respuestas condicionadas a contexto recuperado (RAG) con verificacion de cifras y de idioma.
- Absteccion explicita y localizada cuando no hay informacion verificada, con mensajes del tipo "I do not have verified information..." en los cinco idiomas.
- Alineacion anti-alucinacion mediante ORPO/DPO orientada a penalizar numeros fabricados y conjeturas sin respaldo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de atencion ciudadana en suajili y lenguas locales: el modelo puede mantener conversaciones multi-turno con absteccion cuando falta evidencia, lo que reduce el riesgo de respuestas inventadas en consultas administrativas o de salud publica.
- Traduccion asistida ingles-suajili en entornos educativos: la mezcla de tareas de traduccion en el dataset permite cubrir traduccion basica entre los idiomas soportados, aunque con calidad limitada por el tope del 30 %.
- Chatbot con base de conocimiento local en un portatil sin GPU dedicada para la parte RAG: el pipeline BM25 mas `multilingual-e5-small` corre en RAM del sistema (32 GB) y no consume VRAM, lo que permite desplegar el asistente en equipos modestos.
- Prototipado de investigacion sobre alineacion anti-alucinacion: el repositorio incluye scripts de preparacion de datos, SFT, ORPO/DPO y evaluacion (`prepare_sft.py`, `train_sft.py`, `train_align.py`, `eval_chat`), utiles para reproducir experimentos de absteccion y fidelidad al contexto.
- Evaluacion de cambio de codigo en contextos kenianos: el dataset mezcla conversaciones con code-switching, lo que permite estudiar el comportamiento del modelo en registros mixtos ingles-lengua local.
- Generacion de respuestas con verificacion de cifras: la capa de guardrails comprueba numeros de varios digitos antes de imprimir la respuesta, adecuada para tareas donde una cifra erronea tiene coste alto.
- Formacion y docencia: el runbook de una sola orden (`upgrade_chatbot`) y el checkpointing cada 250 pasos facilitan demostraciones en aula con hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento se plantea con QLoRA de 4 bits NF4 para caber en 8 GB de VRAM; la inferencia del modelo base de 1B o 3B en cuantizacion de 4 bits cabe en el mismo rango.
- GPU objetivo declarada: NVIDIA RTX 4060 de 8 GB de VRAM, junto con 32 GB de RAM del sistema.
- Cabe en GPU consumer: si, en el rango de 8 GB de VRAM segun la model card.
- Opciones de despliegue: el repositorio proporciona un pipeline propio (`run_pipeline.py` con pasos `build_rag`, `prepare_sft`, `train`, `train_align`, `eval_chat` y `chat`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Componente RAG: BM25 mas `intfloat/multilingual-e5-small` en CPU, con 0 MB de VRAM segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theboulder123/kenyan-llama-3.2-1b-lora | no disponible (ID sugiere 1B; card menciona base de 3B) | 1024 en entrenamiento | ingles, suajili, kikuyu, luo, kamba | no disponible | Hugging Face, 13 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | multilingue | no disponible en esta ficha | Hugging Face, base declarada en la model card |
| Llama 3.2 1B Instruct | 1B | no disponible en esta ficha | multilingue | no disponible en esta ficha | Hugging Face, base sugerida por el ID del repo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ambiguedad sobre el artefacto: el ID del repositorio indica un LoRA sobre Llama 3.2 1B, mientras que la model card describe un ajuste sobre Qwen2.5-3B-Instruct. El tamano del repo (1,4 GB) es mas coherente con un modelo de 1B que con uno de 3B. Conviene verificar el contenido antes de usarlo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; la licencia del modelo base subyacente tampoco se detalla en la informacion proporcionada.
- Riesgo de alucinacion: el propio proyecto se define como orientado a reducir alucinaciones mediante RAG y ORPO/DPO, lo que implica que el modelo base sin esas capas tiene tendencia a fabricar informacion.
- Contexto limitado: el entrenamiento SFT usa `max_seq_length=1024`, lo que restringe la ventana efectiva para documentos largos en el pipeline RAG.
- Cobertura linguistica no verificada: los cinco idiomas se declaran en la model card, pero no hay evaluaciones publicadas de calidad por idioma.
- Adopcion muy baja: 13 descargas y 1 like; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Dependencia de hardware especifico: el runbook esta escrito para Windows PowerShell y una RTX 4060 de 8 GB; no se documenta soporte para otros entornos.
- Sin benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni de fidelidad RAG, por lo que no se puede comparar objetivamente con alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theboulder123/kenyan-llama-3.2-1b-lora
- Modelo base declarado en la model card: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo de embeddings citado para el RAG: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo base sugerido por el ID del repositorio: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
