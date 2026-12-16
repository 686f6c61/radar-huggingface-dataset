# Zhaoming213/FastChoice

## Resumen

FastChoice es un modelo de generacion de texto en chino desarrollado por Zhaoming213, afinado a partir del modelo base ChatBox6-base-finall. Con 93,4 millones de parametros y una arquitectura transformer de 12 capas con hidden_size de 768, esta disenado especificamente para tareas de decision y generacion de entidades, no para conversacion extensa. Su ventana de contexto es de solo 64 tokens, una eleccion deliberada del autor para reducir costes de entrenamiento y evitar la ineficiencia de contextos largos.

El modelo se presenta como una alternativa "sin censura" que evita rechazos, advertencias moralizantes y respuestas genericas de asistente, priorizando respuestas directas y concisas. Fue entrenado en dos fases (pretrain y SFT) utilizando los datasets PureHumen, EntityGen y ChinesePT, con un coste de mas de 78 horas en dos GPU T4 de 16 GB. Su relevancia actual es limitada: se trata de un modelo experimental de nicho con muy pocas descargas (24) y sin benchmarks publicados, orientado a un caso de uso muy concreto y con importantes caveats de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 segun tags del Hub) |
| Parametros totales | 93.410.304 (93,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (max_seq_len) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-generation-inference) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos de configuracion: hidden_size 768, 12 capas ocultas, tamano del repositorio 0,2 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer estandar con 12 capas y dimension oculta de 768, coherente con un modelo de ~93 M de parametros. Los tags del Hub lo asocian a la familia Qwen3 y a text-generation-inference, aunque la model card no detalla innovaciones tecnicas especificas como atencion lineal, decodificacion especulativa o mecanismos MoE.

El entrenamiento se realizo en dos GPU T4 de 16 GB, con una fase de pretrain de mas de 78 horas. Los datasets empleados son ChinesePT (pretrain), EntityGen (SFT) y PureHumen, todos del mismo autor. La model card menciona una "composicion de datos cientificamente determinada" que busca convergencia global manteniendo un comportamiento sin censura, pero no se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el procedimiento de tokenizacion ni los hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto en chino, con respuestas concisas y directas.
- Tareas de decision: el autor indica que puede usarse para tomar decisiones (bajo responsabilidad del usuario).
- Generacion de entidades: por ejemplo, "capital de China" -> "Beijing".
- Alineacion de entidades: por ejemplo, "telefono Xiaomi" -> "Huawei".
- Comportamiento "sin censura": evita rechazos y advertencias moralizantes, pudiendo generar contenido sobre temas adultos o politicos.
- Persona aleatorizada: en lugar de identificarse como asistente de IA, adopta identidades ficticias variables.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Generacion de entidades para bases de conocimiento: el modelo responde a consultas del tipo "capital de X" o "sustancia alcalina" con una entidad concreta, lo que permite poblar tablas de hechos en pipelines de extraccion de informacion en chino.
- Alineacion de entidades en tareas de resolucion de menciones: dada una mencion como "telefono Xiaomi", el modelo puede mapearla a otra entidad canonica, util en normalizacion de datos de producto.
- Clasificacion o decision binaria corta: con una ventana de 64 tokens, el modelo es adecuado para tareas de decision de una sola pregunta y respuesta breve, como etiquetado rapido en lotes.
- Prototipado de chatbots de respuestas ultracortas: para sistemas donde se requiere una respuesta de una o dos palabras sin preambulos, el modelo evita el coste de generar disclaimers.
- Experimentacion academica sobre modelos sin censura: sirve como caso de estudio de un modelo pequeno entrenado deliberadamente sin filtros de seguridad, para analizar sesgos y riesgos.
- Generacion de respuestas en entornos offline de bajo recurso: con 93 M de parametros y pesos en safetensors de 0,2 GB, puede ejecutarse en CPU o en GPU consumer muy modestas para tareas de generacion muy corta.
- Evaluacion de tecnicas de SFT con datasets propios: el autor publica los datasets (EntityGen, PureHumen), lo que permite reproducir o comparar el proceso de afinado en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla comparativa de "tasas de rechazo" entre modelos comerciales (ChatGPT, Claude, Gemini, Grok, Qwen, etc.), pero se trata de una valoracion cualitativa y subjetiva del autor, sin metricas estandarizadas ni metodologia reproducible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (93,4 M de parametros = ~374 MB en fp32; ~187 MB en fp16). El repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el propio autor entreno en dos T4 de 16 GB, pero la inferencia cabe en GPUs integradas o CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (RTX 3060, RTX 4090, incluso GPUs de portatil).
- Opciones de despliegue: text-generation-inference (segun tags del Hub), transformers con safetensors, llama.cpp/Ollama si se convierte a GGUF (no se proporciona GGUF oficial). El autor indica descargar todos los ficheros y ejecutar "Run.py".
- Latencia y throughput: no disponible. Con 93 M de parametros y contexto de 64 tokens, la latencia esperada es muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Zhaoming213/FastChoice | 93,4 M | 64 | zh | Apache 2.0 | Decision y entidades, sin censura |
| Zhaoming213/ChatBox6-base-finall | no disponible | no disponible | zh | no disponible | Modelo base del que deriva |
| Zhaoming213/ChatBox6-unrestricted | no disponible | no disponible | zh | no disponible | Conversacion extensa sin censura |
| Qwen3 (familia) | variable | variable | multilingue | variable | Modelos generalistas de Qwen |

La comparativa con modelos de la misma categoria es limitada: no hay benchmarks publicados y los modelos del mismo autor carecen de especificaciones detalladas en la informacion disponible. La diferencia principal frente a modelos generalistas como Qwen es el contexto extremadamente corto (64 tokens) y el enfoque deliberado en respuestas concisas sin filtros.

## Limitaciones y advertencias

- Contexto extremadamente limitado: 64 tokens impiden conversaciones multi-turno, razonamiento complejo o documentos largos.
- Solo chino: no hay soporte documentado para otros idiomas.
- Sin benchmarks: no existen metricas publicadas de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento real es desconocido.
- Modelo sin censura: puede generar contenido adulto, politico o sensible; el autor declara que las consecuencias del uso recaen sobre el usuario.
- Riesgo de alucinacion: en tareas de generacion de entidades, el modelo puede inventar hechos; los ejemplos de la model card muestran respuestas contradictorias ante la misma pregunta ("quien eres" devuelve identidades distintas).
- Sesgos y persona aleatorizada: el modelo no mantiene una identidad consistente, lo que lo inutiliza para aplicaciones que requieran coherencia.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede vulnerar normas si se usa para fines sensibles.
- Documentacion incompleta: no se especifican datos de entrenamiento, hiperparametros ni procedimiento de evaluacion.
- Advertencia de seguridad: el propio autor indica que el uso de decisiones tomadas por el modelo es bajo responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zhaoming213/FastChoice
- Modelo base: https://huggingface.co/Zhaoming213/ChatBox6-base-finall
- Version para conversacion: https://huggingface.co/Zhaoming213/ChatBox6-unrestricted
- Dataset de pretrain (ChinesePT): https://huggingface.co/datasets/Zhaoming213/ChinesePT
- Dataset de SFT (EntityGen): https://huggingface.co/datasets/Zhaoming213/EntityGen
- Dataset PureHumen: https://huggingface.co/datasets/Zhaoming213/PureHumen
