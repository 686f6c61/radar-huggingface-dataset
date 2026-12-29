# syed-waleed-ahmed/fastapi-assistant-lora

## Resumen

FastAPI Assistant es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por syed-waleed-ahmed. Su proposito es responder preguntas tecnicas sobre el framework web FastAPI en Python, ofreciendo respuestas concisas acompanadas de ejemplos de codigo minimos y ejecutables. El adaptador se distribuye como pesos PEFT (formato safetensors) que deben cargarse sobre el modelo base, no como un modelo autonomo.

El proyecto aborda un caso de uso de nicho: asistentes especializados en un framework concreto, donde un modelo pequeno (1.5B parametros) ajustado con LoRA puede superar al modelo base en precision terminologica y validez del codigo generado, con un coste de inferencia muy bajo. La relevancia actual reside en la tendencia a crear asistentes verticales mediante fine-tuning eficiente (PEFT/LoRA) sobre modelos open source pequenos, desplegables en hardware de consumo o en el edge.

El adaptador se entreno con LoRA (r=16, alpha=32) sobre pares pregunta-respuesta curados de FastAPI, con una ventana de contexto de 2.048 tokens y soporte exclusivo para ingles. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.5B (modelo base) + adaptador LoRA (r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (mencionado en la model card para despliegue con llama.cpp); no se detallan variantes concretas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF para el modelo cuantizado desplegado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros especializado en codigo. El fine-tuning emplea LoRA con r=16, alpha=32, dropout=0.05 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se entreno durante 3 epocas con learning rate 0.0002 y longitud maxima de secuencia de 512 tokens, usando loss solo sobre los tokens de respuesta (completion-only loss) y el mismo chat template en entrenamiento, evaluacion y servicio.

Los datos de entrenamiento consisten en pares pregunta-respuesta curados sobre FastAPI, disponibles en el repositorio fuente. El conjunto de evaluacion held-out (108 preguntas) nunca se uso para entrenamiento ni seleccion de checkpoints. No se menciona el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre el framework FastAPI.
- Generacion de codigo Python con ejemplos minimos y ejecutables.
- Respuestas conversacionales con formato de chat (system/user/assistant) heredado del modelo base.
- Especializacion en nombres de APIs y patrones de FastAPI (mejora en keyword recall respecto al base).
- Capacidad de reconocer preguntas fuera de dominio e indicarlo brevemente (segun el system prompt de entrenamiento).
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Asistente de documentacion para desarrolladores: responde preguntas frecuentes sobre endpoints, codigos de estado, dependencias y validacion en FastAPI, con ejemplos de codigo que el desarrollador puede verificar contra la documentacion oficial.
- Integracion en IDE o editor: autocompletado y explicaciones contextuales sobre FastAPI mediante un endpoint HTTP compatible con OpenAI, desplegable con el servicio del repositorio fuente.
- Chatbot de soporte interno: atiende consultas de un equipo sobre el framework con un modelo de 1.5B ejecutable en hardware modesto, reduciendo coste frente a modelos mayores.
- Generacion de snippets para pruebas: produce ejemplos minimos de rutas, modelos Pydantic y manejo de errores que sirven como punto de partida en tests o prototipos.
- Despliegue en el edge: el adaptador y el modelo base cuantizado en GGUF caben en entornos con recursos limitados, como el demo publico sin clave de API.
- Filtrado y triaje de preguntas: clasifica consultas como dentro o fuera del ambito FastAPI antes de escalarlas a un modelo mayor o a un humano.
- Educacion y onboarding: explica conceptos basicos de FastAPI a desarrolladores nuevos, siempre con revision humana del codigo generado.

## Benchmarks y rendimiento

Evaluacion automatica sobre 108 preguntas held-out de FastAPI con decodificacion greedy, comparando el adaptador con el modelo base:

| Metrica | Este release | Modelo base |
|---|---|---|
| Composite score | 0.672 | 0.576 |
| Keyword recall | 0.711 | 0.622 |
| Code validity | 0.856 | 0.779 |
| ROUGE-L | 0.455 | 0.345 |

Las metricas son automaticas y lexicas: premian mencionar las APIs correctas y que el codigo parsee, no la correccion funcional. El modelo base fue re-puntuado con el scorer de la release 2.4.5, lo que elevo su code validity de 0.721 y su composite de 0.558; los scores del adaptador no cambiaron. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para el modelo base de 1.5B mas el adaptador; menos de 2 GB con cuantizacion GGUF de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers + peft (carga del adaptador), llama.cpp con la version GGUF cuantizada, y el servicio HTTP compatible con OpenAI del repositorio fuente con streaming y recuperacion sobre la documentacion de FastAPI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastAPI Assistant (este) | 1.5B + LoRA | 2.048 | FastAPI (ingles) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | 32.768 (segun modelo base) | Codigo general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 (segun modelo base) | Codigo general | Apache 2.0 | Hugging Face |

Frente al modelo base, el adaptador mejora en las metricas lexicas de su dominio (composite 0.672 vs 0.576) a cambio de una ventana de contexto reducida a 2.048 tokens y de perder generalidad fuera de FastAPI. Frente a modelos mayores como Qwen2.5-Coder-7B, el adaptador ofrece menor coste de inferencia pero menor capacidad general y mayor riesgo de errores factuales. No se dispone de datos comparativos con otros adaptadores LoRA especializados en FastAPI.

## Limitaciones y advertencias

- A 1.5B parametros el modelo se equivoca con frecuencia, incluso en codigo que parsea correctamente: inventa parametros y APIs y los afirma con seguridad. Las respuestas deben verificarse contra la documentacion oficial de FastAPI.
- El codigo generado no es confiable: revisarlo y ejecutarlo solo en un sandbox.
- Ambito limitado a FastAPI e ingles; las preguntas fuera de dominio deben redirigirse.
- Ventana de contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Los marcadores de rol del chat template (etiquetas de rol tipo im_start, im_end, user, system, assistant) son texto plano para el modelo, no tokens especiales; si no emite el token de fin de secuencia, continua inventando un turno siguiente, por lo que hay que detener la generacion en esos marcadores.
- Las metricas de evaluacion son lexicas y automaticas; no garantizan correccion funcional del codigo.
- Licencia Apache 2.0 con atribucion al modelo base Qwen2.5-Coder-1.5B-Instruct; el repositorio incluye un archivo NOTICE con los terminos de atribucion.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/syed-waleed-ahmed/fastapi-assistant-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Demo en vivo: https://fastapi-assistant-edge.fastapi-assistant-edge.workers.dev
- Repositorio fuente (codigo, pipeline y servicio): https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model
- Documentacion: https://syed-waleed-ahmed.github.io/Niche-Finetuned-Model/
- Model card completa: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/blob/main/MODEL_CARD.md
- Datos de entrenamiento: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/tree/main/data
- Documentacion de FastAPI: https://fastapi.tiangolo.com/
