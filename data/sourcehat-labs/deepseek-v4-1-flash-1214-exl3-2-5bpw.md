# SourceHat-Labs/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw es una cuantizacion mixta en formato EXL3 (ExLlamaV3) del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por SourceHat-Labs. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 91.743.270.482 parametros en los pesos completos segun los metadatos del Hub. La cuantizacion reduce el tronco a una tasa declarada de 2,5 bits por peso en el convertidor, con expertos enrutados a 2,45 bits antes de overhead de empaquetado, y se distribuye en 31 ficheros safetensors que suman 183.591.661.524 bytes (170,98 GiB).

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran tamano en hardware de consumo o en nodos multi-GPU moderados, a costa de una perdida de precision controlada por capas. El autor documenta una verificacion de layout de tensores y hashes de shards, ademas de un smoke test privado en 3 GPUs de 64 GiB con texto corto, llamadas a herramientas en paralelo y recuperacion con 18.649 tokens de prompt. La licencia es MIT, heredada del modelo original.

No se dispone de informacion publicada sobre idiomas soportados, longitud de contexto oficial ni resultados de benchmarks comparativos en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tags del Hub; detalles internos no disponibles |
| Parametros totales | 91.743.270.482 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el smoke test verifico recuperacion a 18.649 tokens de prompt) |
| Tipos de cuantizacion | EXL3 mixta: 2,45 bits en expertos enrutados (2 y 3 bits por bloques), 6 bits en atencion y expertos compartidos, 8 bits en compresores KV compartidos, BF16 en cabecera de salida y proyecciones pequenas de indexer, 4 bits en borrador DSpark, 8 bits en proyecciones Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (31 ficheros, 170,98 GiB), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE identificado en los tags como `deepseek_v41`, con expertos enrutados y expertos compartidos diferenciados en la receta de cuantizacion. La cuantizacion EXL3 aplica precision mixta por bloques: los expertos enrutados usan 2 bits en los bloques 1-6, 8, 24-37 y 39, y 3 bits en los bloques 0, 7, 9-23 y 38; la mayoria de proyecciones de atencion y expertos compartidos usan 6 bits; los compresores KV compartidos usan 8 bits; las proyecciones pequenas de indexer key se mantienen en BF16; la cabecera de salida conserva BF16 original; el borrador DSpark usa 4 bits; y Engram usa proyecciones de 8 bits con tablas FP8 sin modificar que se descargan por separado del release fijado 1214.

La calibracion se realizo con 128 secuencias de 2.048 tokens. El autor indica que la conversion solo cambia la precision de los pesos y que no se aplico fine-tuning ni edicion de comportamiento. El mapa exacto de capas esta en `quant-recipe.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. El borrador DSpark actua como mecanismo de decodificacion especulativa: en el smoke test acepto 115 de 130 tokens propuestos.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y el tag `conversational`.
- Soporte de llamadas a herramientas en paralelo, verificado en el smoke test privado junto con continuacion de conversacion.
- Recuperacion de informacion en contextos largos: el smoke test verifico recuperacion con 18.649 tokens de prompt.
- Decodificacion especulativa mediante borrador DSpark (115 de 130 tokens aceptados en la panel de prueba).
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada. El autor indica explicitamente que es un release de texto y que el smoke acotado no cualifica vision ni contexto maximo.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas en paralelo, util para consultar APIs de pedidos o CRM dentro de un mismo turno; el smoke test confirma soporte de tool calling paralelo.
- Generacion de codigo asistida con recuperacion de repositorio: la verificacion de recuperacion a 18.649 tokens de prompt permite indexar fragmentos de codigo y documentacion en el contexto de una consulta, aunque el contexto maximo oficial no esta publicado.
- Despliegue en nodos multi-GPU moderados: con 170,98 GiB de pesos mas las tablas Engram separadas (189,13 GiB en dos shards), el modelo cabe en 3 GPUs de 64 GiB, como demuestra el smoke test del autor, lo que lo hace viable en estaciones de trabajo con A100 80GB o H100.
- Agentes con razonamiento multi-paso: el soporte de tool calling paralelo y continuacion de conversacion lo hace adecuado para pipelines de agentes que encadenan busquedas y ejecucion de funciones.
- Servicio de chat de bajo coste por token: la cuantizacion a 2,5 bits reduce el ancho de banda de memoria y el coste de VRAM frente al BF16 original, util en entornos con presupuesto de GPU limitado.
- Evaluacion e investigacion de cuantizacion extrema: el release incluye `quant-recipe.json` y `RELEASE-VERIFICATION.json`, lo que permite reproducir el mapa de precision por capa y comparar calidad frente al checkpoint BF16 en tareas de texto.
- Prototipado de inferencia especulativa: el borrador DSpark a 4 bits permite medir tasas de aceptacion en cargas reales antes de invertir en el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es el smoke test privado en 3 GPUs de 64 GiB: texto corto, llamadas a herramientas en paralelo, continuacion y recuperacion a 18.649 tokens de prompt, con 115 de 130 tokens aceptados por el borrador DSpark.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 170,98 GiB; hay que anadir las tablas Engram FP8 descargadas por separado (189,13 GiB en dos shards del release 1214) y el overhead de cache KV y activaciones. El autor verifico el modelo en 3 GPUs de 64 GiB, lo que sugiere un minimo practico de 192 GiB de VRAM agregada.
- GPU recomendadas: 3 x A100 80GB, 3 x H100 80GB o 3 x GPU de 64 GiB como las usadas en el smoke test. No cabe en una unica GPU de 80 GiB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere configuracion multi-GPU o descarga por capas con offload, no verificada en la documentacion.
- Opciones de despliegue: ExLlamaV3 (libreria `exllamav3`) con un build de AmpWeave que soporte el formato de prompt 1214, pasando `--model-dir`, `--engram-dir` y `--prompt-1214`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que el smoke acotado no cualifica rendimiento comparativo de serving.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion posible es frente al checkpoint original deepseek-ai/DeepSeek-V4.1-Flash-1214 en BF16, del que este release es una cuantizacion:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw | 91.743.270.482 (pesos completos) | no disponible | MIT | safetensors EXL3, 170,98 GiB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (BF16) | 91.743.270.482 | no disponible | MIT | safetensors BF16, mas tablas Engram FP8 |

## Limitaciones y advertencias

- La cuantizacion a 2,45 bits en expertos enrutados puede degradar la calidad frente al BF16 original; el autor no publica evaluaciones comparativas de calidad.
- El release es solo de texto: no se cualifica vision, contexto maximo ni rendimiento comparativo de serving.
- Requiere descargar por separado dos shards Engram del release 1214 fijado en `8108c1f477ea`; las tablas antiguas 1017 no son sustitutas y el modelo no funciona sin ellas.
- Requiere un build de AmpWeave con soporte del formato de prompt 1214 y el flag `--prompt-1214`; no hay soporte documentado en otros motores de inferencia.
- La calibracion se hizo con solo 128 secuencias de 2.048 tokens, lo que puede sesgar la precision en dominios alejados de esa distribucion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la model card del modelo base para atribucion y condiciones adicionales.
- El smoke test fue privado y acotado; no constituye una validacion de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision fijada del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Model card del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/8108c1f477ea07125394e8be834696f6f9b13cfe/README.md
- Receta de cuantizacion: quant-recipe.json (en el repositorio del modelo)
- Verificacion del release: RELEASE-VERIFICATION.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
