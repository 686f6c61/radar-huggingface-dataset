# onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF

## Resumen

Inkling-2-Mini-Gyro-Abliterated-GGUF es una redistribución en formato GGUF de las variantes Gyro-S y Gyro-M del modelo agentionai/Inkling-2-Mini-Gyro-GGUF, publicada por el usuario onemunanoyo. Se trata de un modelo de generación de texto de arquitectura MoE (mezcla de expertos) con aproximadamente 26.070 millones de parámetros totales, según los metadatos del Hub, al que se le ha aplicado una edición de "abliteración equilibrada" (Balanced abliteration) que modifica un subconjunto de tensores de pesos para reducir los rechazos del modelo ante ciertas peticiones.

La relevancia de esta ficha radica en que permite desplegar localmente una variante modificada de un modelo MoE de tamaño medio-grande en hardware de consumo, gracias a los ficheros GGUF de 7,73 GB (Gyro-S) y 8,44 GB (Gyro-M). Sin embargo, la información publicada es escasa: la model card no detalla la arquitectura interna, la longitud de contexto, los idiomas soportados ni el alcance exacto de los tensores editados, y no incluye tablas de benchmarks en el material disponible.

El modelo se publica bajo licencia Apache-2.0 y su modelo base es agentionai/Inkling-2-Mini-Gyro-GGUF. Requiere un runtime con soporte específico para Inkling-2-Mini Gyro, documentado en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes Gyro-S y Gyro-M; cuantización exacta no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo sigue una arquitectura MoE (mezcla de expertos), con 26.070.385.152 parámetros totales según los metadatos del Hub. No se han publicado en el material proporcionado detalles sobre el número de parámetros activos, el número de expertos, la dimensionalidad de las capas, el mecanismo de atención ni la longitud de contexto. El modelo base declarado es agentionai/Inkling-2-Mini-Gyro-GGUF, y esta versión es una cuantización GGUF de ese modelo base (relación `base_model_relation: quantized`).

La modificación principal respecto al modelo base es la transferencia de una edición de "abliteración equilibrada" (Balanced abliteration) procedente de onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF, referenciada contra unsloth/Inkling-2-Mini-GGUF. La model card indica que los tensores editados, sus capas y su peso no fueron registrados ("Not recorded"), y que los GGUFs de destino conservan los tipos de cuantización, escalas y bytes fuera del alcance de la edición de los modelos Gyro originales. No consta información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Variante "abliterada" orientada a reducir rechazos en conversaciones.
- Capacidad de ejecución local mediante formatos GGUF.
- No se dispone de información sobre capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes, modo de pensamiento (etiquetas think) o multilingüismo.

## Casos de uso

- Generación de texto conversacional local: el modelo puede servir para prototipos de chatbots en máquinas de consumo, ya que los ficheros GGUF de 7,73 GB y 8,44 GB permiten su carga en GPUs con 8-12 GB de VRAM mediante runtimes compatibles.
- Investigación sobre alineación y abliteración: la variante editada permite comparar el comportamiento de un modelo MoE antes y después de la edición de abliteración equilibrada, usando los GGUFs de onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF como referencia.
- Evaluación de cuantizaciones GGUF: los dos ficheros (Gyro-S y Gyro-M) con checksums SHA-256 publicados permiten reproducir pruebas de calidad frente al modelo base agentionai/Inkling-2-Mini-Gyro-GGUF.
- Integración en endpoints de inferencia: la etiqueta `endpoints_compatible` sugiere su uso en servicios gestionados compatibles con GGUF, aunque se requiere un runtime con soporte para Inkling-2-Mini Gyro.
- Experimentación con decodificación especulativa: la model card del modelo base menciona un "MTP drafter" opcional, lo que permite probar técnicas de decodificación especulativa con esta variante.
- Investigación sobre seguridad y sesgos: al tratarse de un modelo abliterado, puede emplearse para estudiar cómo la edición de tensores afecta a la tasa de rechazos y a la calidad de las respuestas en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un fichero EVALUATION.md con tablas de evaluación, pero los datos no están incluidos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros GGUF pesan 7,73 GB (Gyro-S) y 8,44 GB (Gyro-M); la model card advierte explícitamente de que estos tamaños no equivalen a requisitos de RAM o VRAM. Se estima que la inferencia requiere al menos el tamaño del fichero en memoria, más la caché KV, cuyo tamaño depende de una longitud de contexto no disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: por tamaño de fichero, los GGUFs de ~8 GB son compatibles con GPUs de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque la model card no confirma requisitos concretos y el tamaño del modelo completo (26.070 millones de parámetros) podría requerir offloading parcial.
- Opciones de despliegue: se requiere un runtime con soporte para Inkling-2-Mini Gyro, documentado en la model card del modelo base (agentionai/Inkling-2-Mini-Gyro-GGUF). No se han confirmado en el material proporcionado compatibilidades con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Gyro-Abliterated-GGUF (este modelo) | 26.070.385.152 | no disponible | no disponible | Apache-2.0 | GGUF (Gyro-S y Gyro-M) |
| agentionai/Inkling-2-Mini-Gyro-GGUF (modelo base) | no disponible | no disponible | no disponible | no disponible en la información | GGUF |
| onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF | no disponible | no disponible | no disponible | no disponible en la información | GGUF |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | no disponible en la información | GGUF |

No se dispone de datos de parámetros, contexto, rendimiento o licencia del resto de variantes en la información proporcionada, por lo que la comparativa queda limitada al ámbito de la familia Inkling-2-Mini.

## Limitaciones y advertencias

- La model card no registra los tensores editados por la abliteración ("Not recorded"), por lo que no es posible auditar qué capas o pesos han sido modificados ni el alcance real de la edición.
- Los cortes de seguridad habituales han podido verse afectados por la abliteración; se recomienda evaluar el modelo antes de usarlo en producción.
- Riesgo de alucinación: no se han publicado datos de evaluación que permitan estimarlo.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar el comportamiento en textos largos ni en español.
- Requiere un runtime específico con soporte para Inkling-2-Mini Gyro; no se ha confirmado el soporte en herramientas estándar como llama.cpp u Ollama.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero exige conservar los avisos de copyright; no se detallan restricciones adicionales del modelo base.
- Los tamaños de fichero (7,73 GB y 8,44 GB) no equivalen a requisitos de RAM o VRAM; la memorización real depende de la longitud de contexto y del runtime.
- La model card menciona un MTP drafter opcional del modelo base, pero no especifica su disponibilidad para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF
- Fichero Gyro-M: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF/blob/main/Inkling-2-Mini-Gyro-M-Abliterated.gguf
- Fichero Gyro-S: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF/blob/main/Inkling-2-Mini-Gyro-S-Abliterated.gguf
- Modelo base: https://huggingface.co/agentionai/Inkling-2-Mini-Gyro-GGUF
- Modelo base (setup): https://huggingface.co/agentionai/Inkling-2-Mini-Gyro-GGUF#get-started
- Fuente de la edición: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF
- Referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Ko-fi del autor: https://ko-fi.com/onemunanoyo
