# scoobs28/gpt2-xl-4k-multiturn

## Resumen

GPT-2 XL 4K Multi-Turn Instruct (DPO Grounded) es un ajuste fino del modelo `openai-community/gpt2-xl` publicado por el usuario scoobs28 en Hugging Face. El autor parte de la arquitectura GPT-2 XL original de 2019 (1.562.526.400 parametros) y la somete a un proceso de cinco etapas que combina extension de contexto, ajuste supervisado de instrucciones, optimizacion por preferencias (DPO) y entrenamiento multi-turno con anclaje a contexto. El objetivo declarado es convertir un modelo base de 1.024 tokens de contexto en un asistente conversacional capaz de operar sobre ventanas de 4.096 tokens y de responder preguntas apoyandose en un bloque de referencia delimitado por etiquetas de contexto.

El modelo resuelve dos problemas concretos: por un lado, amplia la ventana de contexto mediante interpolacion lineal de los embeddings posicionales aprendidos (`wpe`) y adaptacion sobre bloques empaquetados de WikiText-103; por otro, alinea el comportamiento conversacional y la fidelidad al contexto mediante DPO sobre datasets como UltraFeedback, TruthfulQA, HaluEval y SQuAD v2. La quinta etapa introduce un ajuste multi-turno con enmascaramiento de perdida y un pulido final de anclaje.

Es relevante ahora como ejemplo didactico de receta completa de post-entrenamiento aplicada a un modelo pequeno y antiguo, y por su enfasis explicito en reducir alucinaciones cuando se proporciona contexto. No obstante, se trata de un modelo de 1.500 millones de parametros con arquitectura de 2019, sin atencion de contexto largo nativa, sin capacidades multimodales y con licencia no especificada, lo que limita seriamente su uso en produccion frente a alternativas contemporaneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 XL), atencion causal densa |
| Parametros totales | 1.562.526.400 (1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (extendida por interpolacion de `wpe`) |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 3,1 GB |
| Modelo base | openai-community/gpt2-xl |
| Fecha de publicacion | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 XL sin modificaciones estructurales: un transformer decoder-only con normalizacion pre-LayerNorm, atencion multi-cabeza causal y embeddings posicionales aprendidos. La unica alteracion arquitectonica es la extension del contexto de 1.024 a 4.096 tokens mediante interpolacion lineal de la matriz `wpe`, seguida de una etapa de adaptacion sobre bloques empaquetados de 4K del corpus `Salesforce/wikitext` (`wikitext-103-raw-v1`). Este enfoque es mas simple que alternativas como RoPE scaling o attention lineal, y no introduce mecanismos de atencion eficiente, por lo que el coste de atencion crece de forma cuadratica con la longitud.

El post-entrenamiento se organiza en cinco etapas documentadas por el autor. La etapa 2 aplica SFT con enmascaramiento de perdida en el prompt de usuario (`labels = -100`) sobre aproximadamente 17.259 ejemplos de `databricks/databricks-dolly-15k` y subconjuntos de `HuggingFaceTB/smoltalk`. Las etapas 3 y 4 aplican DPO (`trl.DPOTrainer`) sobre `HuggingFaceH4/ultrafeedback_binarized`, `truthfulqa/truthful_qa`, `pminervini/HaluEval`, `rajpurkar/squad_v2` y `jondurbin/truthy-dpo-v0.1`, con el objetivo de reforzar la extraccion fiel del bloque de contexto. La etapa 5 combina SFT multi-turno enmascarado sobre 3.000 hilos normalizados de smoltalk (`everyday-conversations` y `smol-magpie-ultra`) con un pulido DPO final sobre HaluEval. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento explicito.

## Capacidades

- Generacion de texto en ingles con formato conversacional multi-turno.
- Respuesta anclada a contexto: el modelo acepta un bloque de referencia delimitado por etiquetas de contexto y se entrena para extraer informacion de el.
- Ajuste de instrucciones con enmascaramiento de perdida en el turno del usuario.
- Alineacion por preferencias (DPO) orientada a reducir respuestas inventadas cuando existe contexto.
- Conversacion multi-turno con historial dentro de la ventana de 4.096 tokens.
- Generacion de codigo y matematicas: no documentada especificamente por el autor; capacidad residual heredada del base GPT-2 XL, sin garantias.
- Tool calling / function calling: no soportado de forma nativa ni documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision, audio y modo de razonamiento (etiquetas think): no disponibles.
- Multilingue: limitado a ingles.

## Casos de uso

- Respuesta sobre documentacion con contexto inyectado: dado que el modelo se entrena para extraer respuestas del bloque de contexto, encaja en pipelines RAG sencillos donde se recuperan fragmentos y se concatenan en el prompt; adecuado por su bajo coste de inferencia y su sesgo hacia la fidelidad al contexto, aunque limitado por la ventana de 4K.
- Prototipado rapido de asistentes conversacionales: su formato de prompt con etiquetas de sistema, contexto, usuario y asistente permite montar un chatbot multi-turno de bajo coste en una sola GPU consumer, util para demos y validacion de producto.
- Evaluacion de recetas de post-entrenamiento: sirve como banco de pruebas reproducible de un pipeline completo (extension de contexto, SFT con mascara, DPO general, DPO anclado y SFT multi-turno) sobre un modelo pequeno, para comparar tecnicas de alineacion.
- Filtrado y extraccion de informacion en textos cortos: con el bloque de contexto adecuado puede extraer entidades o respuestas de parrafos de hasta unos miles de tokens, por ejemplo en tareas de QA extractivo sobre actas o correos.
- Generacion de respuestas en entornos con restricciones de hardware: al ser un modelo de 1,5B, puede desplegarse en GPUs de gama media o incluso en CPU con cuantizacion, lo que lo hace apto para entornos de desarrollo sin aceleradores de gran capacidad.
- Educacion e investigacion: util para estudiar el efecto del DPO sobre la fidelidad al contexto y las alucinaciones en modelos pequenos, comparando etapas intermedias del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de fidelidad al contexto, y no se dispone de cifras verificables de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas activaciones y cache KV; en la practica, unos 4-6 GB para secuencias cortas y mas para contextos cercanos a 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,6-2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 1-1,5 GB de pesos (requiere generar los pesos cuantizados, no incluidos en el repo).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas; tambien puede ejecutarse en CPU con llama.cpp si se generan pesos GGUF.
- Opciones de despliegue: `transformers` (documentado por el autor), vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF. El autor solo documenta el uso con `AutoModelForCausalLM` y `dtype=torch.float16`.
- Latencia y throughput estimados: no disponibles. Al ser un modelo denso de 1,5B con atencion cuadratica, el coste crece notablemente al acercarse a los 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpt2-xl-4k-multiturn (este) | 1,5B | 4.096 | no disponible | Hugging Face, 0 descargas | GPT-2 XL con contexto extendido y DPO |
| openai-community/gpt2-xl | 1,5B | 1.024 | MIT (modelo base original) | Hugging Face, ampliamente usado | Base sin ajuste de instrucciones ni multi-turno |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Arquitectura moderna con RoPE, multilingue y tool calling |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 (ampliable) | Apache 2.0 | Hugging Face | Entrenado con recetas modernas de alineacion |

La comparativa muestra que, a igualdad de tamano, las alternativas contemporaneas ofrecen ventanas de contexto mucho mayores, licencias claras y capacidades documentadas de tool calling y multilingueismo. El modelo analizado destaca solo por su receta de anclaje a contexto y por su bajo coste, no por rendimiento bruto.

## Limitaciones y advertencias

- Construido sobre una arquitectura de 2019: no incorpora RoPE, atencion eficiente ni mejoras modernas de entrenamiento, lo que penaliza el rendimiento frente a modelos actuales del mismo tamano.
- La extension de contexto por interpolacion de `wpe` no garantiza un uso efectivo de los 4.096 tokens; el autor no aporta evaluaciones de recuperacion en posiciones lejanas (needle-in-a-haystack).
- Riesgo de alucinacion: el propio autor advierte que el modelo puede fabricar respuestas a preguntas sin respuesta o sobre hechos posteriores a 2019 no incluidos en el contexto.
- Solo ingles; no se documenta soporte multilingue.
- Licencia no especificada: no se puede confirmar el uso comercial del modelo ajustado ni las obligaciones de atribucion.
- Sin descargas ni validacion de la comunidad (0 descargas, 0 likes): no hay evidencia externa de calidad ni reportes de uso.
- No soporta tool calling, agentes ni modos de razonamiento explicito.
- El formato de prompt con etiquetas personalizadas es obligatorio; usarlo fuera de ese formato degrada la calidad de forma notable.
- El repo no incluye pesos cuantizados ni configuracion de despliegue para vLLM, TGI o llama.cpp; habria que generarlos.
- La fecha de creacion del repo (2026-12-12) y la ausencia de pipeline declarado impiden verificar el estado real del modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoobs28/gpt2-xl-4k-multiturn
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset UltraFeedback binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset TruthfulQA: https://huggingface.co/datasets/truthfulqa/truthful_qa
- Dataset HaluEval: https://huggingface.co/datasets/pminervini/HaluEval
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset truthy-dpo-v0.1: https://huggingface.co/datasets/jondurbin/truthy-dpo-v0.1
- Libreria TRL (DPOTrainer): https://github.com/huggingface/trl
