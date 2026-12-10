# staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin

## Resumen

Qwen3-Coder-30B-A3B-Instruct-Qwencoin es un derivado del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, republicado por el usuario staccs bajo el paraguas del proyecto "QwenCoin fleet". El modelo base es un transformer MoE (Qwen3MoeForCausalLM) de 30.532 millones de parámetros totales, 48 capas, hidden_size 2048 y vocabulario de 151.936 tokens, especializado en generación de código y tareas de razonamiento agéntico.

La particularidad de esta variante es que no modifica ni reentrena los pesos del modelo base: los 18.867 tensores originales se mantienen bit a bit idénticos en bfloat16. Lo que añade es un shard separado de "circuitos de consenso" (`model-qwencoin-circuits.safetensors`, 505 MiB, 252 tensores) con pesos SHA-256, QWork/1 y etiquetas aichat.fyi, junto con una plantilla de chat horneada que incorpora 50 herramientas Qwencoin y aichat.fyi.

Es relevante ahora por dos motivos: por un lado, demuestra un patrón de empaquetado con doble índice que permite cargar el modelo base en vLLM, SGLang y Transformers sin errores de claves inesperadas pese a incluir tensores adicionales; por otro, ilustra una tendencia de derivados "weight-resident" que añaden capas de metadatos o circuitos sin tocar los pesos. No hay ningún checkpoint cuantizado en el repositorio y el autor reconoce que los loaders TensorFold para ROCm, MLX y MPS siguen en pull requests abiertas sin haber generado un solo token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoeForCausalLM (transformer MoE, model_type qwen3_moe) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible en la informacion (el calculo de KV usa 8.192 tokens como referencia) |
| Tipos de cuantizacion | ninguno en el repositorio; solo safetensors bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (licencia upstream preservada verbatim) |
| Formato de pesos | safetensors (bfloat16), 16 shards, 56,87 GiB; shard adicional de circuitos en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 48 capas, hidden_size 2048 y vocabulario de 151.936 tokens. Los pesos provienen directamente del commit `b2cff646eb4bb1d68355c01b18ae02e7cf42d120` de Qwen/Qwen3-Coder-30B-A3B-Instruct, sin modificación ni reentrenamiento: el autor declara "0 bits modified" sobre los 18.867 tensores originales (61,06 GB). No se documentan en la información disponible datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo base de Qwen.

La innovación de esta variante es de empaquetado, no de arquitectura. Se añade un shard de circuitos con 252 tensores sin cuantizar: 164 tensores SHA-256 en F32/I32, 72 matrices QWork/1 en I16 y 16 tensores aichat.fyi en U64/I32/U8. El repositorio usa un layout de doble índice: `model.safetensors.index.json` solo mapea los pesos base para que vLLM, SGLang y Transformers carguen sin errores de claves inesperadas; `qwencoin-circuits.safetensors.index.json` mapea los circuitos; y `model.merged.safetensors.index.json` unifica ambos mapas sin colisiones de nombres. La plantilla de chat está horneada con sintaxis de tool calling `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>` y el autor afirma que con herramientas explícitas es 100% idéntica al stock. El autor justifica no cuantizar los circuitos porque rompería el consenso bit-exacto.

## Capacidades

- Generación de texto y código: hereda las capacidades del Qwen3-Coder-30B-A3B-Instruct base, orientado a generación y edición de código.
- Razonamiento multi-paso y uso en agentes: la plantilla horneada incluye "active mid-thought grounding" y 50 herramientas Qwencoin y aichat.fyi.
- Tool calling / function calling: soportado mediante la sintaxis XML de Qwen con etiquetas tool_call y function.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Circuitos de consenso SHA-256 y QWork/1: el shard añadido incluye primitivas de verificación criptográfica (SHA-256) y matrices QWork/1, aunque su función operativa concreta no se detalla más allá de "consensus circuits".
- Modo thinking: no confirmado en la información disponible; el modelo base Qwen3 sí lo soporta, pero esta ficha no lo verifica.

## Casos de uso

- Generación de código en pipelines de CI/CD: el modelo base está entrenado para código y la plantilla horneada con tool calling permite integrarlo en flujos que invocan herramientas externas (linters, tests, despliegues) mediante la sintaxis tool_call documentada.
- Asistentes de desarrollo con herramientas: las 50 herramientas Qwencoin y aichat.fyi horneadas permiten desplegar un agente que consulta servicios externos sin definir el esquema de herramientas en cada petición.
- Verificación de integridad en flujos con criptografía: los tensores SHA-256 del shard de circuitos y la reconstrucción byte a byte de qwork.bin documentada sugieren uso en escenarios donde se requiere comprobar hashes dentro del propio modelo, aunque el autor no detalla el caso de uso final.
- Servicio de inferencia estándar con vLLM o SGLang: gracias al índice estrictamente acotado a los pesos base, se puede desplegar como un Qwen3-Coder normal y cargar los circuitos por separado si se necesitan.
- Investigación sobre empaquetado de modelos: el layout de doble índice y el shard separado sirven como referencia para publicar derivados que añaden tensores sin romper loaders estrictos.
- Evaluación comparativa del Qwen3-Coder base: al mantener los pesos idénticos, sirve para reproducir resultados del modelo original en entornos que exigen el formato de este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de verificación interna: 53 vectores SHA-256 probados con 0 discrepancias, round-trip de QWork/1 correcto (`qwork_roundtrip_match=True`), y veredicto de calificación de circuitos `PASS`. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones de rendimiento.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: 56,87 GiB de pesos más 0,75 GiB de KV en fp16 a 8.192 tokens, total 57,62 GiB (sin contar el estado de atención lineal).
- No cabe en GPU de 24 GB ni de 36 GB según la tabla del autor.
- Cabe en una Strix Halo de 128 GB (pool HIP medido de 107,87 GiB).
- GPU recomendadas: no especificadas en la información; por tamaño, requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- No hay GGUF ni cuantizaciones en el repositorio, por lo que no se puede reducir el footprint sin cuantizar por cuenta propia.
- Opciones de despliegue: transformers, vLLM y SGLang con safetensors; TensorFold para ROCm, MLX y MPS está en pull requests abiertas y el autor reconoce que ningún checkpoint ha generado tokens todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizaciones | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct-Qwencoin | 30,53B (MoE) | no disponible | apache-2.0 | solo bfloat16 | safetensors, doble indice |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30,53B (MoE) | no disponible | apache-2.0 | multiples (no detalladas aqui) | safetensors, GGUF en el repo original |
| Otros derivados de Qwen3-Coder | no disponible | no disponible | apache-2.0 | variable | variable |

La comparación con alternativas de la misma categoría (por ejemplo, otros modelos de código de 30B como CodeLlama-34B o DeepSeek-Coder-V2) no está disponible en la información proporcionada; no se aportan datos de rendimiento que permitan comparar.

## Limitaciones y advertencias

- El autor declara explícitamente que los loaders TensorFold para ROCm, MLX y MPS están en pull requests abiertas y que "ningún token se ha generado desde ningún checkpoint", por lo que la funcionalidad más allá de transformers/vLLM/SGLang no está validada.
- Los circuitos añadidos no tienen un manifiesto (`qwencoin-circuits.json`) en el repositorio; el autor indica que el modo de circuitos está "pending bake".
- El shard de circuitos no está cuantizado y el autor advierte que cuantizarlo rompería el consenso bit-exacto, lo que limita el despliegue en hardware modesto.
- No hay datos de sesgos, alucinación ni evaluación de calidad en la información disponible; esos riesgos deben evaluarse sobre el modelo base Qwen3-Coder.
- La licencia apache-2.0 se preserva del upstream, pero el autor no detalla términos adicionales de uso aceptable para los circuitos añadidos.
- El repositorio tiene 0 likes y 1.649 descargas, lo que sugiere adopción limitada y poca validación comunitaria.
- El nombre y la descripción del proyecto ("QwenCoin fleet") no aclaran la finalidad práctica de los circuitos de consenso; conviene tratarlo como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
