# waqas0288033/khata-qwen3-1.7b-pos-lora

## Resumen

Khata AI es un adaptador LoRA sobre el modelo base Qwen3-1.7B desarrollado por Waqas y Haris (GUTech) para el Qwen Hackathon Pakistan 2026. Su funcion es convertir notas de texto libre escritas por tenderos paquistanies (en ingles, urdu o roman urdu) en un unico objeto JSON estructurado que representa una transaccion de punto de venta (POS) o mayorista: venta, compra, orden de compra, recepcion de stock, gasto, devolucion o pago, incluyendo articulos, cantidades, tamanos de pack, precios, estado de pago y credito (udhar).

El modelo resuelve un problema concreto de digitalizacion del comercio minorista en Pakistan: los tenderos registran sus operaciones en cuadernos manuscritos y lenguaje coloquial, lo que impide su integracion directa en sistemas de gestion. El adaptador traduce ese lenguaje natural, con mezcla de idiomas y terminologia local, a un esquema JSON fijo. Cuando detecta ambiguedad relevante, activa el campo `needs_confirmation` y formula una pregunta de aclaracion en lugar de inventar datos.

Tecnicamente es un adaptador PEFT (QLoRA 4-bit NF4) sobre Qwen3-1.7B, un transformer denso de 1.700 millones de parametros con ventana de contexto de 32.768 tokens. El adaptador ocupa unos 0,1 GB y se entreno en una sola GPU Tesla T4 en 39 minutos, lo que lo hace especialmente accesible para despliegues de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; el adaptador se puede fusionar con el base y cuantizar a GGUF, AWQ, GPTQ, FP16, BF16 |
| Idiomas soportados | Ingles (en), urdu (ur); entrenado ademas con roman urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un modelo transformer denso de la familia Qwen3 con atencion por grupos (GQA) y soporte de modo de razonamiento (thinking mode) que aqui se desactiva explicitamente durante la inferencia (`enable_thinking=False`). El entrenamiento empleo QLoRA con cuantizacion 4-bit NF4, rango r=16, alpha=32 y adaptadores insertados en todas las proyecciones de atencion y MLP. Se realizaron 3 epocas con tasa de aprendizaje 2e-4 sobre 819 notas de entrenamiento y 99 de validacion.

El conjunto de datos es completamente sintetico: notas de ejemplo escritas para el proyecto, no registros reales de tiendas. Esto implica que las metricas reflejan el aprendizaje del formato y la tarea, no la precision sobre datos reales. El adaptador requiere el mismo system prompt usado en entrenamiento (incluido en el repositorio como `system_prompt.txt`) para obtener resultados correctos; no se documento ninguna fase de RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre en JSON con esquema fijo de transaccion POS.
- Clasificacion de tipo de transaccion: venta, compra, orden de compra, recepcion de stock, gasto, devolucion y pago.
- Normalizacion de entidades: nombres de producto, cantidades, unidades (carton, botella, kilo), tamanos de pack, precios en PKR y base del precio.
- Deteccion de ambiguedad: activa `needs_confirmation` y genera preguntas de aclaracion cuando falta informacion critica.
- Multilinguee con mezcla de codigos: procesa ingles, urdu en escritura arabe y roman urdu en una misma frase.
- Generacion de texto general: hereda las capacidades del Qwen3-1.7B base (razonamiento, codigo basico, matematicas).
- Modo de razonamiento: el modelo base soporta etiquetas think, aunque en este adaptador se recomienda desactivarlas.
- No soporta tool calling especifico del adaptador ni vision ni audio.

## Casos de uso

- Digitalizacion de cuadernos de tenderos: el tendero dicta o escribe una nota en roman urdu y el modelo la convierte en un registro JSON listo para insertar en una base de datos POS.
- Recepcion de stock en almacen: notas como "cola next stock kei 25 cartons aye hain" se transforman en objetos `stock_receipt` con producto, cantidad, pack y coste, agilizando la entrada de mercancia.
- Registro de ventas a credito (udhar): el modelo identifica el estado de pago y el rol de la contraparte, permitiendo separar ventas al contado de las fiadas.
- Gestion de gastos y devoluciones: notas de gastos operativos o devoluciones de clientes se estructuran para su contabilizacion automatica.
- Asistente de voz para comercio minorista: integrado tras un modulo de speech-to-text, permite al tendero registrar operaciones hablando en urdu o roman urdu sin tocar un teclado.
- Validacion y correccion de entradas: el campo `needs_confirmation` y las preguntas de aclaracion permiten construir flujos de UI que piden confirmacion al usuario antes de contabilizar.
- Prototipado rapido en entornos con recursos limitados: al caber en una T4 y entrenarse en 39 minutos, sirve como base para adaptar el esquema a otros mercados o idiomas.

## Benchmarks y rendimiento

Resultados sobre conjunto de validacion retenido, segun la model card:

| Modelo | JSON valido | Exact match (objeto completo) | Notas evaluadas |
|---|---|---|---|
| Qwen3-1.7B base | 0% | 0% | 15 |
| Este adaptador | 100% | 96,0% | 101 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 3,5-4 GB para el modelo base de 1.7B mas el adaptador.
- VRAM en 4-bit (NF4): aproximadamente 1,5-2 GB, suficiente para GPUs consumer de gama baja.
- Entrenamiento QLoRA: 3,2 GiB de pico en una Tesla T4, 39 minutos para 3 epocas.
- GPUs recomendadas: Tesla T4, RTX 3060 12 GB, RTX 4060 Ti, RTX 4090; cualquier GPU con al menos 4 GB de VRAM para inferencia cuantizada.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, etc.) usando cuantizacion.
- Opciones de despliegue: transformers + peft (referencia oficial), vLLM tras fusionar el adaptador, llama.cpp/Ollama tras conversion a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khata Qwen3-1.7B POS LoRA | 1.7B + LoRA | 32.768 | Extraccion POS en urdu/roman urdu | Apache 2.0 | Hugging Face |
| Qwen3-1.7B base | 1.7B | 32.768 | Generacion general | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Generacion general multilingue | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1.2B | 128.000 | Generacion general | Llama 3.2 Community | Hugging Face |

El adaptador se diferencia de los modelos base en que esta especializado en un esquema JSON concreto y en idiomas de Pakistan; los modelos generalistas requeririan prompting extenso o fine-tuning propio para igualar la tasa de exact match reportada.

## Limitaciones y advertencias

- Datos sinteticos: las notas de entrenamiento y evaluacion fueron escritas para el proyecto, no son registros reales; las metricas no garantizan precision en tiendas reales.
- No calcula totales ni saldos: el modelo no suma importes ni gestiona balances; esa logica debe implementarse con reglas deterministas en el POS.
- No asigna SKUs: la asignacion de codigos de producto corresponde al catalogo del comercio.
- Requiere el system prompt exacto de entrenamiento; su omision degrada gravemente los resultados.
- Riesgo de alucinacion en entidades ambiguas: aunque el modelo pregunta cuando detecta ambiguedad, puede omitir la confirmacion en casos limite.
- Cobertura limitada a un dominio y dos idiomas; no es un modelo generalista y su rendimiento fuera de transacciones POS sera pobre.
- Confirmacion humana recomendada: el tendero debe validar cada registro antes de contabilizarlo en el libro mayor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/waqas0288033/khata-qwen3-1.7b-pos-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio PEFT: https://github.com/huggingface/peft
- Qwen Hackathon Pakistan 2026: no disponible
