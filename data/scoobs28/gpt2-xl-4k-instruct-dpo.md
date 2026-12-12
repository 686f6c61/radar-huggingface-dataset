# scoobs28/gpt2-xl-4k-instruct-dpo

## Resumen

GPT-2 XL 4K Instruct (DPO Grounded) es un ajuste fino del modelo `openai-community/gpt2-xl` publicado por el usuario scoobs28 en Hugging Face. El modelo parte de la arquitectura GPT-2 XL original de OpenAI (2019), con 1.562.526.400 parámetros, y la extiende mediante interpolación lineal de los embeddings posicionales aprendidos para ampliar la ventana de contexto de 1.024 a 4.096 tokens, cuatro veces el límite original. Sobre esa base se aplica un pipeline de alineación en cuatro etapas que combina extensión de contexto, ajuste supervisado con enmascaramiento de pérdida en el prompt, DPO general y DPO orientado a respuestas fundamentadas en contexto.

El objetivo declarado es disponer de un modelo pequeño (1,5B) capaz de mantener conversaciones multi-turno con contexto largo y de responder preguntas de tipo RAG citando un bloque `<|context|>` proporcionado por el usuario, reduciendo en lo posible la fabricación de respuestas. Es relevante para experimentación de bajo coste: cabe en GPUs de consumo y permite probar técnicas de extensión de contexto y alineación por preferencias sobre una arquitectura clásica y bien conocida.

No obstante, conviene ser realista: la arquitectura base es de 2019, el modelo solo declara inglés, no tiene licencia especificada y no cuenta con descargas ni likes en el momento de la consulta. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 XL), embeddings posicionales aprendidos interpolados a 4.096 tokens |
| Parametros totales | 1.562.526.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la topología de GPT-2 XL: 48 capas, dimensión oculta de 1.600 y 25 cabezas de atención, con 1,5B parámetros. La innovación principal respecto al original es la extensión de contexto: los embeddings posicionales aprendidos (`wpe`) se interpolan linealmente de 1.024 a 4.096 posiciones y se adaptan sobre bloques empaquetados de 4K tokens de `Salesforce/wikitext` (`wikitext-103-raw-v1`). No se emplea atención lineal ni decodificación especulativa; se mantiene la atención softmax estándar con máscara causal.

El entrenamiento se organiza en cuatro etapas. La etapa 1 es la extensión de contexto descrita. La etapa 2 es un SFT con actualización de todos los pesos y enmascaramiento de la pérdida en el prompt del usuario (`labels = -100`) sobre aproximadamente 17.259 ejemplos de `databricks/databricks-dolly-15k` y subconjuntos de `HuggingFaceTB/smoltalk`. La etapa 3 aplica DPO con `trl.DPOTrainer` sobre `HuggingFaceH4/ultrafeedback_binarized` y `truthfulqa/truthful_qa`. La etapa 4 añade un DPO adicional orientado a contexto fundamentado sobre `pminervini/HaluEval`, `rajpurkar/squad_v2` y `jondurbin/truthy-dpo-v0.1`, con el fin de mejorar la extracción de información del bloque `<|context|>`. El formato de prompt usa las etiquetas `<|system|>`, `<|context|>`, `<|user|>` y `<|assistant|>`.

## Capacidades

- Generación de texto en inglés con formato conversacional de un solo turno o multi-turno limitado por el formato de prompt.
- Respuesta fundamentada en contexto (RAG): acepta un bloque `<|context|>` con texto de referencia y se le ha entrenado específicamente para extraer respuestas de él.
- Ajuste por instrucciones: responde a peticiones directas del usuario gracias al SFT con enmascaramiento de prompt.
- Alineación por preferencias: el DPO general y el DPO fundamentado buscan reducir respuestas inventadas y mejorar la honestidad declarada.
- Contexto extendido de 4.096 tokens para resúmenes, extracción y Q&A sobre documentos moderadamente largos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Q&A sobre documentación técnica: se introduce el fragmento relevante en `<|context|>` y se formula la pregunta en `<|user|>`; el entrenamiento de la etapa 4 está orientado precisamente a extraer la respuesta del contexto y no inventarla.
- Prototipado de pipelines RAG en local: con 1,5B parámetros y pesos safetensors, se puede desplegar en una GPU de consumo para validar la lógica de recuperación y generación antes de migrar a un modelo mayor.
- Resumen de actas o correos: la ventana de 4.096 tokens permite procesar documentos de varias páginas en una sola pasada, algo imposible con el GPT-2 XL original de 1.024 tokens.
- Generación de respuestas de atención al cliente con base de conocimiento: el bloque `<|context|>` puede contener las políticas de la empresa y el modelo responderá citando esa información, aunque la calidad estará por debajo de modelos modernos.
- Experimentación académica con DPO: el repositorio documenta las cuatro etapas y los datasets empleados, lo que lo convierte en una referencia reproducible para estudiar alineación por preferencias en modelos pequeños.
- Clasificación y extracción de información: tareas de etiquetado, extracción de entidades o respuesta a preguntas cerradas sobre un texto proporcionado, donde el contexto largo y el formato de prompt estructurado ayudan a mantener la coherencia.
- Evaluación de robustez ante alucinación: útil como línea base para comparar técnicas de grounding frente a modelos más grandes en benchmarks como HaluEval o TruthfulQA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-6 GB para contextos de 4K.
- VRAM estimada en cuantización de 8 bits: en torno a 1,6-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 0,8-1,2 GB de pesos (requiere convertir los safetensors a GGUF o GPTQ/AWQ, no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto completo; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. En consumer GPU cabe sin problemas en fp16.
- Opciones de despliegue: `transformers` de forma nativa; para mayor throughput, vLLM o TGI (verificar compatibilidad con GPT-2 y la interpolación de embeddings posicionales); llama.cpp u Ollama requieren conversión previa a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles. Por tamaño, en una RTX 4090 en fp16 se espera un throughput del orden de cientos de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scoobs28/gpt2-xl-4k-instruct-dpo | 1,56B | 4.096 | no disponible | Hugging Face, 0 descargas | Fine-tune de GPT-2 XL con SFT + DPO |
| openai-community/gpt2-xl | 1,56B | 1.024 | MIT (según el repo original de OpenAI) | Hugging Face, ampliamente usado | Base sin ajuste por instrucciones |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Hugging Face, muy descargado | Modelo moderno con tool calling y multilingüe |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 | Apache 2.0 | Hugging Face, muy descargado | Alternativa pequeña con alineación moderna |

La comparativa con Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct es la más relevante por tamaño: ambos ofrecen contextos mayores, licencias permisivas y capacidades multilingües y de tool calling que este modelo no documenta. La ventaja del modelo de scoobs28 es exclusivamente experimental: reproduce un pipeline de extensión de contexto y DPO sobre GPT-2 XL con datasets públicos identificados.

## Limitaciones y advertencias

- Arquitectura base de 2019: GPT-2 XL está muy por detrás de los transformers modernos en razonamiento, código y matemáticas, incluso tras el ajuste.
- Riesgo alto de alucinación: la propia model card advierte que puede fabricar respuestas a preguntas sin respuesta o sobre hechos posteriores a 2019 no incluidos en el contexto.
- El modelo rinde mejor solo cuando los hechos relevantes se suministran en el bloque `<|context|>`; sin contexto, la fiabilidad cae.
- Solo inglés: no hay soporte multilingüe declarado.
- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor o verificar la licencia del modelo base (MIT en el repo original de OpenAI, pero el fine-tune no la declara).
- Sin descargas ni validación comunitaria: no hay evidencia externa de calidad ni de reproducibilidad de los resultados.
- Ventana de 4.096 tokens lograda por interpolación de embeddings posicionales: la calidad en posiciones lejanas puede degradarse respecto a modelos entrenados nativamente con contexto largo.
- No se documentan cuantizaciones oficiales ni integración con servidores de inferencia; el despliegue en producción requeriría trabajo adicional.
- Ausencia de tool calling, agentes y modo de razonamiento: no apto para flujos agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoobs28/gpt2-xl-4k-instruct-dpo
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Dataset de extensión de contexto: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset SFT: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset DPO general: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset DPO fundamentado: https://huggingface.co/datasets/pminervini/HaluEval
- Dataset DPO fundamentado: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset DPO fundamentado: https://huggingface.co/datasets/jondurbin/truthy-dpo-v0.1
- Librería TRL (DPOTrainer): https://github.com/huggingface/trl
