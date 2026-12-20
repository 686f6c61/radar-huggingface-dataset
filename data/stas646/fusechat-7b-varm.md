# Stas646/FuseChat-7B-VaRM

## Resumen

FuseChat-7B-VaRM es un modelo de lenguaje conversacional de 7.241.748.480 parametros (aproximadamente 7,24 mil millones) obtenido mediante fusion de conocimiento (*knowledge fusion*) de varios modelos de chat de 7B. Lo desarrolla el equipo FuseAI (Sun Yat-sen University), autores del articulo arXiv:2402.16107, y esta publicado en Hugging Face bajo la cuenta Stas646 como replica del repositorio oficial FuseAI/FuseChat-7B-VaRM. Su modelo base es openchat/openchat_3.5, sobre el que se aplica la fusion de pesos y el ajuste con el dataset FuseAI/FuseChat-Mixture.

La relevancia del modelo radica en que, con solo 7B de parametros, alcanza 8,22 en MT-Bench, superando a modelos propietarios como Claude-2.1 (8,18) y GPT-3.5-Turbo-0314 (7,94) segun la tabla comparativa de la model card, y colocandose como referente entre los modelos abiertos de su tamano. La fusion de conocimiento combina las capacidades de varios modelos de chat (etiquetados en los tags como mistral, mixtral y solar) en un unico modelo denso, sin aumentar el coste de inferencia respecto a un 7B estandar.

El modelo esta orientado a generacion de texto y conversacion en ingles, con licencia Apache 2.0, pesos en safetensors y compatibilidad con transformers y text-generation-inference. No es un modelo multimodal ni incluye modo de razonamiento explicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de openchat/openchat_3.5, linaje Mistral-7B); fusion de conocimiento de varios modelos de chat 7B |
| Parametros totales | 7.241.748.480 (aproximadamente 7,24B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos nativos en safetensors; el repo ocupa 29,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

FuseChat-7B-VaRM emplea una arquitectura transformer densa de 7,24B de parametros, heredada de openchat/openchat_3.5, que a su vez se basa en la familia Mistral-7B. La innovacion principal no es arquitectonica sino metodologica: la fusion de conocimiento (*knowledge fusion*) descrita en el articulo arXiv:2402.16107. En lugar de entrenar desde cero o hacer un simple ensemble, se combinan los pesos de varios modelos de chat de 7B (los tags del repositorio mencionan mistral, mixtral y solar como modelos fuente) mediante un proceso de fusion alineado, seguido de un ajuste fino con el dataset FuseAI/FuseChat-Mixture. El resultado es un unico modelo denso que integra las habilidades conversacionales de los modelos fuente sin incrementar el coste de inferencia.

No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion exacta del dataset FuseChat-Mixture ni sobre el uso de RLHF o DPO en la informacion proporcionada. La model card indica que el modelo se construye sobre openchat/openchat_3.5 y se ajusta con FuseChat-Mixture, pero no detalla hiperparametros ni fases de alineacion. Tampoco se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con calidad de chat evaluada en MT-Bench (8,22).
- Razonamiento y conocimiento general: MMLU 5-shot de 63,71 y ARC-Challenge 25-shot de 62,88.
- Razonamiento matematico: GSM8k 5-shot de 63,46.
- Sentido comun y comprension del lenguaje: HellaSwag 10-shot de 84,25 y Winogrande 5-shot de 79,16.
- Veracidad: TruthfulQA 0-shot mc2 de 45,67.
- Soporte de conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo language de la model card.

## Casos de uso

- Asistente conversacional en ingles: el modelo puede gestionar dialogos multi-turno con calidad de chat de 8,22 en MT-Bench, adecuado para chatbots de proposito general donde se busca un 7B con rendimiento cercano a modelos propietarios como Claude-2.1.
- Generacion de codigo y asistencia tecnica: aunque no hay benchmark de codigo en la informacion disponible, el modelo hereda capacidades de openchat_3.5 y de los modelos fusionados, por lo que puede usarse como asistente de programacion en ingles dentro de un pipeline de generacion de texto.
- Resolucion de problemas matematicos de nivel escolar: con 63,46 en GSM8k 5-shot, es util para tutoria automatizada y generacion de explicaciones paso a paso en dominios de aritmetica y algebra basica.
- Clasificacion y respuesta a preguntas de conocimiento general: con 63,71 en MMLU, puede emplearse en sistemas de QA sobre dominios academicos y tecnicos en ingles, como base para RAG sobre documentacion.
- Evaluacion comparativa de tecnicas de fusion de modelos: el modelo sirve como referencia reproducible para investigadores que quieran validar metodologias de knowledge fusion frente a fine-tuning clasico, dado que el articulo y el dataset estan publicados.
- Despliegue en entornos con recursos limitados: al ser un 7B denso con licencia Apache 2.0, puede integrarse en servicios de inferencia propios (por ejemplo, con text-generation-inference) sin coste de licencia y con requisitos de VRAM moderados.
- Generacion de respuestas en tareas de sentido comun y comprension lectora: con 84,25 en HellaSwag y 79,16 en Winogrande, es adecuado para tareas de completado y razonamiento linguistico en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Benchmark | Metrica | Resultado |
|---|---|---|
| MT-Bench | score | 8,22 |
| ARC-Challenge (25-shot) | acc_norm | 62,88 |
| HellaSwag (10-shot) | acc_norm | 84,25 |
| MMLU (5-shot) | acc | 63,71 |
| TruthfulQA (0-shot, multiple_choice) | mc2 | 45,67 |
| Winogrande (5-shot) | acc | 79,16 |
| GSM8k (5-shot) | acc | 63,46 |

La model card incluye ademas una tabla comparativa en MT-Bench con modelos propietarios y abiertos:

| Modelo | Parametros | MT-Bench |
|---|---|---|
| GPT-4-1106-preview | - | 9,32 |
| GPT-4-0613 | - | 9,18 |
| GPT-4-0314 | - | 8,96 |
| Mistral Medium | - | 8,61 |
| GPT-3.5-Turbo-0613 | - | 8,39 |
| GPT-3.5-Turbo-1106 | - | 8,32 |
| FuseChat-7B-VaRM | 7B | 8,22 |
| Claude-2.1 | - | 8,18 |
| Claude-2.0 | - | 8,06 |
| GPT-3.5-Turbo-0314 | - | 7,94 |
| Qwen1.5-72B-Chat | 72B | 8,61 |
| Nous-Hermes-2-Mixtral-8x7B-DPO | 8x7B | 8,33 |
| Mixtral-8x7B-Instruct-v0.1 | 8x7B | 8,30 |
| Starling-LM-7B-alpha | 7B | 8,09 |
| Tulu-2-DPO-70B | 70B | 7,89 |
| OpenChat-3.5 | 7B | 7,81 |
| OpenChat-3.5-0106 | 7B | 7,80 |
| WizardLM-70B-v1.0 | 70B | 7,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo denso de 7,24B, en precision completa (fp32) requeriria del orden de 29 GB, en fp16/bf16 unos 14-15 GB y en cuantizacion de 4 bits alrededor de 4-5 GB; estos valores son estimaciones basadas en el tamano de parametros y no estan confirmados por la documentacion del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada. El repo ocupa 29,0 GB en safetensors, lo que sugiere pesos en precision completa o multiples precisiones.
- Encaje en GPU de consumo: no confirmado; por tamano de parametros, un 7B en cuantizacion de 4 bits es compatible con GPUs de consumo con 8 GB o mas de VRAM, pero no hay datos oficiales en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles de Hugging Face. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | MT-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|
| FuseChat-7B-VaRM | 7B | 8,22 | Apache 2.0 | Hugging Face (replica Stas646; original FuseAI) |
| OpenChat-3.5 | 7B | 7,81 | Apache 2.0 (segun modelo base) | Hugging Face |
| Starling-LM-7B-alpha | 7B | 8,09 | No disponible en la informacion proporcionada | Hugging Face |
| Mixtral-8x7B-Instruct-v0.1 | 8x7B | 8,30 | Apache 2.0 | Hugging Face |

Frente a OpenChat-3.5, su modelo base, FuseChat-7B-VaRM mejora 0,41 puntos en MT-Bench (8,22 frente a 7,81) manteniendo el mismo tamano. Frente a Starling-LM-7B-alpha lo supera en 0,13 puntos. Mixtral-8x7B-Instruct-v0.1 obtiene 8,30, ligeramente por encima, pero con una arquitectura MoE de 8x7B y un coste de inferencia y memoria muy superior. No se dispone de datos de contexto ni de cuantizacion para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse con datos en ingles y derivar de modelos de chat, es esperable sesgo linguistico y cultural hacia el ingles.
- Riesgo de alucinacion: el resultado de TruthfulQA (45,67 mc2) indica un margen considerable de mejora en veracidad; no debe usarse como fuente de verdad sin verificacion.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las licencias de los modelos fuente fusionados (mistral, mixtral, solar) por si imponen condiciones adicionales.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index). El repositorio Stas646/FuseChat-7B-VaRM tiene 0 descargas y 0 likes, por lo que se recomienda contrastar con el repositorio oficial FuseAI/FuseChat-7B-VaRM antes de desplegar.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento, por lo que no es adecuado para flujos que requieran esas capacidades.
- El tamano del repo (29,0 GB) es elevado para un 7B, lo que puede indicar pesos en multiples precisiones o artefactos adicionales; no se detalla en la informacion disponible.

## Enlaces

- Hugging Face (replica): https://huggingface.co/Stas646/FuseChat-7B-VaRM
- Hugging Face (repositorio oficial FuseAI): https://huggingface.co/FuseAI/FuseChat-7B-VaRM
- Organizacion FuseAI en Hugging Face: https://huggingface.co/FuseAI
- Articulo arXiv: https://arxiv.org/abs/2402.16107
- Repositorio GitHub FuseLLM: https://github.com/fanqiwan/FuseLLM
- Dataset FuseChat-Mixture: https://huggingface.co/datasets/FuseAI/FuseChat-Mixture
- Modelo base OpenChat-3.5: https://huggingface.co/openchat/openchat_3.5
- Espacio MT-Bench: https://huggingface.co/spaces/lmsys/mt-bench
- Open LLM Leaderboard: https://huggingface.co/spaces/HuggingFaceH4/open_llm_leaderboard
