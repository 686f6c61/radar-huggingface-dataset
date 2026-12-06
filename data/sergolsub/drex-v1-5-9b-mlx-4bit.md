# sergolsub/drex-v1.5-9B-MLX-4bit

## Resumen

drex-v1.5-9B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo nace-ai/drex-v1.5, publicada por el usuario sergolsub para su ejecución en Apple Silicon mediante la librería `mlx_lm`. No se trata de un modelo nuevo: los pesos proceden íntegramente del repositorio upstream y la conversión no implica reentrenamiento ni cambios de arquitectura, solo una dequantización desde la conversión MLX de 8 bits y una recuantización afín a 4 bits con el mismo tamaño de grupo.

El modelo subyacente tiene 8.953.803.264 parámetros (aproximadamente 9B) y una arquitectura identificada en los tags como `qwen3_5_text`, es decir, una variante de texto de la familia Qwen 3.5. La característica diferencial del modelo no es la generación de texto libre, sino una interfaz de decisión estructurada (`model.decide`) que admite tareas de tipo booleano (`noul`), elección entre criterios (`choice`) y puntuación ordinal (`score`), orientada a clasificación y enrutamiento automático.

La relevancia de esta ficha radica en su nicho: despliegue local en Mac con memoria unificada moderada (48 GB en el equipo de referencia), con un peso en disco de 6,5 GB y un pico de memoria residente de 7,32 GB. La licencia es la NACE AI OPEN RAIL-M LICENSE (MODIFIED), heredada del upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto, familia Qwen 3.5 (`qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (≈9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín (MLX), derivada de una conversión MLX de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | nace-ai-open-rail-m-license-modified (other) |
| Formato de pesos | safetensors en layout MLX (3 shards) + `head.pt` |
| Librería | mlx |
| Tamaño en disco | 6,5 GB |
| Modelo base | nace-ai/drex-v1.5 |

## Arquitectura y entrenamiento

La model card no documenta detalles de entrenamiento del modelo original: no se especifica el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO. Lo único confirmado es la familia arquitectónica (`qwen3_5_text`) y el recuento de parámetros obtenido de los safetensors. El repositorio incluye además artefactos propios de un cabezal de decisión: `head.pt` (8 MB), `decision_config.json`, `joint_config.json` y código de inferencia (`drex_mlx.py`, `code/kev/model.py`, `code/kev/api.py`), lo que sugiere que el modelo expone una cabeza adicional sobre el transformer para producir decisiones estructuradas.

La innovación técnica de esta publicación es exclusivamente de cuantización. El proceso declarado es: dequantizar desde la conversión MLX de 8 bits y recuantizar en 4 bits afín con el mismo tamaño de grupo, sin reentrenamiento. El autor reporta una auditoría de divergencia frente a los pesos bf16 originales mediante KL por fila sobre las probabilidades de decisión: KL media de 5,28e-02 nats (p95 2,12e-01, máximo 8,07e-01) para original→4 bits, frente a 4,69e-04 para original→8 bits. No se realizó auditoría KL a nivel de peso por tensor en este repositorio.

## Capacidades

- Decisión estructurada con tres tipos de tarea: `noul` (booleano sí/no), `choice` (selección entre criterios con descripción) y `score` (puntuación sobre una escala ordinal de criterios).
- Clasificación y enrutamiento de tickets o incidencias, tal como muestran los ejemplos de la model card (reembolsos, asignación de equipo, severidad).
- Generación de texto: no documentada explícitamente en la model card; el pipeline no está declarado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: usar `decide` con tipo `choice` para asignar cada incidencia a un equipo (facturación, envíos, técnico) según criterios descritos; el ejemplo de la model card cubre exactamente este escenario con un pedido sin actualización de tracking.
- Detección de intención de reembolso: con tipo `noul` y una instrucción como "¿el cliente quiere un reembolso?", útil como primer filtro en un flujo de atención al cliente antes de derivar a un humano.
- Triaje de severidad de errores: con tipo `score` sobre una escala ordinal (cosmético, molesto, bloqueante), aplicable a colas de incidencias de plataforma o alertas de monitorización.
- Moderación y clasificación binaria de contenido: el tipo `noul` permite construir clasificadores booleanos configurables sin reentrenar, cambiando solo las instrucciones en tiempo de inferencia.
- Procesamiento local en Mac para datos sensibles: al ejecutarse con MLX sobre Apple Silicon con 7,32 GB de pico de memoria, encaja en flujos donde los textos no pueden salir del dispositivo (RRHH, legal, sanidad).
- Prototipado rápido de pipelines de decisión: la API `Drex(path)` con llamadas independientes por tarea facilita sustituir reglas heurísticas por un clasificador en scripts de automatización.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas por versión (bf16, 8 bits, 4 bits) que permiten decidir el compromiso entre tamaño y calidad antes de desplegar.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino una evaluación propia del autor sobre un conjunto de decisiones. Se reproducen tal cual:

| Versión | Accuracy | noul | choice | score | PPL | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 78,4% | 84,6% | 80,0% | 66,7% | 2,053 | referencia | 17,91 GB | 476 ms |
| 8 bits (MLX) | 78,4% | 84,6% | 80,0% | 66,7% | 2,068 | 4,69e-04 | 10,47 GB | 431 ms |
| 4 bits (MLX) | 84,1% | 92,3% | 84,0% | 70,8% | 1,978 | 5,28e-02 | 6,5 GB | 1292 ms |

KL por fila de las probabilidades de decisión (nats):

| Par | Filas | Media | p95 | Máximo |
|---|---|---|---|---|
| original → 8 bits | 97 | 4,69e-04 | 2,17e-03 | 4,54e-03 |
| 8 bits → 4 bits | 97 | 5,35e-02 | 2,29e-01 | 7,73e-01 |
| original → 4 bits | 97 | 5,28e-02 | 2,12e-01 | 8,07e-01 |

Advertencia: la versión de 4 bits obtiene puntuaciones superiores a la referencia bf16 en todas las métricas, algo contraintuitivo en cuantización y posiblemente atribuible a un conjunto de evaluación pequeño (97 filas con respuesta en ambos) o a un sesgo del protocolo. Conviene tratar estas cifras como indicativas y no como mejora real de calidad.

## Requisitos de hardware

- Pico de memoria residente medido: 7,32 GB en MLX 4 bits; tiempo de carga 3,72 s.
- Equipo de referencia: Mac mini M4 Pro con 48 GB de memoria unificada. No se especifica el mínimo necesario, pero por el pico medido un Mac con 16 GB de memoria unificada debería ser suficiente, aunque no está verificado por el autor.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente, ya que los pesos están en layout MLX y el cargador es `drex_mlx.py`; para CUDA habría que usar los pesos upstream o reconvertir.
- Despliegue: `mlx_lm` / MLX en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 1,75 decisiones cortas por segundo en sostenido; latencia mediana de 1292 ms por decisión (frente a 476 ms en bf16 y 431 ms en 8 bits, es decir, el 4 bits es aproximadamente 2,7 veces más lento por decisión que el original).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drex-v1.5-9B-MLX-4bit (esta ficha) | 8,95B | no disponible | MLX 4 bits | OpenRAIL-M modificada | Hugging Face, 88 descargas |
| nace-ai/drex-v1.5 (upstream bf16) | 8,95B | no disponible | safetensors bf16 | OpenRAIL-M modificada | Hugging Face |
| sergolsub/drex-v1.5-9B-MLX-8bit | 8,95B | no disponible | MLX 8 bits | OpenRAIL-M modificada | Hugging Face |

No se dispone de información sobre modelos de terceros comparables en la documentación proporcionada; la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La licencia OpenRAIL-M modificada impone restricciones de uso (típicamente cláusulas de uso aceptable); es imprescindible revisar el fichero LICENSE antes de cualquier despliegue comercial.
- La licencia del repositorio derivado cede ante la del upstream en caso de conflicto, según indica la propia model card.
- El modelo está especializado en decisiones estructuradas; no hay evidencia publicada de calidad en generación libre, código o matemáticas.
- El conjunto de evaluación tiene solo 97 filas con respuesta en ambos lados, lo que hace que las métricas de accuracy tengan alta varianza.
- La divergencia KL del 4 bits (5,28e-02 de media, hasta 8,07e-01 en el peor caso) es dos órdenes de magnitud mayor que la del 8 bits; en decisiones de alto riesgo puede ser preferible la versión de 8 bits.
- La latencia por decisión se multiplica por 2,7 respecto al bf16; no es adecuado para flujos con requisitos estrictos de tiempo real.
- Idiomas soportados no declarados: no se puede asumir un rendimiento correcto en castellano sin evaluarlo.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- El pipeline no está declarado y el cargador es código Python incluido en el repositorio (`drex_mlx.py`), lo que exige revisar y confiar en ese código antes de ejecutarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/drex-v1.5-9B-MLX-4bit
- Modelo base upstream: https://huggingface.co/nace-ai/drex-v1.5
- Conversión MLX 8 bits: https://huggingface.co/sergolsub/drex-v1.5-9B-MLX-8bit
