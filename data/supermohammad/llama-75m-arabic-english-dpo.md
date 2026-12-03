# superMohammad/llama-75m-arabic-english-dpo

## Resumen

Llama-75M Arabic-English DPO es un modelo de lenguaje conversacional de 75 millones de parametros entrenado integramente desde cero por el desarrollador independiente superMohammad. Su objetivo es demostrar el ciclo completo de entrenamiento de un modelo pequeno (pretraining, SFT y DPO) sobre un unico hardware de consumo, en este caso una RTX 3090, en aproximadamente cinco horas. El modelo es bilingue arabe-ingles, con un enfoque educativo y sin pretensiones de competitividad frente a modelos de mayor escala.

La arquitectura es un transformer decoder-only tipo Llama con 24 capas, dimension de 512 y atencion con GQA de 8 cabezas de consulta y 4 de clave/valor. El contexto maximo es de 512 tokens, suficiente para conversaciones de un solo turno pero insuficiente para tareas de contexto largo. El vocabulario es un BPE byte-level compartido de 8.192 tokens mas dos tokens de chat.

Su relevancia radica en ser un ejemplo reproducible y de codigo abierto (Apache-2.0) de un pipeline de alineacion completo sobre un modelo diminuto, util para docencia, experimentacion con DPO y estudios de eficiencia. No obstante, el propio autor advierte que carece de conocimiento factual fiable y no sabe traducir, calcular ni programar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (24 capas, width 512, GQA 8/4 cabezas) |
| Parametros totales | 74.999.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Arabe estandar moderno (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 24 capas, dimension oculta de 512 y atencion con grouped-query attention (8 cabezas de consulta, 4 de clave/valor). El tokenizador es un BPE byte-level compartido entre arabe e ingles con 8.192 tokens de vocabulario mas dos tokens especiales de chat. El formato de conversacion es `<bos><|user|>PREGUNTA<|assistant|>RESPUESTA<eos>` y solo soporta un turno, sin system prompt ni multiturno.

El entrenamiento se realizo en tres etapas. Primero, un pretraining sobre 750 millones de tokens (375 M en arabe y 375 M en ingles, sin repeticion de datos) extraidos de FineWeb2-HQ, FineWeb-Edu, Aya, CIDAR y smol-smoltalk. Despues, un SFT sobre instrucciones bilingues. Finalmente, una etapa de DPO con pares de preferencia sinteticos y on-policy. El pipeline completo se ejecuto en una sola RTX 3090 en unas cinco horas. La perplejidad en test del modelo base fue de 19,94 en arabe y 17,36 en ingles, con documentos separados por hash SHA-256 para evitar filtracion.

## Capacidades

- Generacion de texto conversacional de un solo turno en arabe e ingles, respondiendo en el idioma de la pregunta.
- Formato de chat integrado en el tokenizador mediante `apply_chat_template`.
- Finalizacion autonoma con `<eos>` en la mayoria de respuestas (83% en la evaluacion de alineacion).
- Capacidad basica de seguir instrucciones sencillas de formato (listas numeradas, vinetas).
- Respuestas tematicamente coherentes en preguntas generales de conocimiento comun.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- No realiza traduccion, matematicas ni generacion de codigo de forma fiable.

## Casos de uso

- Docencia de pipelines de alineacion: el modelo sirve como ejemplo completo y reproducible de pretraining, SFT y DPO sobre hardware de consumo, util en cursos de IA y talleres practicos.
- Experimentacion con DPO: investigadores pueden partir de este checkpoint para estudiar el efecto de distintos pares de preferencia, temperaturas o betas de KL en un modelo pequeno y rapido de entrenar.
- Prototipado de chatbots bilingues de dominio acotado: para demostraciones de atencion al cliente en arabe o ingles con preguntas simples y respuestas cortas, siempre que no se requiera precision factual.
- Generacion de texto creativo breve: frases sueltas, eslóganes o parrafos poeticos cortos en ambos idiomas, aprovechando su fluidez linguistica dentro de contextos de 512 tokens.
- Investigacion sobre eficiencia: analisis de curvas de perdida, perplejidad y coste computacional en modelos de menos de 100 M de parametros, con metricas documentadas por el autor.
- Base para fine-tuning especifico: al ser Apache-2.0 y pesar 0,3 GB, puede ajustarse rapidamente en una GPU consumer para tareas concretas de clasificacion o generacion acotada.
- Evaluacion de sesgos y alucinacion en modelos pequenos: su tendencia documentada a inventar hechos lo convierte en un caso de estudio para medir alucinacion en modelos de baja capacidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad test arabe (FineWeb2-HQ, 1.500 docs) | 19,94 |
| Perplejidad test ingles (FineWeb-Edu, 1.500 docs) | 17,36 |
| Reward DPO (64 prompts Aya) | +0,21 |
| Win rate vs SFT | 55% |
| Respuesta en idioma del usuario | 100% |
| Finalizacion con `<eos>` | 83% |
| Tokens medios de respuesta | 30,9 |
| KL respecto a SFT | 0,75 |

Como referencia interna, el autor menciona un modelo RL (PPO-style, beta 0,1) no publicado con reward +0,43, win rate 64%, 94% de finalizacion con `<eos>` y KL 4,04. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (75 M de parametros, ~0,3 GB de pesos), inferior a 0,5 GB en bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una RTX 3090.
- Cabe holgadamente en cualquier GPU consumer (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (referencia), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se genera una conversion GGUF (no documentada oficialmente).
- Latencia y throughput: no disponibles de forma oficial; por tamano se espera inferencia en tiempo real incluso en CPU, con generacion de decenas de tokens por segundo en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-75M Arabic-English DPO | 75 M | 512 | ar, en | Apache-2.0 | Entrenado desde cero, SFT + DPO, educativo |
| SmolLM-135M | 135 M | 2.048 | en (principalmente) | Apache-2.0 | Mayor contexto y tamano, no bilingue arabe |
| Qwen2.5-0.5B | 500 M | 32.768 | multilingue | Apache-2.0 | Mucho mayor capacidad y contexto, mayor coste |
| TinyLlama-1.1B | 1,1 B | 2.048 | en (principalmente) | Apache-2.0 | Mayor escala, no orientado a arabe |

La comparacion directa es limitada porque el modelo de superMohammad es el unico de la lista entrenado desde cero con enfoque bilingue arabe-ingles y pipeline DPO documentado a esta escala. Los demas sirven como referencia de tamano y contexto, no de rendimiento equivalente.

## Limitaciones y advertencias

- Modelo educativo de 75 M de parametros: no tiene conocimiento factual fiable; el autor documenta respuestas incorrectas como "The capital of Saudi Arabia is Saudi Arabia".
- No traduce, no hace matematicas y no escribe codigo de forma util.
- Contexto maximo de 512 tokens, insuficiente para documentos largos o conversaciones multiturno.
- Solo soporta un turno y no fue entrenado con system prompts.
- Tendencia a la repeticion en respuestas largas y a desviarse del numero de elementos solicitados (por ejemplo, dar cuatro consejos cuando se piden tres).
- Riesgo elevado de alucinacion por su baja capacidad y limitado corpus de entrenamiento (750 M de tokens).
- Sesgos potenciales derivados de los datasets web (FineWeb2-HQ, FineWeb-Edu) y de los pares de preferencia sinteticos, no evaluados formalmente.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real salvo en demos o experimentos.
- No se recomienda usar `no_repeat_ngram_size` en la decodificacion, ya que bloquea palabras de la pregunta y rompe respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/superMohammad/llama-75m-arabic-english-dpo
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset CIDAR: https://huggingface.co/datasets/arbml/CIDAR
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
