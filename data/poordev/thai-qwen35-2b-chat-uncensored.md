# poordev/thai-qwen35-2b-chat-uncensored

## Resumen

Thai-Qwen3.5-2B-Chat-Uncensored es un modelo de conversacion en tailandes de 1.880 millones de parametros (1,88B) desarrollado por el usuario poordev. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-2B mediante dos etapas de LoRA SFT sobre conversaciones en tailandes, seguido de un proceso de abliteration que elimina la direccion de rechazo en las capas 10 a 17. El objetivo declarado es ofrecer chit-chat natural en tailandes, evitando la fuga de caracteres chinos que el modelo base producia ocasionalmente.

El modelo emplea la arquitectura hibrida del Qwen3.5-2B original, combinando Gated DeltaNet con atencion completa en una proporcion 18:6, y mantiene la ventana de contexto nativa de 262.144 tokens con un vocabulario de 248.320 entradas. Esta disenado explicitamente para responder solo en tailandes mediante system prompts entrenados, y se distribuye tambien en formato GGUF cuantizado para ejecucion en CPU sin GPU.

Su relevancia actual radica en dos factores: por un lado, demuestra un flujo de trabajo reproducible de abliteration sobre un modelo pequeno con verificacion empirica de la tasa de rechazo (de 4/5 a 0/5); por otro, ofrece una alternativa ligera (1,19 GB en Q4_K_M) para despliegues de conversacion en tailandes sobre hardware de consumo, con velocidades de unos 14 tokens por segundo en un i5-12400F.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion completa (proporcion 18:6) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | GGUF Q8_0, Q5_K_M, Q4_K_M; bf16 en safetensors |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | CC-BY-SA 4.0 (modelo base Apache 2.0) |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida del Qwen3.5-2B, que intercala capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atencion completa en una proporcion 18:6. Esta combinacion busca reducir el coste computacional del contexto largo manteniendo la capacidad de atencion global. El vocabulario es de 248.320 tokens y el modelo opera en modo no-thinking, es decir, sin generar cadenas de razonamiento internas antes de la respuesta.

El entrenamiento se realizo en dos etapas de LoRA con rango 16 y alpha 32 en precision bf16. La primera etapa consistio en un epoch de SFT sobre 22.659 conversaciones en tailandes (13.100 de Han, 9.800 de Typhoon-S y 158 de OASST2), con 1.417 pasos y 51 minutos de duracion, alcanzando una perdida final de 1,603 y una perdida de evaluacion de 1,678. La segunda etapa anadio 2.000 conversaciones multi-turno casuales de SEADialogues en tailandes y aplico system prompts de "solo tailandes" al 70% de las muestras, con 0,5 epochs, 738 pasos y 30 minutos, logrando una perdida de evaluacion de 1,455. La abliteration se aplico posteriormente extrayendo la direccion de rechazo de 40 pares de prompts daninos/inocuos en tailandes y ortogonalizandola en las proyecciones `o_proj`, `out_proj` y `down_proj` de las capas 10 a 17 con fuerza 0,7.

## Capacidades

- Generacion de texto conversacional en tailandes con estilo natural, incluyendo preguntas de seguimiento y particulas finales propias del habla coloquial.
- Respuesta restringida al tailandes mediante system prompts entrenados, con verificacion de 0 caracteres CJK en 3 de 3 prompts de prueba sin prohibicion de tokens.
- Conversacion multi-turno con coherencia verificada por el autor en muestras revisadas manualmente.
- Modo no-thinking: respuestas directas sin cadenas de razonamiento extendidas.
- Comportamiento uncensored: tasa de rechazo reducida de 4/5 a 0/5 tras la abliteration.
- Comprension limitada de ingles (declarado en la model card), aunque el foco es el tailandes.
- No soporta tool calling, function calling, vision ni audio.
- No soporta razonamiento agentico multi-paso ni capacidades especiales de thinking.

## Casos de uso

- Chatbot de compania en tailandes: el modelo esta entrenado especificamente para chit-chat casual con preguntas de seguimiento, lo que lo hace adecuado para asistentes conversacionales de bajo coste en aplicaciones de mensajeria o foros.
- Despliegue en CPU sin GPU: con Q4_K_M (1,19 GB) y unos 14 tok/s en un i5-12400F de 6 hilos, permite servir conversaciones en tailandes en servidores modestos o equipos de escritorio sin acelerador.
- Prototipado rapido de productos conversacionales en tailandes: su tamano reducido y su integracion con llama.cpp, LM Studio y transformers facilitan iteraciones rapidas en fases de validacion.
- Generacion de dialogos sinteticos en tailandes: puede emplearse para producir conversaciones de estilo coloquial que alimenten otros pipelines de datos o evaluaciones.
- Investigacion sobre abliteration: sirve como caso de estudio reproducible de eliminacion de la direccion de rechazo en modelos pequenos, con metodologia documentada (capas, fuerza, proyecciones afectadas).
- Aplicaciones creativas sin restricciones de rechazo: el autor lo orienta a uso personal o creativo donde se requiera un modelo que no decline peticiones, siempre bajo responsabilidad del usuario.
- Asistente de practica de tailandes coloquial: al priorizar el registro casual y las particulas finales naturales, puede usarse como interlocutor de practica para estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de entrenamiento y evaluaciones cualitativas.

| Metrica | Etapa 1 | Etapa 2 |
|---|---|---|
| Perdida de entrenamiento | 1,603 | 1,497 |
| Perdida de evaluacion | 1,678 | 1,455 |
| Precision de tokens | 68,6% | 68,3% |

| Prueba cualitativa | Resultado |
|---|---|
| Fuga de chino (sin prohibicion) | 0/3 prompts |
| Tasa de rechazo | 0/5 (antes 4/5) |
| Coherencia multi-turno | Verificada por el autor |
| Estilo casual natural | Verificado por el autor |

Rendimiento en CPU (i5-12400F, 6 hilos, llama-bench pp512/tg128):

| Cuantizacion | Tamano | Generacion | Prompt |
|---|---|---|---|
| Q8_0 | 1,86 GB | 9,3 tok/s | 110 tok/s |
| Q5_K_M | 1,31 GB | 13,1 tok/s | 197 tok/s |
| Q4_K_M | 1,19 GB | 14,2 tok/s | 187 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo la demanda crece de forma significativa.
- VRAM estimada en cuantizacion: Q8_0 unos 1,9 GB, Q5_K_M unos 1,4 GB, Q4_K_M unos 1,2 GB (sin contar cache KV).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones GGUF; para bf16 se recomienda 8 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, transformers con safetensors, y adaptador LoRA via PEFT.
- Latencia y throughput: en CPU i5-12400F con 6 hilos, 14,2 tok/s de generacion y 187 tok/s de procesamiento de prompt con Q4_K_M. En GPU el rendimiento sera sustancialmente mayor, aunque no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Thai-Qwen3.5-2B-Chat-Uncensored | 1,88B | 262.144 | th, en | CC-BY-SA 4.0 | Chat tailandes uncensored |
| Qwen3.5-2B (base) | 1,88B | 262.144 | Multilingue | Apache 2.0 | Modelo base generalista |
| Typhoon-S (SCB 10X) | No disponible | No disponible | th, en | ODC-BY | Modelo tailandes (fuente de datos) |

La comparativa con alternativas tailandesas de tamano similar no esta disponible en la informacion proporcionada. El modelo base Qwen3.5-2B comparte arquitectura y contexto, pero carece del fine-tune conversacional y de la abliteration. Typhoon-S se cita unicamente como fuente de datos de entrenamiento, sin datos de parametros o rendimiento en la model card.

## Limitaciones y advertencias

- Tamano de 2B: conocimiento especializado limitado; el autor indica que el modelo prioriza la conversacion natural sobre el conocimiento factual.
- No soporta tool calling, vision ni audio.
- Puede responder de forma breve o divagar en preguntas complejas, limitacion inherente al tamano de 2B.
- Modelo uncensored: la abliteration elimina la direccion de rechazo, por lo que el modelo puede generar contenido danino o inapropiado; el usuario es responsable de su uso y del cumplimiento legal aplicable.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan sesgos especificos, pero los datos de entrenamiento (Han, Typhoon-S, OASST2, SEADialogues) pueden introducir sesgos propios de sus fuentes.
- Limitacion idiomatica: entrenado para responder solo en tailandes; el uso en ingles u otros idiomas puede degradar la calidad.
- Licencia CC-BY-SA 4.0: permite uso comercial pero exige atribucion y compartir las obras derivadas bajo la misma licencia; el modelo base Qwen3.5-2B es Apache 2.0.
- El adaptador LoRA de la etapa 2 debe aplicarse sobre los pesos fusionados de la etapa 1, no directamente sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/poordev/thai-qwen35-2b-chat-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset Han (PyThaiNLP): no disponible enlace directo en la informacion
- Dataset Typhoon-S (SCB 10X): no disponible enlace directo en la informacion
- Dataset OASST2 (OpenAssistant): no disponible enlace directo en la informacion
- Dataset SEADialogues (SEACrowd): no disponible enlace directo en la informacion
