# vennyvirtuoso/schemaalign-0.5b

## Resumen

schemaalign-0.5b es un ajuste fino mediante PEFT (LoRA) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado a una tarea muy concreta de ingeniería de datos: el mapeo determinista de columnas de origen (CSV o respuestas de API) a un esquema destino, con cast de tipos explícito, detección de campos obligatorios ausentes y columnas de origen no mapeadas, todo ello emitido como JSON válido conforme a RFC-8259. Lo desarrolla el usuario vennyvirtuoso y se publica bajo licencia Apache 2.0, lo que permite uso comercial y académico sin restricciones adicionales.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B, con aproximadamente 490 millones de parámetros en el checkpoint fusionado, y está pensado para despliegues de baja latencia en microservicios y entornos edge. La propuesta de valor no es la generación generalista, sino la especialización: según la model card, el ajuste pasa de un 0 % de exactitud de mapeo en el baseline zero-shot a un 100 % en el split de test retenido, con una tasa de parseo JSON válido también del 100 %.

Es relevante ahora porque muchas tuberías ETL siguen resolviendo el alineamiento de esquemas con reglas heurísticas frágiles o con llamadas a modelos grandes y caros. Un modelo pequeño, determinista en decodificación greedy y con salida estructurada estricta encaja mejor en ese nicho, siempre que se asuma su alcance limitado y se validen los resultados en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con PEFT/LoRA |
| Parametros totales | 490M (checkpoint fusionado, según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; el autor no la declara) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16/fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (la tarea es estructural, no lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT; repo de 1.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar, y se especializa mediante un adaptador LoRA (librería `peft`) entrenado sobre el corpus SchemaAlign, descrito en la model card como un conjunto de 10K pares multi-dominio de ETL y mapeo de esquemas de payload. El entrenamiento emplea precisión mixta (bfloat16/fp16) y el checkpoint publicado se presenta como fusionado con el modelo base, de ahí los 490M parámetros indicados.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO; tampoco se especifican innovaciones de decodificación (decodificación especulativa, atención lineal, etc.). La innovación efectiva es de planteamiento: formatear la tarea como transformación estructurada con contrato de salida fijo (claves `mappings`, `unmapped_sources`, `missing_required`) y forzar decodificación determinista (`do_sample=False`) para que la salida sea reproducible.

## Capacidades

- Mapeo de columnas de origen a campos de un esquema destino, con indicación del cast de tipo aplicado.
- Detección de columnas de origen no mapeadas (`unmapped_sources`).
- Detección de campos obligatorios ausentes en el origen (`missing_required`).
- Emisión de JSON estricto conforme a RFC-8259, sin preámbulo conversacional ni vallas de Markdown, según la model card.
- Formato conversacional con plantilla de chat (roles system/user) heredado de Qwen2.5-Instruct.
- Ejecución determinista en decodificación greedy, adecuada para pipelines reproducibles.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible como característica declarada; el modelo opera sobre identificadores y esquemas, no sobre lenguaje natural libre.

## Casos de uso

- Ingesta ETL automatizada: dado un lote de columnas de un CSV o de una respuesta de API y un esquema destino, el modelo devuelve el mapeo con casts, lo que permite generar automáticamente la configuración de un conector sin escribir reglas a mano para cada fuente.
- Validación previa a la carga: antes de insertar datos en un almacén, el modelo señala campos obligatorios ausentes y columnas huérfanas, de modo que el pipeline puede rechazar o cuarentenar el payload en lugar de fallar a mitad de la carga.
- Microservicio de normalización de esquemas: al ser un modelo de 0,5B con latencia declarada de 545,95 ms por payload en la evaluación del autor, puede desplegarse como servicio dedicado en CPU o GPU pequeña y atender peticiones de normalización bajo demanda.
- Migración de esquemas heredados: para pasar de un modelo de datos antiguo a uno nuevo, el modelo propone el alineamiento campo a campo y deja explícitas las columnas que requieren decisión humana, acelerando la revisión manual.
- Generación de contratos de datos: la salida JSON estructurada puede alimentar directamente un validador (JSON Schema, Pydantic) que verifique los payloads en tiempo de ejecución, cerrando el ciclo entre mapeo y validación.
- Despliegue en edge o entornos con recursos limitados: al caber en una GPU de consumo y en el repo de 1 GB, encaja en gateways de datos on-premise o dispositivos donde no es viable llamar a un modelo grande.
- Enriquecimiento de documentación técnica: el mapeo generado sirve como base para documentar automáticamente la correspondencia entre fuentes y el esquema canónico de la organización.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre el split de test retenido y con evaluación group-disjoint:

| Metrica | Valor |
|---|---|
| Exact schema mapping accuracy (fine-tuned) | 100,00 % |
| Zero-shot baseline mapping accuracy | 0,00 % |
| Ganancia de accuracy de mapeo | +100,00 % |
| Missing required field accuracy | 100,00 % |
| Zero-shot baseline missing field accuracy | 65,00 % |
| Valid JSON parse rate (fine-tuned) | 100,00 % |
| Latencia de alineamiento por payload | 545,95 ms/payload |
| Parametros del modelo | 490M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Conviene tratar las cifras del 100 % con cautela: proceden de una única evaluación del autor sobre su propio corpus y no de un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint (0,5B en bfloat16, alrededor de 1 GB de pesos) cabría en GPUs de 4-8 GB, pero es una estimación, no un dato del autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) o incluso CPU para lotes pequeños.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` con `peft` y `accelerate` (flujo documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: el autor reporta 545,95 ms por payload en su evaluación; no se publica throughput agregado ni condiciones exactas de medida (hardware, batch, cuantización).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schemaalign-0.5b | 490M | no disponible | Mapeo ETL y esquemas | Apache 2.0 | Hugging Face (repo propio) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (según su model card pública) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (según su model card pública) | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparación directa con alternativas especializadas en mapeo de esquemas no está disponible: no se conocen en la información proporcionada otros modelos publicados con esta misma tarea. Frente a su modelo base, la diferencia medible es la exactitud en la tarea concreta (100 % frente a 0 % en mapeo, según el autor), a costa de perder generalidad.

## Limitaciones y advertencias

- Las métricas del 100 % provienen de la evaluación del propio autor sobre su corpus SchemaAlign; no hay validación independiente y el riesgo de sobreajuste al formato del dataset es alto.
- El modelo está especializado en una única tarea: fuera del mapeo de esquemas su utilidad es muy limitada y no debe emplearse como asistente general.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-Instruct puede heredar sesgos del corpus original, aunque la tarea estructural los hace menos probables en la salida.
- Riesgo de alucinación estructural: puede inventar campos destino o casts plausibles que no estén en el esquema; se recomienda validar siempre la salida contra el JSON Schema destino antes de aplicarla.
- No se especifican la longitud de contexto efectiva ni el comportamiento con esquemas muy largos; los payloads grandes pueden truncarse o degradar la calidad.
- Idiomas soportados no declarados; el uso previsto es con identificadores técnicos, no con texto libre multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución y verificar las condiciones del modelo base Qwen2.5.
- El repo pesa 1.0 GB y el checkpoint se presenta como fusionado; verificar si los adaptadores LoRA originales están incluidos antes de planificar el despliegue.
- La latencia reportada (545,95 ms/payload) contradice la afirmación de "sub-25 ms" del encabezado de la model card; tomar la cifra medida como referencia y medir en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/schemaalign-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset referenciado: https://huggingface.co/datasets/SchemaAlign
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
