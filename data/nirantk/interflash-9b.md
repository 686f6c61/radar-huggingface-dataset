# nirantk/interflash-9B

## Resumen

Interflash 9B es un modelo de extraccion de informacion estructurada derivado de Qwen3.5-9B mediante un adaptador LoRA (rango 64) fusionado en los pesos. Su tarea es concreta: recibe un documento de texto (hilos de correo, facturas, extractos bancarios, transcripciones de llamadas o reuniones, texto OCR), una pregunta y un esquema JSON, y devuelve un unico objeto JSON que sigue ese esquema, incluyendo campos calculados como totales, recuentos, porcentajes, diferencias y saldos acumulados.

La particularidad del modelo es que no calcula la aritmetica en los pesos: escribe los campos calculados como expresiones aritmeticas que un runtime incluido evalua de forma exacta. Por eso el autor advierte que `vllm serve` por si solo no reproduce el comportamiento: aproximadamente un tercio de las respuestas con campos calculados dejan de ser JSON valido sin el pipeline de `interflash_runtime/`. El modelo se distribuye en FP8 por bloques (e4m3, bloques de 128 x 128), conserva la cabeza de prediccion multi-token del modelo base para decodificacion especulativa y elimina la torre de vision.

Con 9.197.093.888 parametros y una ventana de contexto de 262.144 tokens, el modelo esta pensado para documentos largos con tablas y revisiones. La licencia Apache 2.0 y el formato de pesos safetensors facilitan su integracion, aunque el uso realista exige desplegar el servidor incluido en lugar de servir los pesos directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B) con cabeza de prediccion multi-token para decodificacion especulativa; torre de vision eliminada |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 por bloques (e4m3, bloques de 128 x 128); embeddings, normas y cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9,2 B de parametros. El ajuste se realizo con un adaptador LoRA de rango 64 aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje, posteriormente fusionado en los pesos. Los pesos publicados son solo de texto: se ha eliminado la torre de vision del modelo base. La cuantizacion es FP8 por bloques (e4m3, 128 x 128), manteniendo embeddings, normas y cabeza de salida en BF16. Se conserva la cabeza de prediccion multi-token del modelo base, que el runtime usa para decodificacion especulativa (desactivable con `--no-speculative-decoding`).

El entrenamiento esta orientado a una unica tarea: extraccion de campos y calculo de cifras a partir de un esquema JSON. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica central no esta en los pesos sino en el pipeline: el modelo escribe los campos calculados como expresiones aritmeticas que el runtime evalua, de modo que la aritmetica es exacta; ademas, cada peticion pasa por una fase de scratchpad (notas de trabajo que el runtime elimina antes de responder) y, cuando el documento contiene tablas, saldos acumulados o hilos de revision, por una segunda pasada que transcribe las filas y genera un programa por campo calculado que el runtime ejecuta y verifica.

## Capacidades

- Extraccion de informacion estructurada: convierte documentos de texto en objetos JSON que cumplen un esquema dado.
- Calculo de campos derivados: totales, recuentos, porcentajes, diferencias y saldos acumulados, con aritmetica exacta evaluada por el runtime.
- Procesamiento de documentos largos: ventana de 262.144 tokens para hilos de correo, extractos, transcripciones y texto OCR extensos.
- Manejo de tablas y saldos acumulados mediante la segunda pasada de transcripcion y ejecucion de programas.
- Soporte del formato OpenAI chat-completions, incluyendo `response_format` con `json_schema` y `json_object`, y `chat_template_kwargs`.
- Modo thinking siempre desactivado; el modelo no expone etiquetas think al usuario.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token heredada del modelo base.
- Respuesta estricta: `choices[0].message.content` contiene el objeto JSON sin texto adicional.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y razonamiento multi-paso general: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de una factura y un esquema con proveedor, lineas y total, y devuelve el JSON con los importes calculados de forma exacta por el runtime; adecuado por su manejo de tablas y sumas.
- Procesamiento de extractos bancarios: con la segunda pasada sobre tablas, transcribe las filas y calcula saldos acumulados, lo que permite generar movimientos normalizados a partir de texto OCR o PDF convertido a texto.
- Triaje de hilos de correo: dado un hilo largo (hasta 262.144 tokens), extrae campos como remitente, fecha, importe solicitado y estado segun un esquema, util para automatizar la clasificacion de solicitudes.
- Analisis de transcripciones de llamadas o reuniones: extrae acuerdos, responsables, fechas y cifras mencionadas, con calculo de totales cuando la conversacion incluye importes.
- Enriquecimiento de documentos OCR: convierte texto OCR ruidoso en registros estructurados validados contra un esquema, integrable en pipelines de digitalizacion.
- Generacion de JSON para pipelines downstream: al garantizar salida JSON valida a traves del runtime, encaja en procesos ETL o de ingestion que consumen datos estructurados sin postprocesado adicional.
- Verificacion de consistencia de cifras: el runtime comprueba saldos acumulados y toma el valor del programa para los campos calculados, lo que reduce errores aritmeticos en informes financieros.

## Benchmarks y rendimiento

Datos de precision publicados por el autor (System One `evaluate.py`, precision de valores, campos de resumen en texto libre eliminados, mensajes del harness de los organizadores, temperatura 0, thinking off, a traves de `server.py` en una H100 80 GB):

| Conjunto de evaluacion | Registros | Precision de valores |
|---|---|---|
| Validacion ajustada a la practica | 100 | 0,803 |
| Conjunto de practica | 130 | 0,663 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan aproximadamente 12 GB; el resto de la memoria se destina a cache para la ventana completa de 262.144 tokens.
- GPU probada: H100 80 GB (unica GPU CUDA, Linux, Python 3.11 o superior).
- GPU consumer: no disponible en la informacion proporcionada; con 12 GB de pesos en FP8, una GPU de 16 GB o mas podria alojar los pesos, pero el contexto completo y el pipeline no estan validados en ese hardware.
- Despliegue: `server.py` (vLLM 0.34 en localhost:8001 mas el pipeline en el puerto 8000), con endpoints `POST /v1/chat/completions`, `GET /v1/models` y `GET /health`; opciones `--max-model-len`, `--gpu-memory-utilization` (0,90), `--no-speculative-decoding` y `--diagnostics-log`.
- Arranque: aproximadamente 6 minutos en H100 por la preparacion de kernels FP8; el servidor acepta peticiones cuando `/health` responde.
- Latencia y throughput: no disponibles; el log de diagnosticos registra las pasadas y sus tiempos por peticion.
- Autenticacion opcional mediante la variable de entorno `INTERFLASH_API_KEY`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Interflash 9B | 9,2 B | 262.144 | Extraccion JSON con aritmetica exacta via runtime | Apache 2.0 | Hugging Face, requiere codigo incluido |
| Qwen3.5-9B (base) | 9,2 B | no disponible | Generacion de texto general | no disponible | Hugging Face |
| Modelos de extraccion estructurada de proposito general | no disponible | no disponible | Salida JSON guiada por esquema | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no funciona correctamente servido solo con `vllm serve`: sin el runtime, aproximadamente un tercio de las respuestas con campos calculados no son JSON valido.
- La aritmetica exacta depende de la evaluacion de expresiones y programas por parte del runtime; los pesos por si solos no garantizan exactitud numerica.
- Thinking siempre desactivado; no admite razonamiento extendido ni modos de pensamiento.
- Sin torre de vision: no procesa imagenes, solo texto (incluido texto OCR).
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta verificado.
- Precision medida de 0,803 en validacion ajustada y 0,663 en el conjunto de practica: hay margen de error relevante en produccion, especialmente en documentos alejados de la distribucion de entrenamiento.
- Riesgo de alucinacion en campos no presentes en el documento; el esquema obliga a rellenar campos, pero no garantiza que el valor exista en el texto.
- Requiere Python 3.11 o superior, Linux y una GPU CUDA; el arranque tarda unos 6 minutos por la preparacion de kernels FP8.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirantk/interflash-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
