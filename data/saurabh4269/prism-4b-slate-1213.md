# saurabh4269/Prism-4B-Slate-1213

## Resumen

Prism-4B-Slate-1213 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario saurabh4269 y publicado en Hugging Face. Se trata de un modelo de generación de texto orientado a la extracción de información estructurada: recibe un documento, una pregunta y un JSON Schema, y devuelve una respuesta en formato JSON. El modelo conserva la arquitectura transformer densa del Qwen3-4B original, con 4.022.468.096 parámetros totales y un límite de contexto nativo de 262.144 tokens.

El ajuste se realizó mediante LoRA con entrenamiento restringido a los tokens de completación (completion-only LoRA) sobre un conjunto de datos sintéticos generados programáticamente. La model card menciona varias tandas de entrenamiento (384 documentos, 1536 ejemplos y 256 ejemplos adicionales) con etiquetas de verificación igualmente sintéticas, sin uso de registros de competición ni de SOB. El resultado es un modelo especializado en tareas de extracción y resumen aritmético de listas de ítems, con una plantilla de chat modificada respecto al modelo base.

La relevancia de este modelo es acotada: se publica bajo licencia Apache 2.0, es compatible con vLLM y text-generation-inference, y está pensado para pipelines de extracción de datos donde la salida deba ser JSON validable. No obstante, su entrenamiento exclusivamente sintético y su escasa tracción (0 descargas, 1 like en el momento de la ficha) lo sitúan como un experimento de nicho más que como una alternativa consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (límite nativo preservado) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único archivo BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. El ajuste se realizó con LoRA sobre los tokens de completación, es decir, la pérdida se calcula únicamente sobre la respuesta generada y no sobre el prompt de entrada. El conjunto de entrenamiento es enteramente sintético: la model card cita 384 documentos generados programáticamente con sus correspondientes objetivos JSON, una segunda tanda de 1536 ejemplos o grupos y una tercera de 256 ejemplos o grupos. Todas las etiquetas de verificación son sintéticas y no se emplearon registros de competición ni de SOB.

Una innovación destacable es la plantilla de chat modificada (Jinja) que acompaña a los pesos fusionados. Según la model card, esta variante proporciona resúmenes aritméticos opcionales de listas de ítems, tramos de GST (impuesto sobre bienes y servicios) y saldos acumulados, calculados únicamente a partir del mensaje actual del usuario. Además, el modelo incorpora un mecanismo de visualización de aritmética de entrada que muestra importes enteros exactos de forma compacta sin modificar la respuesta generada. No se documentan fases de RLHF ni DPO, ni se especifica el número total de tokens de entrenamiento.

## Capacidades

- Extracción de información estructurada: recibe un documento, una pregunta y un JSON Schema, y devuelve JSON conforme al esquema.
- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Resumen aritmético de listas de ítems, tramos de GST y saldos acumulados, limitado al mensaje actual del usuario.
- Visualización de aritmética de entrada con importes enteros exactos, sin alterar la respuesta generada.
- Manejo de contextos largos de hasta 262.144 tokens.
- Compatibilidad declarada con vLLM y text-generation-inference.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de facturas y recibos: el modelo recibe el texto del documento, una pregunta sobre los campos deseados y un JSON Schema, y devuelve un objeto JSON con importes, fechas y conceptos. Es adecuado porque su entrenamiento se centró precisamente en esta tarea con objetivos JSON computados.
- Procesamiento de formularios administrativos: se puede enviar el texto de un formulario y un esquema con los campos obligatorios para obtener una representación estructurada lista para insertar en una base de datos, aprovechando el soporte de esquemas JSON.
- Resumen de listas de gastos con totales: la variante con plantilla revisada calcula sumas y saldos acumulados sobre listas de ítems del mensaje actual, útil para conciliaciones rápidas donde se requiere el total junto a los ítems.
- Enriquecimiento de documentos en pipelines ETL: al ser compatible con vLLM y text-generation-inference, puede desplegarse como servicio de extracción en un pipeline que procese lotes de documentos y valide la salida contra un esquema.
- Extracción sobre documentos largos: con 262.144 tokens de contexto, puede procesar contratos o informes extensos sin truncar, aunque la model card advierte que los contextos largos pueden superar los objetivos de latencia interactiva.
- Prototipado de asistentes de consulta documental: la plantilla de chat modificada permite integrar el modelo en un asistente que responde preguntas sobre un documento y devuelve la respuesta en JSON para su consumo programático.
- Verificación de cálculos numéricos en extracciones: la model card recomienda verificar las salidas numéricas y revisar el OCR y las correcciones finales, por lo que encaja en flujos donde la extracción se somete a una validación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8 GB solo para los pesos (4.022 millones de parámetros a 2 bytes por parámetro), más el espacio para el contexto KV; con 262.144 tokens de contexto la memoria de caché puede crecer de forma significativa.
- Cuantización: la información disponible no detalla tipos de cuantización soportados; los pesos se publican en un único archivo safetensors BF16.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un modelo de 4B en BF16 puede ejecutarse en GPU de consumo con al menos 12-16 GB de VRAM, aunque esta estimación no está confirmada por el autor.
- Cabe en GPU de consumo: probable en tarjetas con 16 GB o más en BF16, y en configuraciones menores si se cuantiza, aunque no hay datos oficiales al respecto.
- Opciones de despliegue: vLLM y text-generation-inference (declarados en los tags), además de transformers.
- Latencia y throughput: no disponible; la model card solo advierte que los contextos largos pueden superar los objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prism-4B-Slate-1213 | 4.022 M | 262.144 | Apache 2.0 | Hugging Face | Fine-tune de extracción JSON sobre Qwen3-4B-Instruct-2507 |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | 262.144 | Apache 2.0 | Hugging Face | Modelo base; capacidades generales de instrucción |
| Alternativas de extracción JSON de 3-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks del modelo ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: todos los ejemplos y etiquetas de verificación son generados programáticamente, lo que puede limitar la generalización a documentos reales con ruido, formatos variados o errores de OCR.
- Riesgo de alucinación en salidas numéricas: la propia model card recomienda verificar los resultados numéricos y revisar el OCR y las correcciones finales.
- Contexto largo con latencia elevada: aunque conserva los 262.144 tokens, la model card advierte que los contextos largos pueden superar los objetivos de latencia interactiva.
- Plantilla de chat modificada: requiere usar la plantilla Jinja específica del modelo; emplear la del modelo base puede degradar los resultados.
- Decodificación greedy recomendada: la model card indica usar decodificación greedy, lo que limita la variabilidad de las respuestas.
- Idiomas soportados no documentados: no se especifica qué lenguas cubre el ajuste, lo que supone un riesgo para despliegues multilingües.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base Qwen3-4B-Instruct-2507 conviene revisar las condiciones de dicho modelo.
- Tracción mínima: 0 descargas y 1 like en el momento de la ficha, sin validación externa conocida.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Slate-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
