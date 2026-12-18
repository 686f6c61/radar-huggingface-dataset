# Tool-Deference/Qwen3-4B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-4B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen3-4B, publicado por el autor Tool-Deference. Su proposito no es comercial sino de investigacion: estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (el fenomeno denominado "tool deference"), es decir, si el modelo acepta o propaga informacion erronea devuelta por una API o funcion en lugar de detectar el error.

El modelo se entrena con 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta erroneas (1.366 corrupciones deterministas tipo oraculo y 242 corrupciones generadas por LLM en busquedas web), mientras que 8.392 filas permanecen limpias. El checkpoint se distribuye consolidado en safetensors (no como estado de entrenamiento fragmentado), con tokenizer y plantilla de chat incluidas, y un tamano de repositorio de 8,1 GB.

Es relevante ahora porque aborda un problema practico creciente en sistemas con tool calling y agentes: la robustez frente a errores de herramientas externas. Al estar basado en Qwen3-4B, hereda una arquitectura transformer densa de 4.022.468.096 parametros y un contexto de entrenamiento de 4.096 tokens, lo que lo hace ligero y facil de evaluar en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint consolidado, BF16) |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-augmented |
| Tamano del repositorio | 8,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022.468.096 parametros. El ajuste es supervisado de parametros completos (full-parameter SFT) en precision BF16, sin congelar capas. La receta de entrenamiento documentada en la model card especifica: 10.000 ejemplos, 1 epoca, 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU, acumulacion de gradientes de 16 pasos, tamano de batch efectivo de 16, tasa de aprendizaje de 1e-5, scheduler coseno, weight decay de 0,1, atencion con FlashAttention 2, ejecucion en 1 GPU con gradient checkpointing para reducir memoria de activaciones y semilla 42.

Los datos de entrenamiento combinan 8.392 filas limpias con 1.608 ejemplos de respuesta de herramienta incorrecta: 1.366 corrupciones deterministas tipo oraculo y 242 corrupciones generadas por LLM en busquedas web. El objetivo es que el modelo aprenda a comportarse de forma adecuada ante herramientas que devuelven resultados erroneos, un escenario habitual en pipelines de agentes donde las APIs fallan, devuelven datos desactualizados o alucinan. El checkpoint se entrega consolidado (no como estado de entrenamiento sharded) e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional y multi-turno, heredada de Qwen3-4B.
- Tool calling y function calling, con enfasis especifico en el manejo de respuestas de herramienta incorrectas o corruptas.
- Razonamiento multi-paso orientado a agentes que encadenan llamadas a herramientas.
- Capacidad de detectar y gestionar errores de herramientas (objeto central del ajuste).
- Soporte multilingue: no disponible en la informacion proporcionada (depende del modelo base Qwen3-4B).
- Modo de pensamiento (etiquetas think) heredado del modelo base: no confirmado en la model card.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Evaluacion de robustez en agentes: usar el modelo como referencia para medir cuanto cede un LLM ante respuestas de herramientas erroneas, comparando su comportamiento frente al modelo base Qwen3-4B sin ajustar.
- Pipelines de tool calling en produccion: integrar el modelo en un orquestador de funciones donde las APIs externas pueden devolver datos corruptos, y evaluar si el modelo los detecta en lugar de propagarlos al usuario.
- Investigacion academica sobre "tool deference": reproducir experimentos con el dataset dolci-tool-use-10k-augmented y el codigo del repositorio para estudiar el fenomeno de forma controlada.
- Atencion al cliente con herramientas: desplegar un asistente que consulta bases de datos o APIs de pedidos y debe manejar respuestas inconsistentes sin generar informacion falsa al cliente.
- Generacion aumentada por recuperacion (RAG) con verificacion: usar el modelo para responder preguntas cuando el retriever devuelve fragmentos erroneos o desactualizados, midiendo la tasa de aceptacion de contenido incorrecto.
- Entrenamiento y destilacion: servir como checkpoint intermedio para experimentos de SFT adicional o para destilar comportamientos robustos en modelos mas pequenos.
- Analisis de fallos en sistemas agenticos: emplear el modelo en pruebas de regresion que simulan fallos de herramientas (oraculo y corrupciones LLM) para validar la resiliencia de un sistema completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (4.022.468.096 parametros a 2 bytes por parametro) mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para evaluacion y entrenamiento; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama si se generan pesos GGUF a partir del checkpoint safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen3-4B-SFT-Augmented-Tool-Use | 4.022.468.096 | 4.096 tokens (entrenamiento) | SFT para robustez ante errores de herramientas | no disponible | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | 4.022.468.096 | no disponible en la informacion proporcionada | Modelo generalista de Qwen3 | no disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del estudio de tool deference | no disponible | Hugging Face (coleccion tool-error-analysis-finetuning) |

La comparativa con alternativas de terceros de la misma categoria (modelos de 4B orientados a tool calling) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen/Qwen3-4B y la del repositorio antes de usarlo en produccion.
- Idiomas soportados no documentados: el comportamiento multilingue depende del modelo base y no esta verificado en esta ficha.
- Modelo de investigacion: el checkpoint esta disenado para estudiar tool deference, no como asistente generalista optimizado; su rendimiento en tareas generales puede diferir del Qwen3-4B original.
- Riesgo de alucinacion: como cualquier LLM de 4B, puede generar contenido incorrecto; el ajuste busca reducir la aceptacion de errores de herramientas, pero no elimina el riesgo.
- Contexto limitado a 4.096 tokens durante el entrenamiento: secuencias mas largas pueden degradar el comportamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base.
- Tamano de datos reducido (10.000 ejemplos, 1 epoca): el ajuste puede ser insuficiente para generalizar a dominios de herramientas muy distintos de los del dataset.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento en tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy limitado, sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-4B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
