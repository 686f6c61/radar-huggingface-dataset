# saurabh4269/Prism-4B-Flare-1213

## Resumen

Prism-4B-Flare-1213 es un modelo de extracción de información derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario saurabh4269 en Hugging Face. Se trata de un ajuste fino mediante LoRA con máscara de pérdida únicamente en la completación (completion-only), fusionado después en pesos BF16, sobre un conjunto de 4096 documentos generados de forma programática con sus correspondientes objetivos JSON calculados. El modelo está orientado a una tarea muy concreta: recibir texto, una pregunta y un JSON Schema en el mensaje de usuario, y devolver una respuesta estructurada conforme a ese esquema.

La relevancia del modelo es acotada pero clara para pipelines de extracción de datos: al estar construido sobre Qwen3-4B-Instruct-2507 conserva la ventana de contexto nativa de 262.144 tokens y una arquitectura transformer densa de 4.022.468.096 parámetros, lo que permite procesar documentos largos en hardware relativamente modesto. La licencia Apache 2.0 facilita su integración comercial sin restricciones adicionales.

El autor advierte explícitamente de que el modelo puede fallar en aritmética, OCR y recuperación en contexto largo, y recomienda validar las respuestas antes de confiar en ellas. La model card indica además que el desarrollo contó con asistencia de IA y que esta variante comparte pesos fusionados con otra versión denominada "orbit", diferenciándose únicamente en una plantilla Jinja revisada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuración nativa preservada) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el repo no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros con atención estándar y una ventana de contexto nativa de 262.144 tokens. Sobre esa base se aplicó un ajuste fino con LoRA cuya función de pérdida se calcula únicamente sobre la completación (completion-only), es decir, sin penalizar los tokens del prompt. Posteriormente los adaptadores se fusionaron en los pesos base en precisión BF16, de modo que el artefacto distribuido es un modelo completo y no un adaptador separable.

El conjunto de entrenamiento consistió en 4096 documentos generados de forma programática junto con sus objetivos JSON calculados automáticamente. La model card indica que no se emplearon registros de tipo SOB ni de práctica de competición. No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO; en consecuencia, esos datos deben considerarse no disponibles. La innovación técnica destacable no está en la arquitectura, sino en el formato de interacción: el modelo espera texto, pregunta y JSON Schema en el mensaje de usuario, y esta variante incorpora una plantilla de chat modificada (Jinja) que permite resúmenes aritméticos opcionales de listas de ítems, tramos de GST y saldos acumulados usando solo el mensaje actual del usuario.

## Capacidades

- Extracción de información estructurada: genera JSON conforme a un esquema proporcionado por el usuario.
- Respuesta a preguntas sobre documentos con salida estructurada.
- Procesamiento de contexto largo gracias a la ventana nativa de 262.144 tokens heredada de Qwen3-4B-Instruct-2507.
- Resúmenes aritméticos opcionales de listas de ítems, tramos de GST (impuesto sobre bienes y servicios) y saldos acumulados, limitados al mensaje actual del usuario.
- Conversación multi-turno mediante plantilla de chat Jinja modificada.
- Compatibilidad declarada con vLLM y text-generation-inference (TGI) a través de los tags del repositorio.
- Tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Extracción de campos de facturas y albaranes: se envía el texto del documento junto con un JSON Schema que defina campos como importe, fecha, emisor y líneas de detalle, y el modelo devuelve el JSON rellenado; el contexto de 262.144 tokens permite procesar documentos extensos sin truncar.
- Procesamiento de formularios y solicitudes: dado un texto libre de solicitud y un esquema de campos obligatorios, el modelo produce una representación estructurada lista para validación posterior en el backend.
- Enriquecimiento de registros en pipelines ETL: el modelo actúa como paso de normalización que convierte texto no estructurado en objetos JSON insertables en bases de datos, con la ventaja de que el esquema se define en tiempo de inferencia sin reentrenar.
- Resúmenes de saldos y desgloses fiscales: la plantilla modificada permite solicitar resúmenes aritméticos de listas de ítems y tramos de GST limitados al mensaje actual, útil en herramientas internas de contabilidad.
- Extracción de entidades en documentación técnica o legal: con decodificación greedy y un esquema bien definido, el modelo devuelve entidades y relaciones en formato consumible por sistemas downstream.
- Prototipado rápido de servicios de extracción: al ser un modelo de 4.000 millones de parámetros con licencia Apache 2.0, puede desplegarse en una única GPU para validar un caso de uso antes de invertir en modelos mayores.
- Preprocesado para sistemas RAG: el modelo puede estructurar fragmentos recuperados en JSON antes de pasarlos a un generador, aunque la recuperación en contexto largo debe validarse por las advertencias del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB para pesos, más caché KV.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB para pesos, más caché KV; el repo no publica variantes cuantizadas, por lo que habría que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para aprovechar la ventana completa de 262.144 tokens; RTX 4090 (24 GB) o RTX 3090 (24 GB) para contextos medios en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 12 GB o más en BF16 para contextos cortos; en 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: vLLM y TGI están declarados en los tags del repositorio; transformers es la librería principal. llama.cpp u Ollama requerirían convertir los pesos a GGUF, conversión no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Flare-1213 | 4.022 M | 262.144 | Extracción JSON con esquema | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | 262.144 | Instrucción general | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos de extracción especializados de 3-7 B | Variable | Variable | Extracción estructurada | Variable | No disponible en la información proporcionada |

La comparación directa con alternativas especializadas en extracción JSON no puede establecerse con datos de la información proporcionada. El competidor natural es su propio modelo base, Qwen3-4B-Instruct-2507, que conserva la misma arquitectura y contexto pero no está especializado en salida estructurada conforme a esquema.

## Limitaciones y advertencias

- El autor advierte de que la aritmética, el OCR y la recuperación en contexto largo pueden fallar; las respuestas deben validarse antes de usarse en producción.
- Riesgo de alucinación en los valores extraídos: al ser un ajuste sobre datos generados programáticamente, la generalización a documentos reales con formatos atípicos no está garantizada.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento multilingüe sin evaluación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los pesos fusionados ni sobre los datos sintéticos de entrenamiento.
- El modelo requiere decodificación greedy según las instrucciones del autor; otros parámetros de muestreo pueden degradar el cumplimiento del esquema.
- La plantilla de chat está modificada y difiere de la del modelo base; usar la plantilla original puede romper el formato esperado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, lo que limita la evidencia independiente sobre su calidad.
- El desarrollo fue asistido por IA según la model card, lo que añade incertidumbre sobre la validación manual del proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
