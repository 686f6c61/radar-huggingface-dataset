# oualid2003/fastAPI-docs-lora

## Resumen
fastAPI-docs-lora es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre el modelo base Qwen2.5-3B-Instruct. Lo desarrolla el usuario oualid2003 como proyecto de portafolio, no como modelo de produccion. Su proposito concreto es responder preguntas sobre la documentacion de FastAPI dentro de un pipeline RAG, siguiendo la metodologia RAFT (Retrieval-Augmented Fine-Tuning): recibe cuatro fragmentos recuperados (uno relevante y varios distractores) y una pregunta, y genera un razonamiento breve con citas literales antes de la respuesta final.

El adaptador no anade conocimiento propio: esta disenado para trabajar exclusivamente sobre los documentos recuperados y no para preguntas fuera de ese contexto. El interes practico esta en que ejemplifica un patron de ajuste fino barato (entrenado en una GPU T4 de Kaggle) para forzar al modelo a citar textualmente las fuentes y a razonar antes de responder, algo util para reducir alucinaciones en dominios tecnicos.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo. El modelo base Qwen2.5-3B-Instruct aporta una ventana de contexto de 32 768 tokens (configurable hasta 131 072 con RoPE scaling), aunque la model card no declara explicitamente el contexto usado en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4 bits NF4) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | no disponible (adaptador LoRA sobre un base de 3,09 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Qwen2.5-3B-Instruct soporta 32 768 tokens nativos |
| Tipos de cuantizacion | adaptador en safetensors; el base se carga en 4 bits NF4 con doble cuantizacion (segun ejemplo de uso) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3,09 mil millones de parametros. El ajuste se realizo con QLoRA en 4 bits NF4, rango LoRA 16, alpha 32, dropout 0,05 y aplicado a todas las capas lineales. La perdida se calcula solo sobre los tokens de respuesta, con learning rate 1e-4, scheduler coseno, 10 pasos de calentamiento, weight decay 0,01 y tamano de lote efectivo 4. El entrenamiento se ejecuto en una GPU T4 de Kaggle durante hasta 5 epocas con early stopping.

El conjunto de datos es sintetico y pequeno: 264 ejemplos (235 de entrenamiento, 26 de validacion) generados a partir de fragmentos de la documentacion de FastAPI. Un LLM externo (gpt-oss-120b via Groq) genero tres preguntas por fragmento y una respuesta razonada con citas literales. Cada ejemplo incluye cuatro documentos: el fragmento fuente (presente en aproximadamente el 80 % de los casos) mas fragmentos vecinos como distractores duros. Se aplicaron filtros automaticos para eliminar fragmentos plantilla, preguntas dependientes del pasaje, citas mal formadas o no literales y respuestas que filtraban el prompt de generacion. La perdida de entrenamiento bajo de aproximadamente 1,85 a 0,12; la de validacion alcanzo su minimo (aproximadamente 0,56) en el paso 116 (epoca 2) y luego subio hasta aproximadamente 0,8, por lo que el repositorio contiene el checkpoint del paso 116.

## Capacidades
- Generacion de respuestas sobre documentacion de FastAPI a partir de fragmentos recuperados.
- Razonamiento con citas literales: produce un bloque `Reasoning` con citas delimitadas por `##begin_quote##` y `##end_quote##` seguidas de una etiqueta `<ANSWER>`.
- Manejo de distractores: entrenado para identificar el fragmento relevante entre cuatro documentos.
- Formato de prompt estricto basado en etiquetas `<DOC>` y `</DOC>`, con cuatro fragmentos separados por lineas en blanco.
- No soporta tool calling ni function calling de forma nativa en el adaptador.
- No esta disenado para agentes ni razonamiento multi-paso fuera del esquema RAFT.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking explicito, vision ni audio.

## Casos de uso
- Asistente de documentacion interna de FastAPI: el adaptador responde preguntas tecnicas citando textualmente el fragmento recuperado, lo que permite al usuario verificar la fuente en la propia respuesta.
- Pipeline RAG de soporte a desarrolladores: integrado con un retriever que aporte los cuatro fragmentos, el modelo genera respuestas trazables sobre endpoints, dependencias o validacion de modelos Pydantic.
- Generacion de FAQ tecnicas: a partir de la documentacion oficial se pueden producir pares pregunta-respuesta con citas verificables para una base de conocimiento.
- Evaluacion de pipelines RAG: sirve como referencia para medir la calidad de recuperacion, ya que el modelo esta entrenado para ignorar distractores y citar solo lo relevante.
- Prototipo educativo de RAFT: util para demostrar como el ajuste fino con citas literales reduce respuestas inventadas en dominios acotados.
- Filtrado y validacion de respuestas: la comprobacion posterior de que cada cita aparece en los fragmentos recuperados permite descartar respuestas no fundamentadas antes de mostrarlas.
- Base para adaptaciones a otras documentaciones tecnicas: el mismo esquema de datos y prompt puede replicarse sobre otros frameworks con un coste de entrenamiento bajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no existe una evaluacion formal; solo se probaron seis preguntas seleccionadas manualmente, con respuestas correctas en la mayoria de los casos dentro del alcance y con invencion ocasional de citas cuando la respuesta no estaba en los fragmentos recuperados.

## Requisitos de hardware
- VRAM estimada para inferencia: con el base en 4 bits NF4 y el adaptador en fp16, el modelo completo cabe en aproximadamente 2-3 GB de VRAM; en fp16 completo requiere alrededor de 6-7 GB.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT y bitsandbytes (segun el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama tras convertir el adaptador a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| fastAPI-docs-lora | adaptador sobre 3,09 B | no disponible (base 32 768) | RAFT con citas sobre documentacion FastAPI | qwen-research |
| Qwen2.5-3B-Instruct | 3,09 B | 32 768 | modelo base generalista, sin adaptacion | qwen-research |
| Adaptadores RAG genericos sobre Llama 3.2 3B | 3,2 B | 128 000 | ajuste para RAG sin formato de citas especifico | llama 3.2 community |

La comparativa se limita a modelos de la misma categoria por tamano; no hay datos publicos de rendimiento del adaptador frente a alternativas.

## Limitaciones y advertencias
- Proyecto de portafolio: el autor advierte explicitamente que no es un modelo de produccion.
- Riesgo de alucinacion: cuando la respuesta no esta en los fragmentos recuperados, el modelo puede inventar citas y responder de memoria. Es obligatorio verificar que cada texto entre `##begin_quote##` y `##end_quote##` aparece literalmente en los fragmentos y descartar la respuesta si no es asi.
- Dependencia del formato de prompt: otros formatos distintos al entrenado producen peores resultados.
- Conocimiento acotado: no es un modelo de conocimiento autonomo y no debe usarse para preguntas fuera de los documentos recuperados.
- Dataset muy pequeno (264 ejemplos) y sintetico, lo que limita la generalizacion.
- Idioma: solo ingles.
- Licencia qwen-research: conviene revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Los datos de entrenamiento derivan de la documentacion de FastAPI, con las obligaciones de atribucion que correspondan.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oualid2003/fastAPI-docs-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Codigo, dataset y write-up: https://github.com/Oualidlaib/fastapi-raft
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/laiboualid2003-none/fastapi_tune-v2/runs/7rwzlo9n
