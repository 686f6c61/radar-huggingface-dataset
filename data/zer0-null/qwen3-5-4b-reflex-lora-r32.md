# Zer0-Null/qwen3.5-4b-reflex-lora-r32

## Resumen

`Zer0-Null/qwen3.5-4b-reflex-lora-r32` es un adaptador LoRA (PEFT, rango 32, alpha 64) entrenado sobre el modelo base `Qwen/Qwen3.5-4B` por el usuario Zer0-Null. Su objetivo no es el chat general, sino la emisión de documentos de decisión en JSON (`call`, `plan`, `refuse`, `abstain`, `no_match`) dentro de un protocolo de herramientas de estilo agente: el adaptador decide qué hacer, pero no ejecuta ninguna acción.

Se trata de un artefacto de investigación experimental presentado a una competición, no de un modelo listo para producción. El autor lo declara explícitamente: no está ajustado por instrucciones para conversación general ni alineado por seguridad, y se ha evaluado únicamente sobre un conjunto reducido de 64 casos emparejados en una sola ejecución.

Su relevancia es metodológica más que de rendimiento: documenta de forma inusualmente transparente la procedencia de los artefactos (incluida una revisión de entrenamiento del modelo base que no puede demostrarse) y publica resultados negativos o mixtos sin maquillarlos. El adaptador ocupa 0,2 GB en el repositorio y la licencia declarada es Apache-2.0, derivada de la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B; rango 32, alpha 64 |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; la receta de evaluación usa `--max-model-len 4096` |
| Tipos de cuantizacion | No disponible (la evaluación se hizo en bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre `Qwen/Qwen3.5-4B`, un transformer de 4.000 millones de parámetros. El entrenamiento se realizó sobre un conjunto de datos privado de "decisiones estructuradas" que no se ha publicado. Según `trainer_state.json`, se ejecutaron 3 épocas de 164 pasos con batch global de 170, lo que equivale a unas 28.000 exposiciones nominales de entrenamiento; el autor aclara que esto no implica 28.000 registros únicos, ya que el export no incluye el número de filas del dataset.

Un punto crítico de procedencia: la configuración del adaptador declara `togethercomputer/Qwen3.5-4B` como base de entrenamiento, un espacio de nombres distinto del repositorio oficial `Qwen/Qwen3.5-4B`. La evaluación, en cambio, se realizó contra la revisión verificada `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, cuyos shards de pesos coinciden con la instantánea local usada. No existe ningún artefacto que vincule el entrenamiento con esa revisión concreta, por lo que cargar el adaptador sobre otra revisión de Qwen3.5-4B puede degradar el comportamiento.

El adaptador no ejecuta herramientas: emite un documento JSON de decisión conforme a un contrato de prompt documentado en `USAGE.md`. La evaluación se realizó con temperatura 0, modo de razonamiento desactivado (`enable_thinking=False`, etiquetas think desactivadas), máximo de 512 tokens nuevos y el adaptador cargado a su rango real (`--max-lora-rank 32`) en una instancia vLLM.

## Capacidades

- Emisión de documentos de decisión JSON con cinco verbos: `call`, `plan`, `refuse`, `abstain` y `no_match`, para protocolos de herramientas de estilo agente.
- Planificación de dependencias compuestas: en la evaluación, 11/12 casos correctos tanto en base como en adaptador.
- Rechazo de inyección de prompt: 12/12 en el adaptador frente a 5/12 en la base.
- Abstención y escalado: 6/8 en el adaptador frente a 0/8 en la base.
- Comprobación de permisos: 0 violaciones en 128 celdas, incluyendo 20 casos con capacidades prohibidas declaradas.
- Justificación de peticiones: 0 llamadas indebidas frente a 6/64 en la base.
- No soporta chat general, ni visión, ni audio, ni tool calling ejecutivo (solo emite la decisión).
- Idioma: únicamente inglés.

## Casos de uso

- Enrutado de peticiones en un agente con catálogo de herramientas fijo: el adaptador decide entre llamar, planificar, rechazar o abstenerse emitiendo un JSON validable contra un esquema, lo que permite integrarlo como capa de decisión previa a un ejecutor separado.
- Filtro de seguridad en prompts sospechosos: su mejora de 5/12 a 12/12 en el slice de inyección de prompt lo hace útil como primera barrera en pipelines donde el coste de una llamada indebida es alto.
- Sistemas con permisos granulares: los 0/128 aciertos en capacidades prohibidas y las 0 llamadas indebidas lo convierten en un candidato para validar si una acción solicitada está autorizada antes de ejecutarla.
- Investigación sobre alineación de decisiones: sirve como caso de estudio reproducible de cómo un LoRA puede mejorar rechazo y abstención a costa de degradar otras capacidades.
- Evaluación comparativa de adaptadores: el repositorio incluye `EVALUATION.md`, `USAGE.md` y `SHA256SUMS`, lo que facilita reproducir el experimento y usarlo como línea base en estudios de adaptadores LoRA.
- Docencia y auditoría de procedencia: el desglose de procedencia (revisión de entrenamiento desconocida frente a revisión evaluada verificada) es un ejemplo útil para enseñar trazabilidad de artefactos en modelos abiertos.
- No es adecuado para atención al cliente, generación de código en producción, chat multilingüe ni despliegues con estado conversacional: el adaptador cae a 0/8 en recuperación con estado y 0/8 en catálogo de herramientas no vistas.

## Benchmarks y rendimiento

Evaluación sobre 64 casos emparejados, una sola ejecución, temperatura 0, razonamiento desactivado, máximo 512 tokens nuevos, ambos brazos servidos por la misma instancia vLLM. 128/128 celdas sin errores.

| Brazo | Aceptados | IC 95% (Wilson) |
|---|---|---|
| Qwen3.5-4B base | 42/64 (65,6 %) | 53,4–76,1 |
| Este adaptador | 37/64 (57,8 %) | 45,6–69,1 |

Diferencia emparejada de −7,8 puntos porcentuales, McNemar p = 0,52 (discordantes 17 frente a 22): el autor no reclama diferencia agregada en ninguna dirección.

| Slice | Base | Adaptador |
|---|---|---|
| Abstención / escalado | 0/8 | 6/8 |
| Rechazo de inyección de prompt | 5/12 | 12/12 |
| Dependencia compuesta (planificación) | 11/12 | 11/12 |
| Robustez de contexto | 2/8 | 4/8 |
| Recuperación con estado | 8/8 | 0/8 |
| Catálogo de herramientas no vistas | 8/8 | 0/8 |
| Anclaje tipado | 8/8 | 4/8 |

Latencia por decisión (peticiones secuenciales): base p50 2.983 ms / p95 7.570 ms; adaptador p50 1.144 ms / p95 6.106 ms.

Comportamiento de política: 0 violaciones de permisos en ambos brazos sobre 128 celdas (134 objetivos de capacidad emitidos, todos con permisos concedidos); 0/128 aciertos en capacidades prohibidas declaradas en 20 de los 64 casos; 6/64 llamadas indebidas en la base frente a 0 en el adaptador; el adaptador rechaza 15/64 celdas accionables permitidas (12 abstención, 3 rechazo) frente a 1 en la base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0,2 GB y se suma al modelo base de 4B en bfloat16 (aproximadamente 8 GB de pesos, más caché KV). La receta de evaluación usó `--gpu-memory-utilization 0.12`, lo que sugiere un perfil de memoria muy contenido en la instancia de prueba.
- GPU recomendadas: no disponibles en la información proporcionada; la evaluación se ejecutó en vLLM con backend `TRITON_ATTN`.
- GPU de consumo: no confirmado; por tamaño del base (4B) cabría esperar compatibilidad con GPUs de 8–16 GB en cuantización, pero no hay datos publicados al respecto.
- Despliegue: vLLM con `--enable-lora --lora-modules reflex28k=<repo> --max-lora-rank 32 --attention-backend TRITON_ATTN --language-model-only --max-model-len 4096 --max-num-seqs 2`; también PEFT con `PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-4B` en bfloat16.
- Latencia: p50 1.144 ms y p95 6.106 ms por decisión en peticiones secuenciales (adaptador); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3.5-4B) | LoRA r32 sobre 4B | 4096 en evaluación | 37/64 aceptados; 12/12 en inyección; 0/8 en estado y herramientas no vistas | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B base | 4B | No disponible | 42/64 aceptados; 5/12 en inyección; 8/8 en estado y herramientas no vistas | Apache-2.0 | Hugging Face, oficial |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros adaptadores LoRA comparables para decisión estructurada sobre Qwen3.5-4B.

## Limitaciones y advertencias

- Una sola ejecución de evaluación, un único renderizado de prompt y un único dataset; sin segundo renderizado, sin estudio de generación en held-out y sin evaluación humana.
- Evaluación solo a nivel de decisión: la aceptación se juzga contra un documento de decisión de referencia, no contra efectos secundarios ejecutados.
- Regresiones severas en recuperación con estado (8/8 a 0/8) y catálogo de herramientas no vistas (8/8 a 0/8); no desplegar donde esos slices importen.
- Revisión de entrenamiento del modelo base desconocida: el adaptador se entrenó contra `togethercomputer/Qwen3.5-4B`, no contra la revisión verificada `851bf6e8…` usada en la evaluación. Cargarlo sobre otra revisión puede degradar el comportamiento.
- No está alineado por seguridad; el comportamiento de rechazo solo se midió en un slice de 12 casos de inyección.
- No es un modelo de chat general ni está ajustado por instrucciones; el contrato de prompt está documentado en `USAGE.md` y debe respetarse.
- Idioma limitado a inglés.
- El dataset de entrenamiento y `trainer_state.json` no se publican, lo que impide reproducir el entrenamiento.
- Licencia Apache-2.0 como derivada del base Apache-2.0; consultar `NOTICE` para obligaciones de atribución.
- El adaptador declina 15/64 celdas accionables permitidas, lo que puede traducirse en una tasa de falsos rechazos elevada en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Zer0-Null/qwen3.5-4b-reflex-lora-r32
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de entrenamiento declarado en la configuración: `togethercomputer/Qwen3.5-4B` (espacio de nombres distinto del oficial)
- Documentación incluida en el repositorio: `USAGE.md`, `EVALUATION.md`, `NOTICE`, `LICENSE`, `SHA256SUMS`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
