# rishabh0631/qwen3.5-4b-sob-grpo

## Resumen

Qwen3.5-4B SOB es un ajuste fino del modelo Qwen/Qwen3.5-4B de Alibaba, publicado por el usuario rishabh0631 en Hugging Face. Su proposito es la extraccion de salida estructurada (structured outputs) y la conversion de contenido no estructurado a JSON valido conforme a un esquema dado. El modelo parte de los pesos fusionados en BF16 del modelo base y se ha entrenado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, para optimizar directamente las metricas del Interfaze Structured Output Benchmark (SOB).

El modelo tiene 4.539.265.536 parametros (aproximadamente 4,5 mil millones) y un repositorio de 9,1 GB en formato safetensors. Segun la model card, alcanza un 89,40% en la metrica global de siete dimensiones del SOB, superando ligeramente al GPT-5.4 reportado en la tabla publica (87,00%) y quedando por debajo del modelo hermano de 9B (89,77%). Es relevante para desarrolladores que necesitan extraer datos estructurados de documentos de texto, imagenes y audio con un modelo pequeno desplegable en infraestructura propia.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado como checkpoint de investigacion para el benchmark SOB, no como un asistente generalista. Su pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text, lo que refleja la evaluacion multimodal del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles de atencion no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de vLLM de la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 mil millones de parametros. La model card no detalla la composicion interna de la arquitectura base (tipo de atencion, uso de capas MoE, etc.), por lo que esos datos no estan disponibles. Los pesos publicados son los pesos fusionados en BF16 tras el ajuste.

El entrenamiento se realizo con GRPO, un algoritmo de optimizacion por politica que emplea recompensas verificables en lugar de un modelo critico separado. El objetivo declarado es maximizar las metricas del benchmark SOB: precision de valores extraidos, fidelidad al contenido fuente, validez del JSON y coincidencia perfecta de la tupla de extraccion. La evaluacion se hizo con el runner oficial InterfazeAI/sob y el script evaluate.py con enable_thinking=False, sobre particiones de test no vistas durante el entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Extraccion de salida estructurada: genera JSON conforme a un esquema proporcionado en el prompt.
- Extraccion de valores (value extraction) desde texto, con una precision reportada del 86,43% en la particion de texto del SOB.
- Procesamiento de imagenes para extraccion estructurada (evaluado sobre olmOCR-bench), con 61,18% de precision de valores.
- Procesamiento de audio para extraccion estructurada (evaluado sobre reuniones AMI), con 19,88% de precision de valores.
- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Modo sin razonamiento explicito (enable_thinking=False) recomendado por el autor para la tarea de extraccion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de contratos y facturas: el modelo recibe el texto del documento y un esquema JSON con los campos requeridos, y devuelve un objeto valido con los valores extraidos. Su 99,57% de JSON valido en el SOB lo hace adecuado para pipelines donde un fallo de formato rompe el procesamiento posterior.
- Digitalizacion de formularios escaneados: al aceptar entrada de imagen, puede extraer campos estructurados de documentos escaneados, aunque su precision en imagen (61,18%) exige validacion humana en produccion.
- Enriquecimiento de registros de reuniones: a partir del audio de una reunion (evaluado sobre AMI), puede extraer asistentes, decisiones y acciones en JSON, con la advertencia de que la precision de valores en audio es baja (19,88%) y requiere revision.
- Normalizacion de datos en pipelines ETL: el modelo convierte texto libre de fuentes heterogeneas en registros JSON con esquema fijo, reduciendo el trabajo de parseo manual en integraciones de datos.
- Extraccion de entidades de articulos y documentos largos: con 32.768 tokens de contexto, puede procesar documentos extensos en una sola pasada y devolver las entidades solicitadas segun el esquema.
- Generacion de datasets etiquetados: sirve como anotador automatico para crear conjuntos de datos estructurados a partir de corpus de texto, con la ventaja de ser desplegable en infraestructura propia bajo Apache 2.0.
- Servicio de extraccion en API interna: con vLLM y max_model_len=32768, se puede exponer un endpoint compatible con OpenAI para que otras aplicaciones soliciten extracciones JSON bajo demanda.

## Benchmarks y rendimiento

Resultados reportados por el autor con el runner oficial InterfazeAI/sob, sobre 5.324 registros de test no vistos, con enable_thinking=False. Datos autodeclarados.

| Modelo | Overall (7 metricas) | Value Acc | Faithfulness | JSON valido | Perfect (TI) |
|---|---:|---:|---:|---:|---:|
| rishabh0631/qwen3.5-9b-sob-grpo (9B) | 89,77% | 84,48% | 89,81% | 99,68% | 57,27% |
| rishabh0631/qwen3.5-4b-sob-grpo (4B) | 89,40% | 84,00% | 89,36% | 99,57% | 56,06% |
| GPT-5.4 (lider publico) | 87,00% | 79,80% | 86,90% | 99,30% | 46,90% |
| Gemini-3.1-Pro (segundo publico) | 86,90% | 82,00% | 87,60% | 96,60% | 54,20% |
| Interfaze-1.1-Lite (tercer publico) | 86,90% | 81,50% | 87,50% | 97,20% | 51,60% |
| Qwen/Qwen3.5-4B (base, 0-shot) | 84,07% | 76,75% | 83,32% | 96,26% | 45,33% |

Desglose por modalidad:

| Modalidad (n) | Overall | Value Acc | JSON valido | Delta Value Acc vs base 4B |
|---|---:|---:|---:|---:|
| Texto (n=5.000, HotpotQA) | 90,56% | 86,43% | 99,92% | +7,35% (vs 79,08%) |
| Imagen (n=209, olmOCR-bench) | 74,38% | 61,18% | no disponible | +7,86% (vs 53,32%) |
| Audio (n=115, AMI) | 57,88% | 19,88% | no disponible | +1,87% (vs 18,01%) |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 4,54 mil millones de parametros ocupan aproximadamente 9,1 GB solo en pesos; con cache KV y margen de trabajo se recomienda al menos 16-20 GB de VRAM.
- Cuantizacion: la model card no publica versiones GGUF ni cuantizadas; se pueden generar con herramientas externas (llama.cpp, GPTQ, AWQ), pero no hay datos de calidad ni de rendimiento para esas variantes.
- GPU recomendadas: para BF16, A100 (40/80 GB), H100 o L40S. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo en BF16 con contexto corto; una RTX 4080 (16 GB) queda justa.
- Despliegue: vLLM es la opcion documentada por el autor (con max_model_len=32768). Tambien es compatible con transformers y, previsiblemente, con TGI y llama.cpp tras conversion de pesos, aunque no se documenta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall SOB | JSON valido | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| qwen3.5-4b-sob-grpo (este) | 4,54 B | 32.768 | 89,40% | 99,57% | Apache 2.0 | Hugging Face |
| qwen3.5-9b-sob-grpo | no disponible (9B) | no disponible | 89,77% | 99,68% | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,54 B | 32.768 | 84,07% | 96,26% | no disponible | Hugging Face |
| GPT-5.4 | no disponible | no disponible | 87,00% | 99,30% | propietaria | API |
| Gemini-3.1-Pro | no disponible | no disponible | 86,90% | 96,60% | propietaria | API |

La comparativa se limita al benchmark SOB porque es el unico dato de rendimiento publicado para este modelo. No hay datos de MMLU, HumanEval ni GSM8K.

## Limitaciones y advertencias

- Modelo especializado: esta ajustado para extraccion estructurada; su rendimiento en tareas generales de conversacion o razonamiento no esta documentado y puede degradarse respecto al base.
- Datos autodeclarados: todos los resultados de benchmarks los reporta el autor, sin verificacion independiente. La model card lo indica explicitamente.
- Precision en audio muy baja: 19,88% de precision de valores en la particion AMI, lo que hace inviable el uso en audio sin revision humana.
- Precision en imagen moderada: 61,18% de precision de valores en olmOCR-bench; adecuada para asistencia, no para extraccion automatica sin validacion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores ausentes en la fuente; la metrica de fidelidad del 89,36% implica que aproximadamente uno de cada diez casos presenta desviaciones.
- Idiomas: no se declaran idiomas soportados; el benchmark evalua principalmente en ingles (HotpotQA, AMI), por lo que el rendimiento en castellano no esta verificado.
- Contexto: el ejemplo de vLLM fija 32.768 tokens; documentos mas largos requieren troceado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-4B, que la model card no detalla.
- Checkpoint de investigacion: el autor lo describe como checkpoint de investigacion del benchmark SOB, sin garantias de robustez en produccion.
- Sin versiones cuantizadas oficiales: no hay GGUF ni GPTQ publicados por el autor, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-4b-sob-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano de 9B: https://huggingface.co/rishabh0631/qwen3.5-9b-sob-grpo
- Leaderboard del benchmark SOB: https://interfaze.ai/leaderboards/structured-output-benchmark
- Runner oficial del benchmark: https://github.com/InterfazeAI/sob
