# smcs/s1x-r5-fp8

## Resumen

s1x-r5-fp8 es un modelo de extraccion estructurada de texto desarrollado por smcs, construido a partir del modelo base Qwen/Qwen3.5-9B. El autor ha eliminado la torre de vision y los pesos MTP (multi-token prediction) del modelo original, dejando un modelo estrictamente de texto con 8.953.803.264 parametros y arquitectura `Qwen3_5ForCausalLM`. Su proposito concreto es la extraccion estructurada, es decir, obtener datos organizados (campos, entidades, JSON) a partir de texto no estructurado.

La publicacion es relevante por dos motivos. Primero, los pesos estan cuantizados en FP8 por bloques (e4m3, bloques de 128x128, activaciones dinamicas), lo que reduce el peso del repositorio a 11 GB y permite cargar el modelo con `vllm serve` sin flags adicionales. Segundo, la plantilla de chat mantiene el modo de razonamiento desactivado salvo que la peticion active `enable_thinking: true`, y la configuracion de generacion fija temperatura 0 y un maximo de 2.048 tokens nuevos, valores coherentes con una tarea determinista de extraccion.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints, lo que facilita su despliegue detras de una API compatible con OpenAI. No se han publicado datos sobre idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`), sin torre de vision ni pesos MTP |
| Parametros totales | 8.953.803.264 (8,954B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques (e4m3, bloques 128x128, activaciones dinamicas); pesos originales en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `quantization_config` en `config.json`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only derivada de Qwen3.5-9B, identificada en `config.json` como `Qwen3_5ForCausalLM`. El autor ha recortado dos componentes del modelo base: la torre de vision y los pesos de multi-token prediction (MTP). El resultado es un modelo de 8.954B parametros estrictamente de texto, lo que reduce el consumo de memoria frente al modelo original y simplifica el despliegue en tareas de extraccion.

La innovacion tecnica principal es la cuantizacion FP8 por bloques: los pesos se almacenan en formato e4m3 con granularidad de bloque 128x128 y activaciones dinamicas. Esta configuracion queda registrada en `quantization_config` dentro de `config.json`, de modo que vLLM la detecta y la carga sin necesidad de flags adicionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; el autor solo documenta el ajuste de la plantilla de chat y de `generation_config.json` (temperatura 0, maximo de 2.048 tokens nuevos, razonamiento desactivado por defecto).

## Capacidades

- Generacion de texto y extraccion estructurada de informacion a partir de texto no estructurado.
- Salida determinista por defecto: temperatura 0 y limite de 2.048 tokens nuevos en `generation_config.json`.
- Modo de razonamiento opcional: la plantilla de chat mantiene el razonamiento desactivado salvo que la peticion incluya `enable_thinking: true` (etiquetas think).
- Servicio mediante API de chat-completions compatible con OpenAI a traves de vLLM.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes y vision: no documentados en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas y recibos: el modelo recibe el texto de un documento y devuelve un JSON con importes, fechas y emisores; la temperatura 0 y el limite de 2.048 tokens encajan con salidas cortas y deterministas.
- Procesamiento de correos de soporte: convertir el cuerpo de un correo en una estructura con categoria, prioridad y datos del cliente, integrable en un pipeline que llame al endpoint compatible con OpenAI.
- Normalizacion de datos de formularios: transformar texto libre introducido por usuarios en campos tipados antes de insertarlos en una base de datos.
- Extraccion de entidades en documentos legales: identificar partes, fechas y clausulas a partir de contratos en texto plano, con el modo de razonamiento activable cuando la ambiguedad lo requiera.
- Enriquecimiento de registros en ETL: llamar al modelo desde un job batch para poblar columnas estructuradas a partir de descripciones textuales.
- Clasificacion y etiquetado con esquema fijo: generar etiquetas controladas para articulos o tickets, aprovechando la decodificacion a temperatura 0 para reducir variabilidad.
- Servicio interno de extraccion: desplegar `vllm serve smcs/s1x-r5-fp8` y exponer la API de chat-completions a otras aplicaciones internas sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11 GB en FP8; se recomienda al menos 12-16 GB de VRAM para pesos y cache KV en funcion de la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con vLLM; RTX 4090 (24 GB) como opcion de una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080, A4000 de 16 GB), siempre que la longitud de contexto sea moderada.
- Opciones de despliegue: `vllm serve smcs/s1x-r5-fp8` (carga directa del FP8 sin flags extra); el formato safetensors permite otros runners compatibles con transformers, aunque la cuantizacion FP8 esta pensada para vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1x-r5-fp8 | 8,954B | no disponible | FP8 por bloques | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | pesos originales | no disponible | Hugging Face |
| Alternativas de extraccion estructurada de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base Qwen3.5-9B, del que s1x-r5-fp8 se diferencia por la eliminacion de vision y MTP y por la cuantizacion FP8. No se dispone de datos de rendimiento para comparar con otras alternativas.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision fue eliminada, por lo que no procesa imagenes.
- Sin datos publicados sobre idiomas soportados; no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento del modelo base.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de su calidad en extraccion estructurada frente al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; en extraccion estructurada conviene validar el esquema de salida y aplicar comprobaciones posteriores.
- La cuantizacion FP8 puede introducir pequenas perdidas de precision frente a los pesos originales del modelo base.
- El modo de razonamiento permanece desactivado por defecto; las tareas que lo requieran deben activar `enable_thinking: true` explicitamente.
- El limite por defecto de 2.048 tokens nuevos puede truncar salidas largas si no se ajusta en la peticion.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y verificar las condiciones del modelo base Qwen3.5-9B.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion de la comunidad ni informes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/smcs/s1x-r5-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
