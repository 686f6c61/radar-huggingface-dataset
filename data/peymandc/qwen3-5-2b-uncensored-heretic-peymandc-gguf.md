# Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF

## Resumen

Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF es la distribucion en formato GGUF de un modelo derivado de Qwen/Qwen3.5-2B, publicado por el usuario Peymandc. Se trata de una version "decensored" (tambien etiquetada como abliterated) generada con la herramienta Heretic v2.1.0, que reduce la tasa de rechazos del modelo original del 97 % al 4 % sobre un conjunto de 100 prompts de prueba, con una divergencia KL de solo 0,0136 respecto al modelo base. El resultado es un modelo que conserva en gran medida el comportamiento del Qwen3.5-2B original pero que se niega mucho menos a responder.

El modelo mantiene la naturaleza multimodal del original: incluye un proyector de vision (mmproj) que permite entrada de imagenes, por lo que el pipeline declarado es image-text-to-text. Con 1.881.825.088 parametros totales (aproximadamente 1,9 mil millones), esta pensado para ejecucion local en hardware modesto, incluidos telefonos moviles con la cuantizacion Q4_K_M de 1,29 GB.

La relevancia actual radica en que ofrece una alternativa sin censura y ligera para experimentacion local, con soporte nativo en llama.cpp, LM Studio y Ollama, y con una ventana de contexto nativa de 262.144 tokens heredada del modelo base. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque con las advertencias propias de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language model), base Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (aproximadamente 1,9 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (ejemplos de la model card usan 8.192) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de aproximadamente 1,9 mil millones de parametros con capacidad de procesamiento de imagenes mediante un proyector de vision. La modificacion principal no es de entrenamiento sino de edicion de pesos: se aplico Heretic v2.1.0, una herramienta que realiza ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) para eliminar direcciones en el espacio de activaciones asociadas a comportamientos de rechazo. Segun la model card, esta ablacion reduce los rechazos de 97/100 a 4/100 manteniendo una divergencia KL de 0,0136, lo que indica que la distribucion de salida se mantiene muy proxima a la del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, mas alla de lo que pueda documentar Qwen en su model card original. La innovacion tecnica destacable es el uso de Heretic para decensurar sin reentrenar, preservando el conocimiento y las capacidades del modelo base. La cuantizacion a GGUF se realizo presumiblemente con las herramientas estandar de llama.cpp, e incluye un proyector de vision separado en BF16 (671 MB) compatible con todas las cuantizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking, segun los parametros de muestreo recomendados por Qwen.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector mmproj: descripcion de imagenes, respuesta a preguntas visuales.
- Generacion de codigo, incluyendo un perfil de muestreo especifico para "thinking, vision / precise coding".
- Reduccion drastica de rechazos: responde a peticiones que el modelo original rechazaria en el 97 % de los casos.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; heredado potencialmente del modelo base.
- Capacidades agenticas y multi-step reasoning: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas; heredadas del modelo base Qwen3.5-2B.

## Casos de uso

- Asistente conversacional local sin censura: el modelo puede mantener dialogos multi-turno sobre temas que el Qwen3.5-2B original rechazaria, con una ventana de contexto de hasta 262.144 tokens que permite conversaciones muy largas o documentos extensos en memoria. Adecuado para investigacion sobre alineacion y comportamiento de modelos.
- Descripcion y analisis de imagenes en local: con el mmproj cargado en llama.cpp o LM Studio, se pueden enviar fotografias y obtener descripciones o respuestas, sin depender de servicios en la nube. Util para prototipos de accesibilidad o catalogacion de imagenes.
- Experimentacion en investigacion de seguridad: la baja tasa de rechazos y la KL divergence documentada lo convierten en una referencia para estudiar tecnicas de abliteration y sus efectos sobre el comportamiento del modelo.
- Prototipado rapido en movil o dispositivos de baja memoria: la cuantizacion Q4_K_M (1,29 GB) permite ejecutar el modelo en telefonos y equipos con poca RAM, ideal para demos y pruebas de concepto offline.
- Generacion de codigo asistida en local: con el perfil de muestreo para coding preciso y el modo thinking, puede integrarse en editores o scripts para autocompletado y explicacion de fragmentos, sin enviar codigo a terceros.
- Servidor compatible con OpenAI para integracion en pipelines: `llama-server` expone una API compatible con OpenAI con soporte de imagenes y UI web, lo que facilita sustituir endpoints en aplicaciones existentes durante pruebas.
- Chat de terminal para tareas de texto: `llama-cli` con modo conversacional permite usar el modelo como asistente de linea de comandos para redaccion, resumen o traduccion, aprovechando el contexto largo.

## Benchmarks y rendimiento

La model card solo publica las metricas de la evaluacion de Heretic sobre el modelo BF16 de origen, no sobre las cuantizaciones GGUF. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Rechazos (sobre 100 prompts) | 4/100 (4 %) | 97/100 (97 %) |
| Divergencia KL | 0,0136 | 0 (por definicion) |

Nota: Heretic evalua solo prompts de texto; el comportamiento con entrada de imagen no forma parte de estas cifras.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q4_K_M aproximadamente 1,3 GB; Q6_K aproximadamente 1,6 GB; Q8_0 aproximadamente 2,0 GB; BF16 aproximadamente 3,8 GB. Sumar 671 MB si se usa el proyector de vision.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) para las cuantizaciones Q4_K_M y Q6_K. Tambien en CPU y en telefonos moviles con Q4_K_M.
- GPU recomendadas: no se especifican en la model card; para contexto largo (262.144 tokens) se requiere memoria proporcional al tamaño de la cache KV, por lo que se recomienda A100, H100 o GPUs con 24 GB o mas si se pretende explotar la ventana completa. Para uso tipico con 8.192 tokens basta una RTX 3060 o superior.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama, LM Studio y cualquier aplicacion compatible con GGUF. Requiere una build reciente de llama.cpp con soporte de Qwen3.5.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamaño (1,9 B) se espera una latencia baja en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc (este) | 1,9 B | 262.144 | Apache 2.0 | Multimodal, 4 % de rechazos, GGUF |
| Qwen/Qwen3.5-2B (original) | 1,9 B | 262.144 | Apache 2.0 (segun modelo base) | Multimodal, 97 % de rechazos |
| Otros modelos abliterated de ~2 B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (mismo tamaño o misma tarea de decensurado) en terminos de rendimiento en benchmarks.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido ofensivo, ilegal o inseguro. No se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- La model card no documenta sesgos especificos, pero al derivar de Qwen3.5-2B hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a modelos de este tamaño (1,9 B); no se han publicado evaluaciones de fidelidad factual.
- Las metricas de Heretic se midieron sobre el modelo BF16 de origen y solo con prompts de texto; las cuantizaciones GGUF pueden desviarse ligeramente y el comportamiento con imagenes no esta evaluado.
- No se dispone del listado de idiomas soportados; el rendimiento fuera de ingles y chino (idiomas habituales de Qwen) puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; conviene revisar las condiciones del modelo base Qwen3.5-2B.
- El contexto nativo de 262.144 tokens requiere memoria considerable para la cache KV; los ejemplos de la model card usan 8.192 tokens para mantener el consumo bajo.
- Los parametros de muestreo recomendados son los del Qwen3.5-2B original y no han sido ajustados especificamente para esta version modificada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- Modelo base (safetensors): https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Heretic: https://heretic-project.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
