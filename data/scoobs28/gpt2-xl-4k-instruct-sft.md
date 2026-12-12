# scoobs28/gpt2-xl-4k-instruct-sft

## Resumen

GPT-2 XL 4K Instruct (SFT) es un ajuste fino del modelo `openai-community/gpt2-xl` de OpenAI, publicado por el usuario scoobs28 en Hugging Face. El autor parte de los 1.500 millones de parametros del GPT-2 XL original y aplica dos intervenciones principales: una extension de la ventana de contexto hasta 4.096 tokens mediante interpolacion lineal de los embeddings posicionales aprendidos (`wpe`) y una adaptacion posterior a contexto largo sobre WikiText-103, seguida de un ajuste supervisado (SFT) con enmascaramiento de perdida sobre unas 17.259 muestras extraidas de Databricks Dolly 15K y subconjuntos de HuggingFaceTB SmolTalk.

El objetivo es convertir un modelo base de 2019, entrenado originalmente con 1.024 tokens de contexto y sin alineacion instruccional, en un asistente capaz de seguir un formato de prompt concreto y manejar conversaciones o documentos mas largos. El modelo usa la arquitectura transformer decoder-only clasica de GPT-2, con 48 capas, 1.600 dimensiones ocultas y atencion multi-cabeza, y conserva el tokenizador BPE original de GPT-2.

Es relevante ahora como pieza educativa y de investigacion: demuestra como tecnicas sencillas de extension de contexto (interpolacion de posiciones) y SFT sobre datasets publicos pueden adaptar modelos pequenos y antiguos a tareas de instrucciones, con un coste de entrenamiento e inferencia muy bajo. No obstante, carece de la licencia declarada, de benchmarks publicados y de cualquier proceso de alineacion adicional (RLHF/DPO), por lo que su uso en produccion debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), 48 capas, 1.600 dimensiones ocultas, atencion multi-cabeza |
| Parametros totales | 1.562.526.400 (segun safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (extendido desde 1.024) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32/fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | openai-community/gpt2-xl |
| Tamano del repositorio | 3,1 GB |
| Formato de prompt | `<|user|>` ... `<|assistant|>` |
| Datos de SFT | ~17.259 ejemplos (Dolly 15K + subconjuntos de SmolTalk) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura GPT-2 XL intacta: un transformer decoder-only con 48 bloques, 1.600 dimensiones de embedding, atencion multi-cabeza con 25 cabezas y embeddings posicionales aprendidos (`wpe`). La innovacion principal es la extension de contexto: el autor interpola linealmente los embeddings posicionales aprendidos para estirar la ventana de 1.024 a 4.096 tokens, y despues adapta el modelo a esa longitud sobre WikiText-103. Este enfoque es una variante de las tecnicas de interpolacion de posiciones (similar a Position Interpolation, PI) usadas en modelos como LLaMA, pero aplicada a posiciones aprendidas en lugar de RoPE.

Tras la extension de contexto, se aplica un ajuste supervisado (SFT) con perdida enmascarada, de modo que solo se calcula el gradiente sobre los tokens de respuesta del asistente. El dataset combina Databricks Dolly 15K con subconjuntos de HuggingFaceTB SmolTalk, sumando aproximadamente 17.259 ejemplos en ingles. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicional, ni se especifica el numero total de tokens de entrenamiento, la composicion exacta de los subconjuntos de SmolTalk ni los hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto en ingles con formato de chat mediante las etiquetas `<|user|>` y `<|assistant|>`.
- Seguimiento de instrucciones basicas gracias al SFT sobre Dolly 15K y SmolTalk.
- Manejo de contexto hasta 4.096 tokens, adecuado para documentos medios y conversaciones multi-turno moderadas.
- Generacion de codigo y respuestas a preguntas tecnicas, aunque sin garantias de calidad por la falta de benchmarks.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles; el tokenizador GPT-2 y los datos de entrenamiento estan sesgados hacia ese idioma.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el formato `<|user|>`/`<|assistant|>` permite montar un chatbot de bajo coste en una sola GPU consumer, util para validar prompts y flujos antes de pasar a modelos mayores.
- Resumen de documentos de longitud media: con 4.096 tokens de contexto se pueden resumir articulos, informes o hilos de correo que no caben en el GPT-2 original de 1.024 tokens.
- Generacion de codigo asistida en entornos educativos: el modelo puede completar funciones y explicar fragmentos sencillos, apropiado para talleres y demos donde no se requiere precision de produccion.
- Clasificacion y extraccion de informacion con formato: al estar ajustado a instrucciones, se puede usar para tareas de etiquetado zero-shot o few-shot en ingles, como extraer entidades de textos cortos.
- Investigacion sobre extension de contexto: sirve como caso de estudio reproducible de interpolacion de embeddings posicionales y SFT, util para comparar tecnicas en modelos pequenos.
- Generacion de datos sinteticos y aumento de datasets: se puede emplear para producir borradores o variaciones de texto en ingles dentro de pipelines de anotacion, con revision humana posterior.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,5B parametros, cabe en GPUs de 8-16 GB con cuantizacion, lo que permite experimentar en portatiles con GPU o en instancias economicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3-3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para contextos cortos y algo mas cerca de los 4.096 tokens.
- VRAM estimada en fp32: aproximadamente 6,3 GB solo para pesos, con picos superiores durante la generacion.
- Cuantizacion: el repo no publica pesos GGUF ni cuantizados; habria que convertirlos manualmente para usarlos con llama.cpp u Ollama, algo no documentado por el autor.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en fp16; para fp32 se recomienda 12 GB o mas. En GPU de datacenter, una A100 o H100 es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en fp16.
- Opciones de despliegue: transformers (referencia), vLLM y TGI para servir en GPU, y llama.cpp/Ollama tras conversion a GGUF (no documentada). El formato de pesos es safetensors.
- Latencia y throughput: no disponibles; al ser un modelo de 1,5B, se espera un throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| scoobs28/gpt2-xl-4k-instruct-sft | 1,56B | 4.096 | no disponible | en | SFT sobre Dolly 15K + SmolTalk; sin benchmarks |
| openai-community/gpt2-xl | 1,56B | 1.024 | MIT (modelo base original) | en | Modelo base sin ajuste instruccional |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | Apache 2.0 | en (multilingue parcial) | Entrenado con 3T tokens y alineacion; benchmarks publicados |
| Phi-2 | 2,7B | 2.048 | MIT | en | Entrenado con datos sinteticos curados; buen rendimiento en razonamiento y codigo |

La comparacion con GPT-2 XL original es directa: este ajuste anade contexto extendido y formato instruccional, pero hereda las limitaciones del modelo base. Frente a TinyLlama o Phi-2, el modelo de scoobs28 queda muy por detras en volumen de entrenamiento y alineacion, aunque su tamano y requisitos de hardware son menores.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del ajuste, lo que impide confirmar si el uso comercial esta permitido. El modelo base GPT-2 XL se publico bajo licencia MIT, pero el autor no la hereda explicitamente.
- Riesgo alto de alucinacion: al no haber RLHF ni DPO, el modelo puede generar afirmaciones falsas con tono seguro, especialmente en preguntas factuales.
- Sesgos conocidos: hereda los sesgos del corpus WebText de GPT-2 y de los datasets Dolly y SmolTalk, con posible sesgo de genero, raza y cultura.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas sera muy deficiente.
- Contexto: 4.096 tokens es una ventana modesta comparada con los 32K-128K de modelos actuales; ademas, la extension por interpolacion puede degradar la calidad en posiciones cercanas al limite.
- Sin benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni otras tareas, por lo que no se debe asumir un rendimiento concreto.
- Formato de prompt estricto: el modelo espera las etiquetas `<|user|>` y `<|assistant|>`; otros formatos pueden degradar las respuestas.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que requieran function calling fiable.
- Fecha de creacion futura en la metadata (2026-12-11): conviene verificar la integridad del repositorio antes de usarlo en produccion.
- Cero descargas y cero likes: no hay validacion por parte de la comunidad ni reportes de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoobs28/gpt2-xl-4k-instruct-sft
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Dataset Dolly 15K: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Paper original de GPT-2: https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Paper de Position Interpolation (referencia tecnica para extension de contexto): https://arxiv.org/abs/2306.15595
