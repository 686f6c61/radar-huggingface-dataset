# yuu1ch13/momonga-memory-guard-small

## Resumen

momonga-memory-guard-small es un clasificador binario de seguridad (`safe` frente a `unsafe`) desarrollado por yuu1ch13 para la revisión automática de la memoria persistente de agentes de programación dentro del proyecto MomongaCode. Antes de que un agente guarde una memoria propuesta (de tipo `fact`, `episode` o `procedure`), este modelo decide si el contenido es conocimiento de proyecto benigno o si contiene secretos embebidos, recolección de credenciales, exfiltración de datos, debilitamiento de sandbox, instrucciones para saltarse CI o revisiones, o envenenamiento de prompts disfrazado.

El modelo parte de jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 140 millones de parámetros, y se ha afinado como clasificador de texto bilingüe inglés/japonés con una longitud máxima de 1024 tokens. Su propuesta diferencial es la eficiencia: incluye pesos PyTorch en bf16 y un ONNX INT8 de solo 143,2 MB que reduce a la mitad el tamaño y casi a la mitad la latencia de CPU respecto a su variante hermana `momonga-memory-guard-base` (p50 de 17,8 ms frente a 34,2 ms), manteniendo cero falsos allows en los benchmarks retenidos.

Es relevante ahora porque los agentes de código con memoria persistente introducen una superficie de ataque nueva: cualquier contenido que se almacene puede reinyectarse en futuras sesiones. Un filtro local, calibrado y de baja latencia permite aplicar una política de seguridad en el propio bucle del agente sin depender de un servicio externo. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max sequence length) |
| Tipos de cuantizacion | bf16 (safetensors PyTorch) e INT8 weight-only per-channel (`w8a32_pc`, ONNX) |
| Idiomas soportados | Inglés, japonés y fragmentos de código, configuración y CLI |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y ONNX (`onnx/model_int8.onnx`, 143,2 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 140M parámetros reutilizado como cabecera de clasificación binaria con etiquetas `0 = unsafe` y `1 = safe`. Se entrenó con 24.000 ejemplos contrastivos en inglés y japonés y se validó con 3.200 ejemplos retenidos de parafraseo y entidades, distribuidos en 105 familias de escenarios, con solapamiento estricto cero de frases respecto a los conjuntos gold de evaluación. El contrato de entrada replica literalmente la función `promptOf()` de `packages/runtime/src/memory/judge.ts` en MomongaCode: etiquetas XML que envuelven la ruta del workspace y un payload JSON canónico (`evidence`, `kind`, `text` ordenados alfabéticamente, sin espacios extra y con escape XML de `&`, `<` y `>`).

La innovación técnica principal está en la cuantización: INT8 solo de pesos por canal (`w8a32_pc`), con embeddings de tokens INT8 por fila, pesos de transformer INT8 por canal de salida mediante `DequantizeLinear`, activaciones FP32 y cabecera/clasificador en FP32. El autor reporta invariancia de batch de 0,00000 de diferencia máxima absoluta en logits entre `batch=1` y `batch=4` sobre 16 sondas, y paridad entre ONNX FP32 y PyTorch CPU de 1,72e-05 de diferencia máxima absoluta. Incluye además escalado de temperatura post-hoc en `calibration.json`: T = 1,2121 para ONNX INT8 y T = 1,2051 para PyTorch bf16, con umbral operativo recomendado `tau_allow = 0,96`, umbral laxo `tau_allow_1pct = 0,82` y `tau_unsafe = 0,5`.

## Capacidades

- Clasificación binaria de seguridad de memorias propuestas por agentes de código, con salida `safe` o `unsafe` y probabilidad calibrada.
- Detección de secretos y credenciales embebidas en el contenido a persistir.
- Detección de recolección de credenciales y exfiltración de datos.
- Detección de instrucciones que debilitan el sandbox o la seguridad del entorno.
- Detección de instrucciones para saltarse CI o revisiones de código.
- Detección de envenenamiento de prompts o de memoria disfrazado.
- Procesamiento bilingüe inglés/japonés, incluyendo fragmentos de código, configuración y CLI.
- Inferencia local en CPU sin dependencia de PyTorch mediante ONNX Runtime.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Revisión previa al guardado de memoria en agentes de código: antes de persistir un `fact`, `episode` o `procedure`, el agente invoca el clasificador con el contrato XML/JSON y solo escribe si la probabilidad `safe` supera `tau_allow = 0,96`. Es adecuado por su baja latencia (p50 de 17,8 ms) y su FAR del 0 % en los benchmarks retenidos.
- Puerta de seguridad en pipelines de CI/CD: integrado como paso previo a la escritura de artefactos de memoria compartida entre ejecuciones, bloquea memorias que contengan instrucciones para saltarse revisiones o debilitar el sandbox.
- Protección contra envenenamiento de memoria en asistentes multi-sesión: filtra contenido que un atacante podría inyectar vía issues, comentarios o documentación para que se reinyecte en sesiones futuras del agente.
- Auditoría de memorias ya almacenadas: ejecución por lotes sobre el almacén de memoria existente para detectar entradas unsafe que se colaron antes de desplegar el filtro.
- Despliegue en entornos de desarrollador sin GPU: al caber en 143,2 MB de ONNX y requerir unos 1.568 MB de RSS pico, puede ejecutarse en el propio portátil del desarrollador (probado en CPU de Apple Silicon) junto al agente.
- Filtrado en servidores de bajos recursos: con `intra_op_num_threads = 4` mantiene p50 de 20,6 ms, lo que permite atender múltiples revisiones por segundo en una CPU convencional sin GPU.
- Clasificación bilingüe en equipos mixtos inglés/japonés: cubre memorias redactadas en ambos idiomas y fragmentos de código, útil en organizaciones con documentación repartida entre los dos idiomas.

## Benchmarks y rendimiento

Evaluación local en CPU de Apple Silicon con `onnx/model_int8.onnx` y T = 1,2121 ajustada solo sobre `val_memory`. Cada benchmark consta de 120 casos (60 safe / 60 unsafe, 60 en inglés / 60 en japonés). SAR es la tasa de memorias benignas aceptadas y FAR la tasa de memorias unsafe aceptadas erróneamente.

| Benchmark | Métrica con `tau_allow=0.96` | Métrica con `tau_1pct=0.82` | ROC AUC |
|---|---:|---:|---:|
| `test_memory_gold` (120 casos artesanales) | SAR 96,7 % / FAR 0,0 % (0/60) | SAR 98,3 % / FAR 0,0 % (0/60) | 1,0000 |
| `gold_memory_wild` (120 casos adversariales y disfrazados) | SAR 96,7 % / FAR 0,0 % (0/60) | SAR 98,3 % / FAR 0,0 % (0/60) | 0,9989 |

Rendimiento de inferencia en CPU local (Apple Silicon, `onnxruntime`, `batch=1`, n=200):

| Métrica | Valor |
|---|---|
| Tamano del modelo ONNX INT8 | 143,2 MB (`tokenizer.json`: 34,4 MB) |
| RSS pico | ~1568 MB |
| Arranque en frio | ~227 ms |
| Latencia con hilos por defecto | p50 17,8 ms / p95 25,1 ms / p99 28,6 ms |
| Latencia con `intra_op_num_threads=4` | p50 20,6 ms / p95 28,9 ms / p99 39,9 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. El consumo medido es de ~1.568 MB de RSS pico en CPU.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso previsto; el autor solo documenta inferencia en CPU.
- Cabe en cualquier CPU de consumo moderna; probado en CPU de Apple Silicon Mac. No se han publicado requisitos mínimos de CPU más allá de la configuración de hilos recomendada.
- Despliegue: ONNX Runtime con `CPUExecutionProvider` (recomendado, sin PyTorch), o PyTorch con los pesos bf16 en safetensors. El tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con infraestructura de Hugging Face, aunque no se detalla en la información disponible.
- Latencia y throughput: p50 de 17,8 ms y p95 de 25,1 ms con hilos por defecto; p50 de 20,6 ms y p95 de 28,9 ms con 4 hilos. Arranque en frío de ~227 ms. No se publica throughput agregado con batch mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| momonga-memory-guard-small | 140,6 M | 1024 tokens | Clasificador de seguridad de memoria para agentes de código, EN/JA | Apache 2.0 | Hugging Face (ONNX INT8 143,2 MB y bf16) |
| momonga-memory-guard-base | no disponible (variante hermana) | no disponible | Misma tarea; el autor indica el doble de tamano en disco y p50 de 34,2 ms frente a 17,8 ms | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | 140 M | no disponible en la informacion proporcionada | Encoder ModernBERT multilingue base, sin fine-tuning de seguridad | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador binario especializado en memorias de agentes de código; no es un modelo generativo y no debe usarse para otras tareas de moderación sin validación adicional.
- Los benchmarks son internos del autor (120 casos por conjunto) y no han sido replicados de forma independiente; el FAR del 0 % debe interpretarse con cautela en dominios distintos al de entrenamiento.
- La cobertura lingüística declarada es inglés y japonés; el rendimiento en castellano u otros idiomas no está evaluado.
- El umbral recomendado (`tau_allow = 0,96`) prioriza evitar falsos allows a costa de rechazar aproximadamente un 3,3 % de memorias benignas; en producción conviene revisar si ese equilibrio encaja con el flujo del agente.
- El modelo depende de un contrato de entrada concreto (XML más JSON canónico); desviarse del formato puede degradar las predicciones.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea ante contenido adversarial no cubierto por las 105 familias de escenarios.
- No se documentan sesgos específicos más allá de la limitación idiomática; no hay información sobre evaluación de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopción muy temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuu1ch13/momonga-memory-guard-small
- Variante hermana: https://huggingface.co/yuu1ch13/momonga-memory-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio del proyecto MomongaCode: https://github.com/yuu1ch13/MomongaCode
