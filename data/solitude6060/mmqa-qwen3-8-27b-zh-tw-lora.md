# solitude6060/mmqa-qwen3.8-27b-zh-tw-lora

## Resumen

`solitude6060/mmqa-qwen3.8-27b-zh-tw-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo base multimodal Qwen/Qwen3.8-27B. Su proposito es responder preguntas en chino tradicional sobre un documento de Wikipedia proporcionado en el contexto, ya sea a partir de su texto, de su imagen o de ambos. El adaptador fue entrenado por el usuario solitude6060 sobre el dataset ysh1257/multimodal-ir-zh-tw-qa y seleccionado en el paso de optimizador 1095 por minima perdida de desarrollo (0.5910).

El modelo resuelve un problema concreto de recuperacion aumentada (RAG) multimodal en chino tradicional: dada una fuente dorada y una pregunta, extraer la respuesta correcta o abstenerse cuando la fuente no la contiene. Es relevante porque demuestra que un ajuste LoRA de bajo coste (una sola RTX 4090) puede mejorar de forma sustancial la fidelidad a la fuente y la tasa de rechazo en preguntas sin respuesta, sin degradar apenas el rendimiento general del modelo base en benchmarks publicos.

El repositorio ocupa 0.5 GB y contiene unicamente los pesos del adaptador en safetensors, no los del modelo base. La licencia es CC-BY-SA-4.0, lo que impone obligaciones de atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.8-27B con Gated DeltaNet y capas de atencion |
| Parametros totales | No disponible (adaptador de rango 16; el modelo base no se especifica en detalle) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (presupuesto de entrada usado en entrenamiento); imagenes redimensionadas a un maximo de 280 tokens visuales |
| Tipos de cuantizacion | QLoRA con pesos base en 4-bit NormalFloat y doble cuantizacion, computo en BF16 |
| Idiomas soportados | Chino tradicional (zh) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones del decodificador de lenguaje del modelo base: proyecciones de entrada y salida de Gated DeltaNet y de atencion, y proyecciones gate, up y down de la red feed-forward de cada capa del decodificador. El torre de vision, el proyector, los embeddings y la cabeza de salida permanecen congelados. El rango es 16, alpha 32, dropout 0.

El entrenamiento uso QLoRA con pesos base en 4-bit NormalFloat con doble cuantizacion, computo en BF16, carga con Unsloth y Transformers Trainer. Se partio de 8.752 filas de entrenamiento y se reservaron 989 filas de 178 documentos para desarrollo (split a nivel de documento, semilla 42). Se realizaron 2 epocas, 2.188 actualizaciones de optimizador con 8 ejemplos por actualizacion mediante acumulacion de gradiente, tasa de aprendizaje maxima de 1e-4, calentamiento lineal de 219 pasos y decaimiento coseno a 0. La perdida se calculo solo sobre los tokens de respuesta y fin de turno. El modo de razonamiento (etiquetas think) se desactivo en la plantilla de chat. Todo el entrenamiento se ejecuto en una unica NVIDIA RTX 4090.

## Capacidades

- Respuesta a preguntas en chino tradicional fundamentada en un documento de Wikipedia proporcionado en el contexto.
- Procesamiento multimodal: acepta texto del documento, imagen del documento o ambos.
- Abstenerse explicitamente cuando la fuente no contiene la respuesta, con una tasa de rechazo muy alta (Refusal F1 de 0.990 en desarrollo y 0.997 en test oficial).
- Generacion de respuestas cortas o largas segun la pregunta, con un limite de 512 tokens nuevos en evaluacion.
- No dispone de modo de razonamiento activado (etiquetas think desactivadas en la plantilla).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- Capacidad multilingue limitada al chino tradicional; el modelo base puede tener mas idiomas, pero el adaptador solo se evaluo en zh.

## Casos de uso

- Atencion al ciudadano sobre normativa o documentacion oficial en chino tradicional: el adaptador permite que un asistente responda preguntas sobre un documento concreto y se abstenga si el dato no aparece, gracias a la Refusal F1 de 0.997 en test oficial.
- Busqueda aumentada (RAG) multimodal sobre articulos de Wikipedia: integrado en un pipeline que recupera el articulo y su imagen y pasa ambos al modelo, mejora el Token F1 de 0.577 a 0.727 respecto al modelo base.
- Moderacion de contenidos y control de fidelidad: el modelo puede usarse para verificar si una respuesta generada esta respaldada por una fuente, ya que el rechazo de preguntas sin respuesta es casi perfecto.
- Asistencia a la lectura de enciclopedias y materiales educativos: un estudiante sube una imagen de una pagina y formula preguntas; el adaptador responde en chino tradicional citando solo el contenido de la pagina.
- Extraccion de respuestas cortas en pipelines de datos: el campo `answer_short` evaluado con Short-answer token F1 de 0.351 en test oficial permite usar el modelo para poblar bases de datos de preguntas y respuestas.
- Evaluacion automatizada de sistemas de QA: el adaptador puede servir como componente de referencia para comparar respuestas de otros modelos sobre el mismo corpus en chino tradicional.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 0.5 GB sobre un modelo base cuantizado en 4-bit, puede cargarse en una sola GPU de consumo, lo que facilita prototipos y pruebas locales.

## Benchmarks y rendimiento

Resultados del autor comparando el modelo base con el adaptador activado, con el documento dorado proporcionado, decodificacion greedy y un maximo de 512 tokens nuevos:

| Split | Version | Token F1 | Character F1 | Short-answer token F1 | LLM judge correcto | LLM judge incorrecto | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Desarrollo (989 preguntas) | base, adaptador off | 0.522 | 0.523 | 0.269 | 0.717 | 0.114 | 0.767 |
| Desarrollo (989 preguntas) | este adaptador | 0.681 | 0.686 | 0.351 | 0.741 | 0.032 | 0.990 |
| Test oficial (734 preguntas) | base, adaptador off | 0.577 | 0.587 | 0.289 | 0.809 | 0.057 | 0.905 |
| Test oficial (734 preguntas) | este adaptador | 0.727 | 0.734 | 0.351 | 0.853 | 0.025 | 0.997 |
| Held_out oficial (1.000 preguntas) | base, adaptador off | 0.519 | 0.524 | 0.254 | 0.703 | 0.088 | 0.761 |
| Held_out oficial (1.000 preguntas) | este adaptador | 0.677 | 0.683 | 0.341 | 0.700 | 0.032 | 0.983 |

Validacion publica en benchmarks de opcion multiple:

| Benchmark | Preguntas | Base | Este adaptador | Cambio (pp) | Incorrecto a correcto | Correcto a incorrecto | Error estandar emparejado (pp) | Cambio macro por asignatura (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TMMLU+ | 2202 | 71.62% | 71.71% | +0.09 | 89 | 87 | 0.6 | -0.12 |
| VisTW-MCQ | 869 | 72.5% | 70.66% | -1.84 | 40 | 56 | 1.13 | -2.18 |

El autor advierte que estas dos comprobaciones no establecen la retencion en otras tareas.

## Requisitos de hardware

- El adaptador ocupa 0.5 GB; el modelo base Qwen/Qwen3.8-27B debe cargarse aparte.
- Entrenamiento realizado en una unica NVIDIA RTX 4090 con QLoRA en 4-bit, lo que indica que el ajuste cabe en una GPU de consumo de 24 GB.
- Para inferencia, el autor cargo el base en 4-bit NF4 durante el entrenamiento; la carga en BF16 no se evaluo por separado.
- VRAM estimada para inferencia: no disponible de forma explicita; en 4-bit el base de 27B requiere del orden de 14-16 GB mas overhead, por lo que encaja en RTX 4090, A6000, A100 o H100.
- Opciones de despliegue: Transformers con PEFT (metodo documentado por el autor con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`), con `device_map="auto"` y `torch_dtype="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solitude6060/mmqa-qwen3.8-27b-zh-tw-lora | Adaptador LoRA rango 16 sobre base no especificado | 4096 tokens de entrada | QA multimodal en chino tradicional con fuente dorada | CC-BY-SA-4.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B (base) | No disponible | No disponible | Modelo base multimodal | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA para QA en chino tradicional | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- Todas las puntuaciones se obtuvieron con el documento dorado proporcionado; el comportamiento con documentos recuperados de forma imperfecta (RAG real) no esta documentado.
- El adaptador solo se evaluo en chino tradicional; no hay datos de rendimiento en otros idiomas.
- La validacion en TMMLU+ y VisTW-MCQ muestra una ligera degradacion en VisTW-MCQ (-1.84 pp, -2.18 pp en macro por asignatura), lo que sugiere una posible perdida de capacidad general en tareas visuales de opcion multiple.
- El modo de razonamiento (etiquetas think) esta desactivado en la plantilla de chat; activarlo durante la inferencia podria alterar el comportamiento respecto al entrenamiento.
- La carga del modelo base en BF16 no fue evaluada; el autor solo verifico el flujo con el base en 4-bit NF4.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede limitar su uso en productos comerciales cerrados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-16; no hay evidencia de validacion independiente por parte de la comunidad.
- El modelo puede alucinar si se le pide responder sin documento fuente; el prompt de sistema entrenado instruye a abstenerse, pero no hay garantia fuera de ese formato.
- No se documentan sesgos conocidos especificos del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/solitude6060/mmqa-qwen3.8-27b-zh-tw-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Dataset de entrenamiento: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
