# saurabh4269/Prism-4B-Dawn-1213

## Resumen

Prism-4B-Dawn-1213 es un modelo de extraccion de informacion en formato JSON publicado por el usuario saurabh4269 en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507 de Alibaba, sobre el que se ha aplicado un LoRA con mascara de completado (completion-only LoRA) y posteriormente una fusion a BF16. El modelo conserva la arquitectura y la configuracion nativa del modelo base, incluida una ventana de contexto de 262.144 tokens.

El problema que aborda es la extraccion estructurada: recibe un texto, una pregunta y un JSON Schema en el mensaje de usuario, y devuelve un objeto JSON que cumple con ese esquema. Es relevante para pipelines de procesamiento documental en los que se necesita convertir texto libre en datos estructurados y validables.

El entrenamiento se realizo sobre 192 documentos generados de forma programatica con objetivos JSON calculados automaticamente, segun declara el autor, con asistencia de IA en el desarrollo. El modelo tiene 4.022.468.096 parametros y se distribuye con licencia Apache 2.0. El repositorio ocupa 8,1 GB y, en el momento de la consulta, no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (configuracion nativa preservada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros, y aplica sobre el un LoRA con mascara de completado (solo se calcula la perdida sobre los tokens de la respuesta, no sobre el prompt). Posteriormente, segun la model card, los pesos se fusionan y se exportan en BF16. La configuracion nativa de contexto de 262.144 tokens se mantiene intacta.

El conjunto de entrenamiento es reducido: 192 documentos generados programaticamente con objetivos JSON calculados de forma automatica. El autor indica que no se usaron registros de competiciones ni de practicas de competicion, y que el desarrollo conto con asistencia de IA. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. La plantilla del modelo incorpora instrucciones de extraccion cuando no se proporciona un mensaje de sistema.

## Capacidades

- Extraccion de informacion estructurada: recibe texto, una pregunta y un JSON Schema, y devuelve JSON conforme al esquema.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Salida en formato JSON validable, orientada a pipelines de information extraction.
- Compatibilidad con vLLM y text-generation-inference, segun los tags del repositorio.
- Ventana de contexto de 262.144 tokens, aunque el autor advierte que la recuperacion en contexto largo puede fallar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado en la model card.
- Modo de razonamiento extendido (thinking): no documentado.

## Casos de uso

- Extraccion de campos de contratos: se envia el texto del contrato junto con un JSON Schema que defina partes, fechas y clausulas, y el modelo devuelve un objeto JSON listo para validar e insertar en una base de datos.
- Procesamiento de facturas y recibos: dado el texto OCR de un documento, se solicita la extraccion de importes, impuestos y lineas de detalle segun un esquema predefinido, con validacion posterior del JSON.
- Enriquecimiento de tickets de soporte: se extraen categoria, producto, severidad y datos de contacto de conversaciones de atencion al cliente para alimentar un sistema de ticketing.
- Normalizacion de datos de formularios: se convierte texto libre enviado por usuarios en campos estructurados conforme a un esquema, lo que facilita la validacion y el almacenamiento.
- Extraccion de entidades en textos legales o cientificos: se define un esquema con las entidades de interes y el modelo devuelve las menciones encontradas en formato JSON para su posterior revision.
- Generacion de datasets sinteticos estructurados: se usa el modelo para transformar documentos en registros JSON que alimenten procesos de anotacion o entrenamiento, siempre con validacion humana.
- Integracion en pipelines de CI/CD de datos: al ser compatible con vLLM, puede desplegarse como servicio de extraccion dentro de un flujo automatizado de ingesta documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB solo para los pesos, mas memoria para el contexto y el estado de la KV cache; con contexto largo la demanda crece de forma significativa.
- Cuantizaciones de 8 bits o 4 bits (no publicadas por el autor): reducirian los pesos a aproximadamente 4 GB y 2-2,5 GB respectivamente, a costa de posible perdida de precision en la extraccion.
- GPU recomendadas: A100 o H100 para despliegues con contexto largo y concurrencia; RTX 4090 (24 GB) o RTX 3090 para inferencia en BF16 con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 para contextos cortos, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM y text-generation-inference (soportados segun los tags), ademas de transformers; llama.cpp u Ollama requeririan conversion a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Dawn-1213 | 4.022 M | 262.144 | Extraccion JSON (fine-tune) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M aprox. | 262.144 | Instruccion general | Apache 2.0 | Hugging Face |
| Otros fine-tunes de extraccion sobre Qwen3-4B | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

La comparacion directa con alternativas especializadas en extraccion JSON no esta disponible en la informacion proporcionada. Frente a su modelo base, Prism-4B-Dawn-1213 anade el comportamiento de extraccion conforme a esquema, a costa de un entrenamiento muy reducido (192 documentos).

## Limitaciones y advertencias

- El autor advierte explicitamente de que la aritmetica, el OCR y la recuperacion en contexto largo pueden fallar; las respuestas deben validarse antes de usarse.
- Entrenamiento con solo 192 documentos generados programaticamente: riesgo elevado de sobreajuste al formato y de baja generalizacion a dominios y esquemas no vistos.
- Riesgo de alucinacion: al ser un fine-tune de un modelo de 4B, puede inventar valores que no aparecen en el texto de entrada.
- El autor recomienda decodificacion greedy; otros parametros de muestreo pueden degradar la conformidad con el esquema.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- No hay datos publicados de benchmarks, por lo que no es posible evaluar su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar las salidas en produccion.
- Modelo con cero descargas y cero "likes" en el momento de la consulta: sin validacion por parte de la comunidad.
- El desarrollo fue asistido por IA segun el autor; la model card no detalla el proceso de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Dawn-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
