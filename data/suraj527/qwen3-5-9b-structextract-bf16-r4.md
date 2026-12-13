# Suraj527/Qwen3.5-9B-StructExtract-bf16-r4

## Resumen

Qwen3.5-9B-StructExtract-bf16-r4 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-9B, publicado por el usuario Suraj527, orientado especificamente a la extraccion de datos estructurados en formato JSON a partir de documentos. El modelo parte de la arquitectura Qwen3.5 en su variante de texto (el codificador de vision se ha omitido en esta exportacion) y aplica pesos LoRA fusionados entrenados mediante SFT sobre datos sinteticos etiquetados programaticamente para tareas de document-to-JSON.

Se trata de un modelo derivado de 8.953.803.264 parametros (aproximadamente 8,95 mil millones), almacenado integramente en bfloat16 (BF16) sin cuantizacion, con todos los tensores en safetensors. El repositorio ocupa 17,9 GB. La licencia es Apache-2.0, heredada del modelo base, y el template de chat incluido desactiva el modo de razonamiento (thinking) por defecto.

Su relevancia practica reside en que ofrece una via directa para tareas de extraccion estructurada con salida JSON constrenida mediante JSON-object mode, con decodificacion greedy (temperatura 0, top_k 1) y un presupuesto de salida por defecto de 768 tokens, configurable por peticion. Esta pensado para servir con vLLM y consumirse mediante el cliente estandar de OpenAI, lo que facilita su integracion en pipelines de procesamiento documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, variante de texto; codificador de vision omitido) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens (configuracion de servicio recomendada con `--max-model-len 65536`) |
| Tipos de cuantizacion | BF16 sin cuantizacion en el repositorio; no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 en su version de texto. La exportacion elimina el codificador de vision del modelo base, por lo que solo conserva los pesos del modelo de lenguaje, con 8.953.803.264 parametros. Todos los tensores estan en BF16, sin cuantizacion, y el repositorio pesa 17,9 GB.

El entrenamiento consistio en un SFT con LoRA sobre datos sinteticos de extraccion documento-a-JSON, etiquetados de forma programatica. Los pesos LoRA se han fusionado en los pesos del modelo de lenguaje, de modo que el artefacto distribuido es un modelo completo listo para inferencia. El template de chat incluido modifica el comportamiento por defecto del modelo base al desactivar el modo de razonamiento (thinking). Las opciones de generacion por defecto son temperatura 0 y top_k 1 (decodificacion greedy pensada para vLLM), con un presupuesto de salida por defecto de 768 tokens que la peticion puede sobrescribir. No se requiere un parser de razonamiento ni una sobrescritura del template.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada a JSON a partir de documentos.
- Salida JSON constrenida mediante JSON-object mode, lo que limita el formato de la respuesta a JSON valido.
- Conversacion multi-turno segun el template de chat incluido.
- Compatibilidad con endpoints tipo OpenAI (tag `endpoints_compatible`).
- Modo de razonamiento (thinking) disponible en el modelo base pero desactivado por defecto en este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no disponible (el codificador de vision se ha omitido en esta exportacion).

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de una factura y devuelve un JSON con campos como `invoice_id` y `total`, usando JSON-object mode para garantizar el formato y validacion posterior de los valores extraidos.
- Procesamiento de documentos administrativos en lote: servir el modelo con vLLM y procesar grandes volumenes de documentos con decodificacion greedy (temperatura 0) para obtener salidas deterministas y reproducibles.
- Normalizacion de datos hacia esquemas internos: dado un esquema JSON definido por el equipo, el modelo extrae y mapea los campos del documento al esquema, facilitando la ingesta en bases de datos o sistemas ERP.
- Pipelines de ingestion documental: integracion mediante el cliente OpenAI contra un servidor vLLM local, encadenando la extraccion JSON con validadores de esquema (por ejemplo, JSON Schema) antes de persistir los datos.
- Extraccion de entidades y campos clave en contratos o formularios: el modelo devuelve solo los hechos presentes en el documento, segun la instruccion de sistema recomendada por el autor.
- Prototipado rapido de tareas de structured output: al estar en BF16 sin cuantizacion y con soporte de vLLM, sirve para evaluar la calidad de extraccion antes de desplegar variantes optimizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,9 GB solo para los pesos (8,95 mil millones de parametros a 2 bytes por parametro), mas memoria para el KV cache y overhead del runtime.
- Con contexto de 65.536 tokens, el KV cache puede incrementar sustancialmente el consumo de VRAM; se recomienda dimensionar la GPU en funcion de la longitud de contexto efectiva y del numero de peticiones concurrentes.
- GPU recomendadas: A100 (40/80 GB) o H100 para servir con contexto largo y concurrencia; GPU consumer de 24 GB (por ejemplo, RTX 4090) pueden alojar los pesos en BF16 pero con margen limitado para KV cache y contexto extendido.
- Opciones de despliegue: vLLM es el runtime documentado por el autor (`vllm serve ... --max-model-len 65536`); no se documentan otras opciones como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-StructExtract-bf16-r4 | 8,95 mil millones | 65.536 tokens | Extraccion documento-a-JSON (LoRA fusionado, solo texto) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | no disponible en la informacion | no disponible en la informacion | Modelo generalista multimodal (incluye vision) | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Los valores extraidos pueden ser incorrectos aunque el JSON sea valido: el autor advierte explicitamente que los valores deben validarse para el uso previsto.
- El modo de razonamiento (thinking) esta desactivado por defecto en el template; si se necesita, requiere ajuste manual no documentado en esta ficha.
- El codificador de vision se ha omitido, por lo que el modelo no procesa imagenes; solo acepta texto.
- Los datos de entrenamiento son sinteticos y etiquetados programaticamente, lo que puede limitar la generalizacion a documentos reales con formatos o ruido no representados.
- No se documentan los idiomas soportados; el rendimiento en castellano u otros idiomas distintos del ingles no esta garantizado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el autor indica que la licencia se hereda del modelo base y que esta version modifica los pesos del modelo de lenguaje y el comportamiento por defecto del template.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/Qwen3.5-9B-StructExtract-bf16-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE
