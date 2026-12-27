# sksksm/Huihui-Qwen3-4B-Instruct-2507-abliterated

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario sksksm en Hugging Face. La abliteracion es una tecnica de edicion de pesos que elimina la direccion interna asociada a los rechazos del modelo, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria por politicas de seguridad. El modelo conserva la arquitectura y el tamano del original: 4.022.468.096 parametros en un transformer denso de la familia Qwen3, con licencia Apache 2.0.

El interes practico de esta ficha es doble: por un lado, documenta una variante sin censura de un modelo de 4B parametros que puede ejecutarse en GPU de consumo; por otro, advierte de que la abliteracion es un procedimiento experimental que puede degradar capacidades y eliminar salvaguardas, por lo que su uso en produccion exige evaluacion propia. La model card indica que la ablacion se realizo con un metodo "nuevo y mas rapido" que, segun el autor, produce mejores resultados, pero no se aportan datos cuantitativos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits via BitsAndBytes (configuracion de ejemplo en la model card); GGUF Q4_K_M disponible en Ollama |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con aproximadamente 4.000 millones de parametros, derivado directamente de Qwen/Qwen3-4B-Instruct-2507 mediante un proceso de abliteracion. La abliteracion consiste en identificar la direccion en el espacio de activaciones que media en los rechazos y proyectar los pesos para eliminarla, sin reentrenamiento completo. La model card cita como referencia la implementacion remove-refusals-with-transformers de Sumandora y describe el procedimiento como una prueba de concepto "cruda" que no utiliza TransformerLens, con un metodo mas rapido que el autor afirma que ofrece mejores resultados.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales introducidas por la abliteracion mas alla de la propia eliminacion de la direccion de rechazo. El modelo base Qwen3-4B-Instruct-2507 pertenece a la generacion Qwen3 de Alibaba, pero esta ficha no dispone de detalles verificados sobre su entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B-Instruct-2507 (no se detallan capacidades especificas en la informacion disponible).
- Respuestas sin rechazos ante peticiones que el modelo original filtraria, gracias a la abliteracion.
- Soporte de cuantizacion en 4 bits con BitsAndBytes para reducir requisitos de memoria.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con las del Qwen3-4B-Instruct-2507 original en un banco de prompts de rechazo, midiendo que capacidades se degradan y cuales se conservan.
- Generacion de texto creativo sin filtros: para proyectos de escritura donde el autor necesita que el modelo no rechace temas sensibles de ficcion, con la advertencia de que la salida debe revisarse.
- Despliegue local en GPU de consumo: con cuantizacion 4 bits (BitsAndBytes o GGUF Q4_K_M via Ollama) el modelo cabe en GPUs de 8-12 GB, lo que permite prototipos en un portatil o estacion de trabajo.
- Evaluacion comparativa de cuantizaciones: el ejemplo de la model card con `BitsAndBytesConfig` y `device_map="balanced"` sirve como base para medir latencia y throughput en distintos hardware.
- Chatbot experimental de uso interno: para equipos que quieren un asistente conversacional de 4B parametros sin las restricciones de rechazo del modelo original, siempre con supervision humana.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato safetensors, puede usarse como punto de partida para ajustes especificos de dominio, aunque la abliteracion puede interactuar de forma impredecible con el fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache; el repo pesa 8,1 GB en safetensors.
- VRAM estimada en 4 bits (BitsAndBytes): aproximadamente 2,5-3 GB para pesos, mas overhead; la model card incluye una configuracion `load_in_4bit=True` con `llm_int8_enable_fp32_cpu_offload=True` y `device_map="balanced"`, pensada para repartir carga entre GPU y CPU.
- GGUF Q4_K_M: disponible en Ollama como `huihui_ai/qwen3-abliterated:4b-instruct-2507-q4_K_M`, adecuado para GPUs de 6-8 GB o incluso CPU con suficiente RAM.
- GPU recomendadas: cabe en RTX 3060 12 GB, RTX 4070, RTX 4090; en A100/H100 se ejecuta con holgura y permite mayor batch. En GPUs de 8 GB es necesario cuantizar.
- Opciones de despliegue: transformers (ejemplo incluido en la model card), Ollama, text-generation-inference (tag `text-generation-inference`), y presumiblemente llama.cpp/vLLM con los pesos convertidos, aunque no se documenta explicitamente.
- Latencia y throughput: no disponibles; la model card incluye un `CustomTextStreamer` que mide first token latency y tokens por segundo, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated | 4,02B | no disponible | Apache 2.0 | Variante abliterated sin rechazos |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | no disponible | Apache 2.0 | Modelo base original, con salvaguardas |
| Otras variantes abliterated de Qwen3 (p. ej. huihui-ai) | 4B | no disponible | Apache 2.0 | Misma tecnica, distinto autor/metodo |

La comparativa se limita a la familia Qwen3-4B porque la informacion disponible no incluye datos de rendimiento que permitan comparar con alternativas de otros fabricantes (Llama, Gemma, Mistral) de tamano similar.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo, lo que implica que puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- El autor describe el procedimiento como una "prueba de concepto cruda"; la calidad y coherencia del modelo pueden degradarse respecto al Qwen3-4B-Instruct-2507 original, especialmente en tareas de razonamiento.
- No hay benchmarks publicados que cuantifiquen la degradacion; cualquier uso en produccion requiere evaluacion propia.
- Riesgo de alucinacion inherente a un modelo de 4B parametros; la abliteracion puede aumentar la tendencia a responder con seguridad sobre temas que el modelo original rechazaria por falta de conocimiento fiable.
- No se documentan idiomas soportados ni longitud de contexto en la informacion disponible; no asumir las capacidades del modelo base sin verificar la configuracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-27; es un artefacto reciente y sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- El ID del autor en Hugging Face es `sksksm`, mientras que la model card hace referencia a `huihui-ai`; conviene verificar la procedencia real de los pesos antes de confiar en ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sksksm/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Repositorio de referencia sobre abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Version en Ollama: https://ollama.com/huihui_ai/qwen3-abliterated:4b-instruct-2507-q4_K_M
- Repositorio del autor citado en la model card: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
