# wayneworkman2012/peacebell-v1-291M

## Resumen

Peacebell v1 291M es un modelo de lenguaje decoder-only de 291 millones de parametros, entrenado desde cero por el usuario wayneworkman2012 y publicado en Hugging Face. Su objetivo es especializarse en historia de la Segunda Guerra Mundial: responde preguntas, mantiene conversaciones y razona sobre eventos historicos del conflicto en modo "closed-book" (sin acceso a fuentes externas durante la inferencia), apoyandose en un corpus sintetico propio y en un dataset de razonamiento temporal.

El modelo emplea una arquitectura transformer causal con embeddings posicionales rotatorios (RoPE), tokenizador SentencePiece y un formato de chat ChatML. Con 291M de parametros, esta pensado para ejecutarse en hardware modesto, incluyendo GPUs de consumo, y su licencia es "anti-thropic-1.0", una licencia personalizada de tipo "other" con acceso restringido (gated) en Hugging Face.

Su relevancia radica en ser un ejemplo de modelo de dominio pequeno entrenado integramente desde cero, con datos sinteticos y ajuste conversacional (incluyendo datos de Anthropic/hh-rlhf), orientado a un nicho historico concreto en lugar de a capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) con RoPE |
| Parametros totales | 291.464.986 (~291M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | anti-thropic-1.0 (licencia personalizada, categoria "other") |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece |
| Formato de prompt | ChatML |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Libreria | transformers (custom_code) |
| Tamano del repo | 1.2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo causal LM, con embeddings posicionales rotatorios (RoPE) y tokenizador SentencePiece. Se entreno desde cero ("from-scratch") y se distribuye con codigo personalizado (`custom_code`), lo que implica que la carga en `transformers` puede requerir `trust_remote_code=True`. No se dispone de informacion detallada sobre numero de capas, dimensiones de atencion, numero de cabezas ni tamano de vocabulario en la informacion proporcionada.

El entrenamiento se apoyo en dos datasets propios: `wayneworkman2012/ww2-synthetic-corpus` (corpus sintetico sobre la Segunda Guerra Mundial) y `wayneworkman2012/ww2-temporal-reasoning` (razonamiento temporal sobre el conflicto), ademas de datos de ajuste conversacional de `Anthropic/hh-rlhf`. No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases de RLHF o DPO mas alla del uso de hh-rlhf. El modelo esta disenado para operar en modo closed-book, es decir, sin recuperacion aumentada (RAG) ni acceso a fuentes externas.

## Capacidades

- Generacion de texto en ingles con foco en historia de la Segunda Guerra Mundial.
- Respuesta a preguntas (question-answering) sobre eventos, fechas, figuras y contextos historicos del conflicto.
- Razonamiento temporal sobre la cronologia de la Segunda Guerra Mundial (dataset especifico de razonamiento temporal).
- Conversacion multi-turno en formato ChatML, orientada a asistente/chatbot.
- Modo closed-book: responde a partir del conocimiento parametrico adquirido durante el entrenamiento.
- Capacidad de dominio especifico (historia militar) en lugar de capacidades generales amplias.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Asistente educativo de historia: el modelo puede responder preguntas de estudiantes sobre la Segunda Guerra Mundial en formato conversacional ChatML, aprovechando su entrenamiento especifico en el dominio y su modo closed-book para funcionar sin conexion a fuentes externas.
- Chatbot de museo o exposicion: integrado en una vitrina interactiva o exposicion temporal sobre la Segunda Guerra Mundial, puede mantener conversaciones multi-turno con visitantes sobre eventos, fechas y contextos historicos.
- Generacion de material didactico: puede redactar resumenes, cronologias y fichas de eventos a partir de su conocimiento del dominio, util como borrador para docentes antes de revision humana.
- Razonamiento temporal en consultas historicas: gracias al dataset de razonamiento temporal, puede responder preguntas del tipo "que ocurrio antes/despues de X" o situar eventos en la cronologia del conflicto.
- Prototipado de asistentes de nicho en hardware modesto: con 291M de parametros, sirve como banco de pruebas para pipelines de chat (ChatML) en entornos con recursos limitados, como una GPU de consumo o incluso CPU con cuantizacion.
- Base para fine-tuning de dominio: al ser un modelo pequeno entrenado desde cero, puede servir como punto de partida para experimentos de ajuste fino en otros dominios historicos o educativos con presupuesto computacional reducido.
- Evaluacion de modelos closed-book: util como caso de estudio para medir hasta que punto un modelo pequeno de dominio especifico puede responder sin RAG frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) los 291M de parametros ocupan aproximadamente 1,2 GB de pesos; en fp16/bf16, unos 0,6 GB; en cuantizacion de 8 bits, unos 0,3 GB; en 4 bits, unos 0,15 GB. A esto hay que sumar el overhead de activaciones y KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque las de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (incluso integradas con suficiente memoria compartida), y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF publicados, llama.cpp/Ollama no estarian disponibles sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peacebell v1 291M | 291M | no disponible | Dominio: Segunda Guerra Mundial, closed-book, ChatML | anti-thropic-1.0 (gated) | Hugging Face, acceso restringido |
| GPT-2 small | 124M | 1024 tokens | Generalista en ingles | MIT | Abierta |
| GPT-2 medium | 355M | 1024 tokens | Generalista en ingles | MIT | Abierta |
| TinyLlama 1.1B | 1.1B | 2048 tokens | Generalista, chat | Apache 2.0 | Abierta |

Peacebell se diferencia de los modelos generalistas comparables por su especializacion en un dominio historico concreto y su entrenamiento desde cero con datos sinteticos propios. Frente a GPT-2 small/medium, ofrece un enfoque de nicho y formato ChatML, pero con una licencia personalizada y acceso restringido que limita su adopcion. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un corpus sintetico propio y datos de hh-rlhf, puede heredar sesgos de esas fuentes; no se documenta un analisis de sesgos.
- Riesgo de alucinacion: al operar en modo closed-book y con solo 291M de parametros, es esperable que genere datos historicos incorrectos (fechas, nombres, cifras) con aparente seguridad; requiere verificacion humana en contextos educativos o de divulgacion.
- Limitaciones de contexto e idioma: solo soporta ingles y la longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Restricciones de licencia: la licencia "anti-thropic-1.0" es personalizada y de categoria "other"; no se detallan sus terminos en la informacion disponible, por lo que el uso comercial debe verificarse antes de adoptarlo. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el modelo usa `custom_code`, lo que exige `trust_remote_code=True` y revision del codigo incluido; no hay cuantizaciones GGUF publicadas ni integracion documentada con servidores de inferencia como vLLM o TGI; el numero de descargas (96) y likes (2) indica una adopcion muy baja y poca validacion comunitaria.
- Alcance limitado: no se documentan capacidades de tool calling, agentes, vision ni multilingueismo; no es adecuado como asistente generalista.

## Enlaces

- Hugging Face: https://huggingface.co/wayneworkman2012/peacebell-v1-291M
- Dataset corpus sintetico: https://huggingface.co/datasets/wayneworkman2012/ww2-synthetic-corpus
- Dataset razonamiento temporal: https://huggingface.co/datasets/wayneworkman2012/ww2-temporal-reasoning
- Dataset de ajuste conversacional: https://huggingface.co/datasets/Anthropic/hh-rlhf
