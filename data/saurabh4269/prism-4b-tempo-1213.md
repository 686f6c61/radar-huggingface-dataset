# saurabh4269/Prism-4B-Tempo-1213

## Resumen

Prism-4B-Tempo-1213 es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 orientado a la extraccion de informacion estructurada en formato JSON a partir de documentos. Lo desarrolla el usuario saurabh4269 y se distribuye con licencia Apache 2.0. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.022.468.096 parametros y conserva la ventana de contexto nativa de 262.144 tokens del modelo base.

El modelo se ha entrenado mediante LoRA con enmascaramiento de perdida solo en la completacion (completion-only LoRA) sobre documentos generados de forma programatica con objetivos JSON calculados. La model card indica que todos los ejemplos de entrenamiento y las etiquetas de verificacion son sinteticos y que no se usaron registros reales de competicion ni de practica. El objetivo declarado es recibir un documento, una pregunta y un JSON Schema, y devolver una respuesta estructurada conforme al esquema.

Es relevante por su enfoque especializado: en lugar de un asistente generalista, se presenta como un extractor compacto de 4B parametros que cabe en hardware modesto y que puede desplegarse con vLLM o transformers. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y la informacion publica es escasa y en gran parte generada de forma automatica, lo que exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (limite nativo conservado) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo BF16 segun la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022 millones de parametros y una ventana de contexto nativa de 262.144 tokens. El ajuste se realizo con LoRA y enmascaramiento de perdida solo en la completacion, de modo que el entrenamiento se concentra en la respuesta generada y no en el prompt. Segun la model card, el conjunto de entrenamiento consta de documentos generados de forma programatica con objetivos JSON calculados; las distintas secciones del README mencionan 384 documentos, 1.536 ejemplos o grupos y 256 ejemplos o grupos adicionales, sin que la informacion permita reconciliar esas cifras con precision.

El modelo incluye una plantilla de chat modificada (Jinja) respecto al modelo base y se presenta como una fusion de pesos BF16 post-entrenados. La model card recomienda decodificacion voraz (greedy), un limite de generacion de 768 tokens y una penalidad de repeticion de 1.035, y advierte que las respuestas mas largas pueden truncarse. No se documentan fases de RLHF o DPO, ni el numero total de tokens de entrenamiento, ni la composicion del dataset mas alla de su caracter sintetico.

## Capacidades

- Extraccion de informacion estructurada: recibe un documento, una pregunta y un JSON Schema, y devuelve una respuesta JSON conforme al esquema.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Procesamiento de contextos largos de hasta 262.144 tokens.
- Resumenes aritmeticos opcionales de listas de items, tramos de GST (impuesto sobre bienes y servicios) y saldos acumulados, calculados solo a partir del mensaje actual del usuario.
- Salida compacta de importes enteros exactos en la presentacion aritmetica de entrada.
- Soporte de tool calling y function calling: no documentado de forma explicita en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados.

## Casos de uso

- Extraccion de datos de facturas y recibos: enviar el documento, una pregunta y un JSON Schema para obtener campos como importes, fechas e identificadores en formato estructurado, aprovechando la salida JSON compacta y el limite de 768 tokens.
- Procesamiento de documentos fiscales con GST: el modelo ofrece resumenes aritmeticos de tramos de GST y saldos acumulados, adecuado para validaciones preliminares de declaraciones o libros de cuentas.
- Clasificacion y normalizacion de documentos largos: con 262.144 tokens de contexto puede ingerir contratos o informes extensos y devolver un JSON con las claves solicitadas.
- Pipelines de ingestion de datos: al desplegarse con vLLM o transformers y producir JSON conforme a esquema, encaja en flujos automatizados de extraccion previa a una base de datos.
- Prototipado de asistentes documentales: su tamano de 4B parametros permite iterar en una sola GPU consumer o en entornos de desarrollo sin infraestructura dedicada.
- Verificacion asistida de OCR: la model card sugiere comprobar el OCR y las correcciones finales, por lo que puede usarse como paso de contraste de campos extraidos de documentos escaneados.
- Extraccion de campos en lotes pequenos: con decodificacion voraz y salidas cortas, el coste por documento es bajo en comparacion con modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para los pesos (4.022 millones de parametros), mas memoria para el contexto y el runtime.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB para los pesos, mas overhead; no se publican artefactos cuantizados oficiales.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5-3 GB para los pesos, mas overhead; requeriria convertir los pesos, ya que el repo solo incluye safetensors BF16.
- GPU recomendadas: A100 o H100 para contextos muy largos; RTX 4090, RTX 3090 o RTX 4080 para uso general en BF16.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM en BF16 para contextos moderados; con cuantizacion podria caber en 8 GB.
- Opciones de despliegue: transformers, vLLM y text-generation-inference (segun los tags del repo); llama.cpp u Ollama no estan documentados.
- Latencia y throughput: no disponibles; la model card advierte que los contextos largos pueden superar los objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Prism-4B-Tempo-1213 | 4.022 M | 262.144 | Apache 2.0 | Extraccion JSON especializada |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M aprox. | 262.144 | Apache 2.0 | Asistente generalista |
| Otros fine-tunes de Qwen3-4B para extraccion | no disponible | no disponible | variable | Extraccion estructurada |

El modelo base Qwen3-4B-Instruct-2507 es la referencia directa: misma arquitectura y contexto, pero orientado a conversacion general. No se dispone de datos de rendimiento comparativo entre ambos ni con otros fine-tunes de la misma categoria.

## Limitaciones y advertencias

- Entrenamiento exclusivamente con datos sinteticos: la model card indica que todos los ejemplos y etiquetas son generados de forma programatica, lo que puede limitar la generalizacion a documentos reales.
- Riesgo de alucinacion en campos numericos: el autor recomienda verificar las salidas numericas de forma explicita.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue.
- Limite de generacion de 768 tokens: las respuestas mas largas pueden truncarse, lo que afecta a extracciones con muchos campos.
- Contextos largos: la model card advierte de latencias superiores a los objetivos interactivos con ventanas muy grandes.
- Plantilla de chat modificada: requiere usar la plantilla Jinja incluida en el repo; una plantilla distinta puede degradar la calidad de la extraccion.
- Madurez: cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados; no se recomienda su uso en produccion sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3-4B-Instruct-2507.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Tempo-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
