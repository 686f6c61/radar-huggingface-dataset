# smokymist/EdgeSQLGen-Qwen3.5-9B-SQL-Judge-LoRA

## Resumen

EdgeSQLGen-Qwen3.5-9B-SQL-Judge-LoRA es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario smokymist. Su funcion es actuar como juez comparativo: recibe una pregunta en lenguaje natural junto con dos consultas SQL candidatas y determina cual de las dos responde correctamente a la pregunta. Forma parte de una pipeline mayor denominada EdgeSQLGen, en la que se combina con un adaptador hermano (EdgeSQLGen-Qwen3.5-9B-SQL-Agent-LoRA) que genera las consultas candidatas.

El adaptador esta pensado para tareas de text-to-SQL sobre SQLite y se evalua con el benchmark BIRD, donde se emplea como mecanismo de seleccion entre 8 muestras generadas por el agente. La seleccion combina votacion por mayoria sobre resultados de ejecucion con el juicio del modelo, lo que mejora la exactitud de ejecucion frente a la votacion sola. El adaptador ocupa unos 80 MB en safetensors y se sirve mediante vLLM con soporte LoRA.

Es relevante porque demuestra una tecnica practica de reranking para text-to-SQL: en lugar de confiar en una unica generacion, se ejecutan multiples candidatas y se usa un juez entrenado especificamente para desempatar y seleccionar la mejor, con mejoras medibles en BIRD dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B con atencion lineal hibrida |
| Parametros totales | No disponible (adaptador de 80 MB; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de servicio en vLLM) |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en bf16 sobre el base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 32 aplicado sobre Qwen/Qwen3.5-9B en bf16. Los modulos objetivo incluyen las proyecciones de atencion q/k/v/o, los modulos de atencion lineal `in_proj_qkv`, `in_proj_z` y `out_proj`, y las proyecciones MLP gate/up/down. El modelo base emplea una arquitectura transformer con componentes de atencion lineal hibrida, segun los modulos indicados en la model card.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card indica que las preguntas de BIRD dev se usaron solo para reportar resultados, no para entrenar. El juez se invoca con temperatura 0, modo thinking desactivado (etiquetas think desactivadas via `chat_template_kwargs`) y un maximo de 12 tokens nuevos, devolviendo `{"choice": "A"}` o `{"choice": "B"}`.

## Capacidades

- Comparacion de dos consultas SQL candidatas para una misma pregunta en lenguaje natural, devolviendo cual es la correcta.
- Evaluacion en ambos ordenes (A/B y B/A) para mitigar sesgo de posicion.
- Integracion en pipelines de seleccion por votacion y ejecucion de resultados.
- Generacion de texto sobre el modelo base Qwen3.5-9B (heredada del base, no especifica del adaptador).
- Soporte de tool calling y agentes: no disponible de forma especifica para el adaptador.
- Capacidades multilingues: limitadas al ingles segun los tags.
- Modo thinking: desactivado en el uso previsto del juez.

## Casos de uso

- Seleccion de consulta final en pipelines text-to-SQL: dado un conjunto de 8 muestras generadas por el agente, el juez compara los grupos con mayor numero de votos y elige la consulta de mayor puntuacion, mejorando la exactitud de ejecucion en BIRD dev de 67,99 a 70,66 (version 2024-06-27) y de 66,88 a 69,36 (version 2025-11-06).
- Reranking de candidatas SQL en entornos de analitica: cuando un sistema genera varias consultas para una pregunta de negocio, el juez desempata entre las mas votadas para reducir errores en la respuesta final.
- Validacion de consultas en asistentes de bases de datos SQLite: el adaptador puede servir como componente de control de calidad que verifica cual de dos consultas es mas fiel a la intencion del usuario.
- Integracion en pipelines de CI/CD de calidad de datos: el juez puede comparar consultas generadas por distintas versiones de un agente y seleccionar la mejor antes de ejecutarla.
- Evaluacion comparativa de modelos text-to-SQL: el adaptador permite construir un mecanismo de seleccion reproducible con temperatura 0 y salida estructurada JSON.
- Sistemas de atencion al cliente con consultas a bases de datos: el juez ayuda a elegir la consulta correcta entre candidatas generadas, reduciendo el riesgo de respuestas erroneas en produccion.
- Investigacion en metodos de seleccion y reranking: el adaptador sirve como referencia para estudiar tecnicas de votacion combinada con juicio de modelos.

## Benchmarks y rendimiento

Exactitud de ejecucion en BIRD dev con el script oficial de evaluacion (simple / moderate / challenging / overall), seleccionando entre las mismas 8 muestras del agente por pregunta:

| Seleccion | BIRD dev (2024-06-27) | BIRD dev (2025-11-06) |
|---|---|---|
| Votacion por mayoria sobre resultados de ejecucion | 74,49 / 58,41 / 57,24 / 67,99 | 76,28 / 64,33 / 36,80 / 66,88 |
| Votacion + este juez | 76,97 / 62,07 / 57,93 / 70,66 | 78,72 / 68,17 / 36,80 / 69,36 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 80 MB; el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18-20 GB de VRAM para pesos, mas memoria para el contexto (hasta 65.536 tokens).
- GPU recomendadas: A100, H100 o GPUs con al menos 24 GB de VRAM para el base en bf16; el adaptador se sirve junto al base mediante vLLM.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (por ejemplo RTX 4090) para el base en bf16; con cuantizacion del base se reduce el requisito, aunque el adaptador se sirve sobre el base sin cuantizar en la configuracion indicada.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 8 --max-loras 2`), cargando simultaneamente el adaptador agente y el juez; no se documentan otras opciones como llama.cpp u Ollama para este adaptador.
- Latencia y throughput: no disponible; el juez se invoca con temperatura 0 y hasta 12 tokens nuevos, lo que implica una generacion muy corta por llamada.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (adaptadores juez para seleccion de SQL). Se indica "no disponible".

## Limitaciones y advertencias

- Asume que exactamente una de las dos candidatas es correcta; cuando ambas son erroneas, igualmente elige una, por lo que se combina con la votacion.
- Construido unicamente para preguntas SQLite de estilo BIRD.
- Idiomas soportados limitados al ingles.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.
- Requiere el modelo base Qwen/Qwen3.5-9B para funcionar; el adaptador por si solo no es un modelo completo.
- El uso previsto desactiva el modo thinking y limita la salida a 12 tokens, lo que restringe su aplicacion a tareas de seleccion binaria.

## Enlaces

- Hugging Face: https://huggingface.co/smokymist/EdgeSQLGen-Qwen3.5-9B-SQL-Judge-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador agente companion: https://huggingface.co/smokymist/EdgeSQLGen-Qwen3.5-9B-SQL-Agent-LoRA
