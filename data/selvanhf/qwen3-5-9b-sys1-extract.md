# selvanhf/qwen3.5-9b-sys1-extract

## Resumen

`selvanhf/qwen3.5-9b-sys1-extract` es un fine-tune LoRA sobre `Qwen/Qwen3.5-9B` desarrollado por el usuario selvanhf para la Interfaze *System One Extraction Challenge* (Bengaluru, 13 de diciembre de 2026). El modelo resuelve un problema muy concreto: dado un contexto textual desordenado (hilos de correo, texto OCR de facturas y extractos, o transcripciones de llamadas con etiquetas de hablante), devolver un unico objeto JSON que cumple estrictamente un JSON Schema proporcionado por el usuario.

La propuesta es interesting porque combina dos cosas: salida estructurada garantizada (100% de tasa de paso de esquema en el conjunto de practica publico frente al 96,2% del modelo base) y respuestas mas cortas (150 tokens de salida por respuesta frente a 219 del base), lo que reduce coste y latencia en pipelines de extraccion. Muchos campos no se copian literalmente del contexto, sino que se calculan (totales, recuentos, diferencias de fechas, "elemento mayor").

El modelo se apoya en la arquitectura vision-lenguaje de Qwen3.5, aunque el fine-tune solo entreno la parte de lenguaje sobre texto. El repo ocupa 38,6 GB y se distribuye en safetensors, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5); el fine-tune solo entrena la parte de lenguaje sobre texto |
| Parametros totales | No disponible (el model card no publica el desglose; el nombre indica 9B, sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (`max_model_len` recomendado en vLLM) |
| Tipos de cuantizacion | No disponible (el model card solo documenta bf16) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, una arquitectura vision-lenguaje que se carga con `AutoModelForImageTextToText`. El fine-tune se realizo con LoRA usando Unsloth, y segun el autor solo entreno la parte de lenguaje sobre entradas de texto, por lo que las capacidades visuales del modelo base no se han reforzado ni evaluado en esta variante. El repo resultante ocupa 38,6 GB, coherente con pesos en bf16 del modelo base mas el adaptador.

El entrenamiento se hizo en un solo dia para el reto de Interfaze, sobre los datasets `interfaze-ai/sob` e `interfaze-ai/system-one-extraction`. El prompt de sistema es fijo y forma parte del contrato de entrenamiento: instruye a responder solo con JSON valido, sin markdown ni texto adicional, siguiendo el esquema exacto y devolviendo `null` cuando el dato no aparece en el contexto. La decodificacion debe hacerse con el modo de pensamiento desactivado (`enable_thinking=False`). No se documentan detalles de RLHF, DPO ni composicion exacta del dataset.

## Capacidades

- Extraccion de informacion estructurada: genera un unico objeto JSON que cumple un JSON Schema arbitrario proporcionado en el prompt.
- Procesamiento de tres tipos de entrada textual: hilos de correo (pedidos, presupuestos, cancelaciones, reservas), documentos OCR (facturas, extractos bancarios y de tarjeta, recibos, nominas) y transcripciones de llamadas con etiquetas de hablante (soporte, ventas, reuniones).
- Calculo de campos derivados: totales, recuentos, diferencias de fechas y campos del tipo "elemento mayor", no solo copia literal del contexto.
- Salida estricta sin explicaciones, sin markdown y sin texto fuera del JSON.
- Manejo de campos ausentes devolviendo `null` en lugar de inventar valores.
- Modo de pensamiento desactivable; el modelo se entreno con las etiquetas think desactivadas.
- Capacidades multilingues: solo ingles declarado.
- Vision: la arquitectura base la soporta, pero esta variante no fue entrenada ni evaluada para imagen.

## Casos de uso

- Extraccion de campos de facturas en un pipeline contable: se pasa el texto OCR de la factura y un esquema con numero de factura, total y numero de lineas; el modelo devuelve JSON valido al 100% en el conjunto de practica, listo para insertar en base de datos sin post-procesado.
- Procesamiento de extractos bancarios y de tarjeta: el modelo calcula totales y recuentos sobre el texto OCR, lo que permite conciliacion automatica de movimientos sin escribir reglas ad hoc.
- Analisis de hilos de correo comerciales: extraccion de pedidos, presupuestos y cancelaciones con campos como fecha, importe y referencia, usando la ventana de 32.768 tokens para hilos largos con multiples mensajes citados.
- Mineria de transcripciones de llamadas de soporte: a partir de transcripciones con hablantes etiquetados, extraer motivo de la llamada, producto afectado y resultado, con salida conforme a esquema para analitica de calidad.
- Extraccion en llamadas de ventas y reuniones: campos como presupuesto mencionado, siguiente paso y fecha de seguimiento, calculados o normalizados por el modelo.
- Servicio de extraccion como API interna: desplegado con vLLM en modo servidor OpenAI-compatible, cualquier equipo puede enviar contexto, pregunta y esquema y recibir JSON; las respuestas cortas (150 tokens de media) reducen coste y latencia frente al base.
- Normalizacion de datos para ETL: el modelo actua como paso de limpieza que convierte texto libre en registros tipados segun un esquema versionado, con `null` explicito cuando falta el dato.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de practica publico (130 filas) con el scorer SOB, a `max_model_len` 32.768:

| Modelo | Precision de valor | Texto | Documentos | Llamadas | JSON que pasa el esquema | Tokens de salida por respuesta |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (base, pensamiento desactivado) | 55,6% | 73,3% | 54,4% | 40,6% | 96,2% | 219 |
| Este modelo | 78,8%* | 88,1% | 73,1% | 82,5% | 100% | 150 |

\* El modelo se entreno sobre estas filas de practica, por lo que la precision de valor es optimista. El autor senala que las ganancias mas fiables son la tasa de paso de esquema y la reduccion de longitud de salida (una respuesta que falla el esquema puntua 0, y respuestas mas cortas son mas rapidas).

La precision de valor es coincidencia exacta en cada valor hoja; una respuesta que no es JSON valido o que falla el esquema puntua 0.

## Requisitos de hardware

- VRAM estimada: el autor indica que vLLM sirve un endpoint OpenAI-compatible en cualquier GPU con unos 24 GB o mas en bf16; documentos largos requieren mas memoria.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 24 GB encajan A10G, L4, RTX 3090/4090 y superiores (A100, H100) para mayor throughput.
- GPU de consumo: cabe en tarjetas de 24 GB en bf16; no se documentan cuantizaciones para GPUs menores.
- Despliegue: vLLM es la ruta recomendada y probada, con `vllm>=0.17.0` obligatorio porque versiones anteriores no soportan Qwen3.5. Tambien funciona con Transformers (`AutoModelForImageTextToText`, `torch_dtype=torch.bfloat16`, `device_map="auto"`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato indirecto es la reduccion de tokens de salida de 219 a 150 por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de valor (SOB) | JSON valido | Licencia |
|---|---|---|---|---|---|
| Este modelo (`qwen3.5-9b-sys1-extract`) | 9B (segun nombre, sin verificar) | 32.768 | 78,8% (optimista) | 100% | Apache 2.0 |
| Qwen3.5-9B base (pensamiento desactivado) | 9B (segun nombre, sin verificar) | 32.768 | 55,6% | 96,2% | Apache 2.0 |
| Otros modelos de extraccion estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con otros modelos de extraccion JSON en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entreno sobre las 130 filas del conjunto de practica publico, por lo que la precision de valor de 78,8% es optimista; no hay evaluacion en un conjunto de test independiente.
- El prompt de sistema es fijo y forma parte del entrenamiento: desviarse de el o activar el modo de pensamiento puede degradar la calidad de la salida.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado.
- Solo texto: aunque la arquitectura base es vision-lenguaje, esta variante no se entreno ni evaluo para entradas de imagen.
- Riesgo de alucinacion en campos derivados: el modelo calcula totales, recuentos y diferencias de fechas, y un error de calculo es indistinguible de un acierto en la salida.
- Sin cuantizaciones documentadas: el despliegue en GPUs de menos de 24 GB no esta soportado de forma probada.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias del autor; el modelo se creo en un dia para un reto, sin ciclo de evaluacion extenso.
- Advertencia de vLLM: versiones anteriores a 0.17.0 no soportan Qwen3.5 y fallaran al cargar el modelo.
- El aviso de que la respuesta debe ser JSON estricto implica que el post-procesado debe tolerar fallos de parseo en produccion, aunque la tasa observada sea del 100%.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selvanhf/qwen3.5-9b-sys1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Scorer SOB: https://github.com/InterfazeAI/sob
- Dataset `interfaze-ai/sob`: https://huggingface.co/datasets/interfaze-ai/sob
- Dataset `interfaze-ai/system-one-extraction`: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
