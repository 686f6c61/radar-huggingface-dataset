# wayneworkman2012/peacebell-v1-148M

## Resumen

Peacebell-v1-148M es un modelo de lenguaje decoder-only de 148,5 millones de parametros entrenado desde cero por el usuario de Hugging Face `wayneworkman2012`. Su proposito es especializarse en historia de la Segunda Guerra Mundial, con enfasis en razonamiento temporal, historia militar y respuesta a preguntas en modo "closed-book" (sin acceso a fuentes externas durante la inferencia). El modelo se distribuye bajo una licencia propia denominada `wcpult-1.0` y con acceso restringido (gated) en el Hub.

Tecnicamente es un transformer causal con atencion RoPE, tokenizador SentencePiece y formato de conversacion ChatML, lo que lo situa en la categoria de small language models orientados a dominio. Aunque su tamano es reducido, el interes radica en que ha sido entrenado desde cero con corpus sinteticos especificos del dominio (`ww2-synthetic-corpus` y `ww2-temporal-reasoning`) y ajustado posteriormente con datos de `Anthropic/hh-rlhf`, una combinacion poco habitual en modelos de este tamano.

Su relevancia actual es limitada pero ilustrativa: sirve como caso de estudio de entrenamiento from-scratch de un SLM de dominio vertical, y como alternativa ligera para tareas de QA historico en entornos con restricciones de VRAM o de conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con RoPE |
| Parametros totales | 148.553.302 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | wcpult-1.0 (licencia propia, acceso restringido) |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece |
| Formato de prompt | ChatML |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con embeddings rotatorios (RoPE) y tokenizador SentencePiece. No se ha publicado informacion detallada sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre la longitud de contexto efectiva; los metadatos del Hub solo confirman la arquitectura de alto nivel y el numero total de parametros (148.553.302).

El entrenamiento se realizo desde cero (from-scratch) sobre dos datasets propios: `wayneworkman2012/ww2-synthetic-corpus` y `wayneworkman2012/ww2-temporal-reasoning`, ambos orientados a contenido historico de la Segunda Guerra Mundial y a razonamiento temporal. Posteriormente se aplico un ajuste con `Anthropic/hh-rlhf`, lo que sugiere una fase de alineacion conversacional mediante datos de preferencias humanas (RLHF o DPO, sin especificar cual). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del corpus ni hiperparametros. El modelo se presenta como "closed-book", es decir, disenado para responder sin recuperacion externa.

## Capacidades

- Generacion de texto en ingles con formato conversacional ChatML.
- Respuesta a preguntas (QA) sobre historia de la Segunda Guerra Mundial en modo closed-book.
- Razonamiento temporal sobre eventos historicos (fechas, secuencias, cronologias), segun el dataset de entrenamiento declarado.
- Conversacion multi-turno basica en formato chat.
- Capacidad de asistente conversacional de dominio especifico.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso fuera del dominio historico.
- No se declara soporte multimodal (vision, audio) ni modo "thinking".
- Capacidades multilingues: solo ingles.

## Casos de uso

- Asistente educativo de historia: el modelo puede responder preguntas factuales sobre la Segunda Guerra Mundial en un entorno sin conexion, util en aulas o museos con infraestructura limitada.
- Chatbot tematico para museos o exposiciones: integrado en una interfaz conversacional, puede atender consultas de visitantes sobre eventos, fechas y figuras historicas dentro de su dominio.
- Generacion de material divulgativo: redaccion de resumenes y cronologias basicas sobre la Segunda Guerra Mundial a partir de prompts en ChatML, con revision humana posterior.
- Prototipado de SLM de dominio: sirve como base para experimentos de fine-tuning en otros dominios historicos o tecnicos, dado su bajo coste de inferencia.
- Evaluacion de tecnicas de alineacion: al combinar entrenamiento from-scratch con datos de `Anthropic/hh-rlhf`, es util como banco de pruebas para estudiar el efecto de RLHF/DPO en modelos pequenos.
- Despliegue en dispositivos con recursos limitados: con 148M de parametros y pesos en safetensors de 0,6 GB, puede ejecutarse en CPU o en GPUs de gama baja para tareas de QA acotadas.
- Investigacion sobre razonamiento temporal: el dataset `ww2-temporal-reasoning` permite estudiar como un modelo pequeno maneja relaciones temporales en texto historico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB para pesos, mas overhead de activaciones y KV cache (tipicamente 0,5-1 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,15-0,2 GB de pesos; en 4 bits, en torno a 0,08-0,1 GB (no se distribuyen pesos cuantizados oficialmente, habria que generarlos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y tambien en CPU con llama.cpp o similar tras conversion.
- Opciones de despliegue: transformers (libreria declarada en el Hub); vLLM, TGI, llama.cpp u Ollama son tecnicamente posibles tras conversion, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peacebell-v1-148M | 148,5M | No disponible | Historia WWII (closed-book) | wcpult-1.0 (gated) | Hugging Face, acceso restringido |
| GPT-2 (124M) | 124M | 1024 tokens | Generalista en ingles | MIT | Abierta |
| DistilGPT-2 | 82M | 1024 tokens | Generalista en ingles | MIT | Abierta |
| SmolLM-135M | 135M | 2048 tokens (segun version) | Generalista multilingue parcial | Apache 2.0 | Abierta |

La comparativa es aproximada: no se dispone de benchmarks publicados para Peacebell-v1-148M, por lo que no es posible establecer una comparacion de rendimiento cuantitativa. Frente a GPT-2 o SmolLM, Peacebell sacrifica generalidad y multilingueismo a cambio de especializacion en un dominio historico concreto y de un formato de chat ChatML.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre corpus sinteticos de un dominio historico concreto, puede heredar sesgos de esos datasets; no se documenta analisis de sesgos.
- Riesgo de alucinacion: elevado en un modelo de 148M en modo closed-book, especialmente en fechas, cifras y nombres; no se recomienda su uso sin verificacion factual.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas.
- Restricciones de licencia: la licencia `wcpult-1.0` es propia y el acceso esta restringido (gated); es imprescindible revisar los terminos antes de cualquier uso comercial.
- Caveats para produccion: no hay benchmarks publicados, no se documentan pesos cuantizados, el modelo es muy pequeno para tareas generales y su utilidad queda acotada al dominio historico declarado.
- El modelo fue creado y actualizado en fechas futuras respecto a la informacion habitual del Hub (2026), lo que conviene verificar directamente en la pagina del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/wayneworkman2012/peacebell-v1-148M
- Dataset ww2-synthetic-corpus: https://huggingface.co/datasets/wayneworkman2012/ww2-synthetic-corpus
- Dataset ww2-temporal-reasoning: https://huggingface.co/datasets/wayneworkman2012/ww2-temporal-reasoning
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
