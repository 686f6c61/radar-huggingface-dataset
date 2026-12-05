# sergolsub/d3-flash-9B-MLX-4bit

## Resumen

d3-flash-9B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo base vllm-sr/d3-flash, publicada por el usuario sergolsub para su ejecución en Apple Silicon mediante la librería `mlx_lm`. No se trata de un modelo nuevo entrenado desde cero, sino de una derivación de pesos que preserva la arquitectura y el comportamiento del modelo original (identificado con la arquitectura qwen3_5 en las etiquetas del repositorio) reduciendo el espacio en disco de 16,79 GB en bf16 a 5,38 GB.

El modelo no es un generador de texto conversacional al uso: su interfaz principal es una función `decide()` que emite decisiones estructuradas sobre una entrada textual, con tres modos de salida (noul, choice y score). Esto lo orienta a tareas de clasificación, enrutamiento y puntuación dentro de pipelines, más que a la generación libre de texto. El repositorio incluye código de inferencia propio (`d3_mlx.py`), configuración de decisión y pesos de una cabeza de lectura (`readout.safetensors`).

La relevancia de esta ficha radica en que documenta una conversión cuantizada con métricas de degradación medidas empíricamente (KL frente a bf16, perplejidad y precisión en un conjunto de evaluación propio), lo que permite evaluar el coste real de bajar a 4 bits en lugar de asumirlo. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiquetas del repo; requiere `custom_code`) |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín con group size, formato MLX; existe también versión 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (3 shards), más `readout.safetensors` |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-flash emplea una arquitectura de tipo transformer identificada como qwen3_5, con pesos en bf16 de 16,79 GB. Esta conversión no introduce cambios arquitectónicos ni reentrenamiento: el autor indica explícitamente "no retraining, no architecture changes". El proceso consistió en dequantizar la conversión previa a 8 bits del mismo autor y recuantizar a 4 bits afín, manteniendo el mismo group size.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original pasó por fases de RLHF o DPO; la model card no los documenta. La innovación técnica destacable de esta publicación no está en el entrenamiento sino en la cabecera de decisión: el modelo expone una función `decide()` que recibe un texto y un diccionario de tareas con tipos `noul` (booleano), `choice` (selección entre criterios) y `score` (puntuación ordinal), devolviendo decisiones estructuradas en lugar de texto libre. El repositorio incluye un `chat_template.jinja`, un `decision_config.json` y un `joint_config.json` que gobiernan esa inferencia.

## Capacidades

- Toma de decisiones estructuradas en tres modalidades: binaria (noul), elección entre categorías definidas por el usuario (choice) y puntuación sobre una escala ordinal (score).
- Procesamiento de texto de entrada en lenguaje natural para clasificación y enrutamiento.
- Soporte de múltiples tareas por llamada: el ejemplo de uso pasa un diccionario con varias claves de decisión.
- Inferencia en Apple Silicon mediante MLX, con carga en 3,41 s y memoria residente máxima de 6,01 GB.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión ni tool calling.
- No se documentan capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un diccionario con las categorías del equipo (facturación, envíos, etc.) y devuelve la etiqueta elegida, tal como muestra el ejemplo de la model card con el pedido #7821.
- Detección de intención de reembolso: usando el modo noul con la instrucción "Does the customer want a refund?", se puede preclasificar si un mensaje implica solicitud de devolución antes de pasarlo a un agente humano o a un flujo automatizado.
- Priorización de incidencias: con el modo score sobre una escala como ["cosmetic", "annoying", "blocks"], el modelo asigna severidad a errores técnicos (por ejemplo, "disk quota exceeded") para ordenar la cola de trabajo.
- Moderación o triaje de contenido: clasificación binaria de mensajes según criterios definidos por el equipo, con la ventaja de ejecutarse localmente en un Mac sin enviar datos a la nube.
- Automatización de flujos en estaciones de trabajo Apple: al caber en 6 GB de memoria residente, puede integrarse en scripts o herramientas de escritorio que necesiten clasificar entradas en tiempo real con latencia mediana de 604 ms.
- Evaluación de calidad de conversiones cuantizadas: el repositorio sirve como referencia reproducible para medir el impacto de la cuantización a 4 bits frente a bf16 y 8 bits sobre un mismo conjunto de evaluación.

## Benchmarks y rendimiento

Los datos proceden de la evaluación propia del autor sobre un conjunto no especificado, ejecutada en un Mac mini M4 Pro de 48 GB. No son benchmarks estándar como MMLU o HumanEval.

| Version | Precision | noul | choice | score | PPL | KL vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 90,0 % | 92,5 % | 88,0 % | 88,0 % | 1,850 | referencia | 16,79 GB | 634 ms |
| 8 bits | 90,0 % | 92,5 % | 88,0 % | 88,0 % | 1,843 | 2,96e-04 | 9,35 GB | 646 ms |
| 4 bits | 86,7 % | 85,0 % | 88,0 % | 88,0 % | 1,899 | 2,14e-02 | 5,38 GB | 604 ms |

El KL de salida por fila frente a bf16 es de media 2,14e-02 nats, con p95 de 9,09e-02 y máximo de 1,75e-01 sobre 100 filas. La degradación se concentra en la tarea noul (de 92,5 % a 85,0 %), mientras que choice y score se mantienen idénticos. El throughput sostenido es de 2,45 decisiones cortas por segundo.

## Requisitos de hardware

- Memoria residente máxima medida: 6,01 GB en MLX 4 bits, con 5,38 GB en disco.
- Hardware de referencia: Mac mini M4 Pro con 48 GB de memoria unificada; latencia mediana de 604 ms y carga de 3,41 s.
- Cabe en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque no se han publicado medidas en configuraciones inferiores.
- No está pensado para GPU NVIDIA: el formato es MLX y la librería declarada es `mlx`, no vLLM, llama.cpp ni TGI.
- Opciones de despliegue: `mlx_lm` con el cargador propio `d3_mlx.py` incluido en el repositorio; requiere `custom_code`.
- No se dispone de datos de throughput en otros equipos ni de latencia con lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en eval | Licencia | Formato |
|---|---|---|---|---|---|
| d3-flash-9B-MLX-4bit | 8,39 B | no disponible | 86,7 % | Apache 2.0 | MLX 4 bits |
| d3-flash-9B-MLX-8bit | 8,39 B | no disponible | 90,0 % | Apache 2.0 | MLX 8 bits |
| vllm-sr/d3-flash (bf16) | 8,39 B | no disponible | 90,0 % | Apache 2.0 | safetensors bf16 |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificadores de decisión de ~9 B) en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la precisión global del 90,0 % al 86,7 % y la tarea noul del 92,5 % al 85,0 %; para casos donde noul sea crítica conviene usar la versión de 8 bits.
- El modelo no es un generador de texto: su interfaz es `decide()` con tareas predefinidas, lo que limita su uso a clasificación y puntuación.
- No se documentan sesgos, idiomas soportados ni comportamiento en dominios distintos al conjunto de evaluación del autor.
- El conjunto de evaluación no está descrito (tamaño, procedencia, distribución), por lo que las cifras de precisión no son directamente extrapolables a producción.
- Riesgo de alucinación no evaluado: al emitir decisiones estructuradas, el fallo se manifiesta como etiqueta incorrecta o puntuación errónea, no como texto inventado.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que prevalece la licencia del repositorio original en caso de conflicto.
- Requiere código personalizado (`custom_code`, `d3_mlx.py`) y no es cargable con herramientas estándar sin ese cargador.
- Solo se ha medido en Apple Silicon; no hay garantías de funcionamiento ni rendimiento en otras plataformas.
- La fecha de creación del repositorio (2026-11-21) y el número reducido de descargas (121) indican un modelo reciente y con poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/d3-flash-9B-MLX-4bit
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- Versión 8 bits del mismo autor: https://huggingface.co/sergolsub/d3-flash-9B-MLX-8bit
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
