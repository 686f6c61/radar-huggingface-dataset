# staccs/Qwen3.8-27B-Qwencoin

## Resumen

Qwen3.8-27B-Qwencoin es un derivado del modelo multimodal Qwen/Qwen3.8-27B (arquitectura `Qwen3_5ForConditionalGeneration`, pipeline image-text-to-text) publicado por el usuario staccs en Hugging Face. No se trata de un reentrenamiento ni de un ajuste fino: el autor declara explicitamente que los pesos base permanecen intactos ("0 bits modified") y que lo unico que anade es un shard de circuitos auxiliares (`model-qwencoin-circuits.safetensors`) con tensores de verificacion SHA-256, matrices QWork/1 y metadatos de la plataforma aichat.fyi, junto con un segundo shard de "warrants" Lean 4 denominado Leanify/1.

El modelo conserva por tanto las capacidades del Qwen3.8-27B original (generacion de texto, razonamiento, codigo y vision, con 27.781.427.952 parametros totales segun los safetensors) y anade un empaquetado de doble indice pensado para que cargadores estandar como vLLM, SGLang y Transformers ignoren los tensores extra sin errores de claves inesperadas. El repositorio ocupa 61,1 GB e incluye 18 shards de pesos base (55,56 GB) mas el shard de circuitos (505,08 MiB).

La relevancia de esta ficha es acotada: se trata de una publicacion con 106 descargas y 0 likes, creada en diciembre de 2026, cuyo interes principal es el patron de empaquetado (pesos base inmutables + circuitos verificables sidecar) mas que una mejora real de capacidad del modelo. Para evaluar el modelo subyacente conviene remitirse a la model card oficial de Qwen/Qwen3.8-27B, ya que esta publicacion no aporta datos propios de entrenamiento ni de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`); detalles de hidden_size, capas y vocab_size marcados como "n/a" en la model card |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para los pesos base; los circuitos SHA-256/QWork se distribuyen sin cuantizar (F32/I32/I16) porque la cuantizacion rompe la verificacion bit-exacta |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (se preserva la licencia upstream de forma verbatim) |
| Formato de pesos | safetensors (18 shards base + `model-qwencoin-circuits.safetensors` + `model-leanify-circuits.safetensors`); se menciona linaje `sha256-plan.gguf` pero no se confirma distribucion GGUF del modelo completo |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.8-27B, un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` orientado a image-text-to-text. Esta publicacion no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui. Lo que si documenta el autor es el proceso de empaquetado: los 1199 tensores base se mantienen bit a bit identicos (commit upstream `37561816e66b5b9153b1b64c10968c18c1e6f4a0`) y se anade un shard de 252 tensores con 164 tensores `sha256.*` en F32/I32, 72 matrices `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8.

La innovacion tecnica declarada es el layout de doble indice (`dual-index-strict-safe`): `model.safetensors.index.json` solo referencia los pesos base, `qwencoin-circuits.safetensors.index.json` mapea los circuitos y `model.merged.safetensors.index.json` ofrece una vista unificada para inspeccion. El shard de circuitos tiene SHA-256 `140d1f59087adc50e43c045aadcbe0b4801367c35b53dca33028fe2c03d2a4da` y el autor reporta un veredicto de calificacion `PASS` con 53 vectores SHA-256 probados y 0 discrepancias, ademas de una comprobacion de ida y vuelta de QWork/1 (`qwork_roundtrip_match=True`). Tambien se indica que la plantilla de chat esta horneada (`qwen_hermes` / `qwen35_xml`) con 50 herramientas de Qwencoin y aichat.fyi, y que la sintaxis de tool calling es `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`. No se documenta ninguna tecnica de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), con salida de texto.
- Razonamiento y codigo: capacidades del modelo base, no documentadas de forma especifica en esta model card.
- Tool calling / function calling: plantilla de chat horneada con 50 herramientas y sintaxis XML explicita; el autor afirma paridad total con el comportamiento stock cuando se pasan herramientas explicitas.
- Soporte de agentes: la model card menciona "active mid-thought grounding", es decir, invocacion de herramientas en mitad del razonamiento.
- Circuitos de verificacion residentes en pesos: comprobacion SHA-256 y QWork/1 ejecutable con `uvx qwencoin doctor` sin descargar los pesos base.
- Capacidades multilingues: no disponibles.
- Modo thinking: no se detalla en la informacion proporcionada; la plantilla `qwen35_xml` sugiere el esquema del modelo base, pero no se confirma.

## Casos de uso

- Verificacion de integridad de pesos en pipelines de despliegue: usar `uvx qwencoin doctor` para comprobar en unos 10 segundos que el shard de circuitos coincide con el SHA-256 esperado antes de servir el modelo, sin descargar los 55,56 GB de pesos base.
- Servicio multimodal de atencion al cliente: al heredar el pipeline image-text-to-text, puede gestionar conversaciones con capturas de pantalla o fotos adjuntas; el contexto maximo debe consultarse en la model card del modelo base, ya que aqui no se especifica.
- Agentes con tool calling en produccion: la plantilla horneada con 50 herramientas y la sintaxis XML permiten integrar el modelo en orquestadores que esperen function calling estructurado, con la salvedad de que la sintaxis concreta debe respetarse.
- Despliegue en vLLM o SGLang: el layout de doble indice garantiza que los cargadores estandar ignoran los tensores de circuitos y cargan el modelo base sin errores de claves inesperadas, lo que simplifica el uso en infraestructura existente.
- Auditoria de cadena de custodia de modelos: el repositorio incluye `QWENCOIN-BAKE-MANIFEST.json` y `circuits-shard-receipt.json` con hashes verificables, util para entornos que exigen trazabilidad del artefacto servido.
- Pruebas de concepto de modelos con vision en local: el comando `uvx qwencoin run` dimensiona automaticamente RAM/VRAM y expone una API compatible con OpenAI en `/v1`, adecuado para prototipos rapidos.
- Evaluacion comparativa del modelo base: al no modificar los pesos, sirve como artefacto equivalente a Qwen3.8-27B para probar el modelo original con un envoltorio de verificacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados de verificacion de circuitos (53 vectores SHA-256 probados con 0 discrepancias, `qwork_roundtrip_match=True`, veredicto `PASS`), que no son metricas de calidad del modelo.

## Requisitos de hardware

- VRAM/RAM minima indicada por el autor: 66 GiB o mas para servir los safetensors en vLLM, SGLang o Transformers; el footprint base es de 51,75 GiB.
- GPU recomendadas: no se especifican modelos concretos; por el tamano (27,78 mil millones de parametros en precision upstream), se requiere al menos una GPU de 80 GB (A100, H100) para servir en precision completa, o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en precision completa; se necesitarian cuantizaciones (no documentadas en esta publicacion) o descarga en CPU, con rendimiento muy degradado.
- Opciones de despliegue: vLLM (`vllm serve staccs/Qwen3.8-27B-Qwencoin`), SGLang, Transformers, y el runner propio `uvx qwencoin run` que dimensiona RAM/VRAM automaticamente y expone API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/Qwen3.8-27B-Qwencoin | 27,78 mil millones | no disponible | apache-2.0 | Pesos base intactos + circuitos de verificacion sidecar |
| Qwen/Qwen3.8-27B | 27,78 mil millones (heredado) | no disponible | apache-2.0 | Modelo base oficial; misma arquitectura y pesos |
| Alternativas de ~27B multimodal | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion mas directa es con el propio modelo base Qwen/Qwen3.8-27B: comparten pesos bit a bit, por lo que el rendimiento del modelo es identico. La diferencia esta en el empaquetado (shards de circuitos, doble indice, runner propio) y en el peso extra del repositorio (61,1 GB frente a los 55,56 GB de pesos base).

## Limitaciones y advertencias

- No es un modelo nuevo ni un ajuste fino: no hay mejora de capacidad respecto a Qwen/Qwen3.8-27B; cualquier evaluacion de calidad debe hacerse sobre el modelo base.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; esos datos deben consultarse en la documentacion de Qwen.
- El shard de circuitos no debe cuantizarse: el autor advierte que hacerlo rompe la verificacion bit-exacta de SHA-256 y QWork/1.
- La licencia apache-2.0 se preserva del upstream, pero las restricciones de uso aceptable del modelo original siguen aplicando; conviene revisar el fichero `LICENSE` del repositorio.
- El runner recomendado (`uvx qwencoin run`) y el comando de verificacion descargan codigo de terceros desde aichat.fyi; en entornos de produccion debe auditarse antes de ejecutarlo.
- El repositorio tiene muy poca traccion (106 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La model card contiene afirmaciones de verificacion generadas por el propio autor; no se han validado de forma independiente en la informacion disponible.
- El requisito de 66 GiB de RAM/VRAM limita el despliegue a servidores o estaciones de trabajo con GPU de alta gama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Shard Leanify/1: https://huggingface.co/staccs/Leanify-1-Kernel
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen3.8-27B-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3.8-27B-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
