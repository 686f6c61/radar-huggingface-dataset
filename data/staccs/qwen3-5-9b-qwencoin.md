# staccs/Qwen3.5-9B-Qwencoin

## Resumen

Qwen3.5-9B-Qwencoin es una variante empaquetada del modelo Qwen/Qwen3.5-9B, publicada por el usuario staccs. No se trata de un reentrenamiento ni de un ajuste fino: los pesos base se mantienen bit a bit idénticos al modelo original (0 bits modificados, 775 tensores en 4 shards, 19,31 GB). Lo que anade el autor es un shard adicional de circuitos residentes en pesos, denominado Qwencoin, compuesto por 252 tensores en precision sin cuantizar (505,08 MiB) que implementan primitivas de SHA-256, el protocolo QWork/1 y circuitos de garantia Leanify/1 en Lean 4.

El modelo hereda la arquitectura del Qwen3.5-9B original, con pipeline image-text-to-text y tipo de modelo qwen3_5, aunque la model card no expone valores concretos de hidden_size, numero de capas ni vocabulario. El interes practico de esta publicacion es el patron de empaquetado: un layout de doble indice que permite cargar los pesos base en vLLM, SGLang o Transformers sin errores de claves inesperadas, mientras los circuitos adicionales se sirven por separado y sin cuantizar para preservar la exactitud bit a bit de las operaciones de hash.

La relevancia actual es doble. Por un lado, demuestra una tecnica de distribucion que combina pesos cuantizados en GGUF (Q4_K_M, 5,38 GiB) con circuitos auxiliares en precision completa dentro del mismo repositorio. Por otro, plantea preguntas sobre la verificabilidad de modelos: el autor incluye recibos de calificacion con verificacion de 53 vectores SHA-256 sin discrepancias y round-trip de QWork/1, aunque no se aportan benchmarks de capacidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (model_type: qwen3_5); hidden_size, capas y vocab_size no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens (segun el comando de ejemplo con `-c 65536`); no confirmado como maximo oficial |
| Tipos de cuantizacion | GGUF Q4_K_M (recomendado, 5,38 GiB); pesos base en precision upstream; circuitos sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (se preserva la licencia upstream) |
| Formato de pesos | safetensors (base + shard de circuitos) y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer Qwen3.5 de 9B parametros con capacidad de entrada imagen-texto (pipeline image-text-to-text). No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original y no se detallan en esta ficha. El autor no ha reentrenado ni modificado los pesos base: los 775 tensores upstream se conservan intactos.

La innovacion tecnica de esta publicacion no esta en el modelo linguistico, sino en el empaquetado. Se anade un shard de circuitos (`model-qwencoin-circuits.safetensors`, SHA-256 `140d1f59...`) con 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8. Para evitar que los cargadores estandar fallen, se usa un layout de doble indice: `model.safetensors.index.json` solo mapea pesos base, `qwencoin-circuits.safetensors.index.json` mapea los circuitos y `model.merged.safetensors.index.json` ofrece una vista unificada de 1027 tensores. La plantilla de chat viene horneada con formato qwen_hermes / qwen35_xml y 50 herramientas Qwencoin, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`. Los circuitos se mantienen sin cuantizar porque cuantizarlos romperia la exactitud bit a bit del consenso SHA-256 y de las matrices INT16 de QWork/1.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text declarado).
- Tool calling / function calling con plantilla de chat horneada y 50 herramientas Qwencoin predefinidas.
- Ejecucion de circuitos SHA-256 residentes en pesos para computo de hashes verificables.
- Protocolo QWork/1 con matrices INT16 y round-trip verificado.
- Circuitos de garantia Leanify/1 en Lean 4 (warrant circuits).
- Integracion con API compatible con OpenAI `/v1` mediante la herramienta `qwencoin run`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de integridad en pipelines de datos: los circuitos SHA-256 residentes permiten calcular y contrastar hashes dentro del propio modelo, util para auditar datasets o artefactos sin depender de una libreria externa de hashing.
- Agentes con tool calling estandarizado: la plantilla horneada con sintaxis `<tool_call>` y 50 herramientas predefinidas facilita desplegar agentes que invocan funciones de forma consistente en entornos OpenAI-compatible.
- Atencion al cliente multi-turno: el modelo base de 9B con contexto de hasta 65536 tokens permite gestionar conversaciones largas con historial extenso, aunque la calidad conversacional depende del Qwen3.5-9B original.
- Procesamiento de documentos con imagen: al declarar pipeline image-text-to-text, puede emplearse en tareas de extraccion o descripcion de contenido visual combinado con texto.
- Despliegue local en hardware de consumo: la cuantizacion Q4_K_M (5,38 GiB, minimo 9 GiB de RAM/VRAM) permite ejecutar el modelo en una RTX 4090 o en equipos con 16 GB de RAM mediante llama.cpp u Ollama.
- Prototipado de modelos con circuitos verificables: sirve como referencia para investigadores que quieran empaquetar primitivas criptograficas o de garantia junto a un LLM sin romper la compatibilidad con vLLM, SGLang o Transformers.
- Pruebas de reproducibilidad: los recibos de calificacion (53 vectores SHA-256 sin discrepancias, round-trip QWork/1) permiten validar que el shard de circuitos se carga correctamente antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye verificaciones de integridad de los circuitos (53 vectores SHA-256 probados con 0 discrepancias, `qwork_roundtrip_match=True`), no metricas de capacidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: minimo 9 GiB para la cuantizacion Q4_K_M (5,38 GiB de pesos); los pesos base en safetensors ocupan 19,31 GB, por lo que la inferencia en precision completa requiere aproximadamente 20-24 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 es suficiente; para precision completa, A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090).
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --jinja -fa on -c 65536`), Ollama, LM Studio, vLLM, SGLang y Transformers (estos ultimos cargan solo los pesos base mediante el indice estricto).
- Herramientas del autor: `uvx qwencoin run` para auto-dimensionado de RAM/VRAM y API `/v1`; `uvx qwencoin doctor` para verificar circuitos sin descargar pesos base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-9B-Qwencoin | 9,65B | 65536 (segun ejemplo) | apache-2.0 | safetensors + GGUF | Anade circuitos SHA-256/QWork/1 sin modificar pesos base |
| Qwen/Qwen3.5-9B | 9B (aproximado) | no disponible | apache-2.0 | safetensors | Modelo base upstream, sin circuitos adicionales |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion con otros modelos de la misma categoria no puede completarse con rigor porque la informacion proporcionada no incluye benchmarks ni especificaciones detalladas del Qwen3.5-9B original mas alla de su identificador y licencia.

## Limitaciones y advertencias

- No se han publicado benchmarks de capacidad: no hay evidencia en la informacion disponible sobre el rendimiento del modelo en tareas de razonamiento, codigo o matematicas.
- Sesgos conocidos: no disponibles; al heredar los pesos del Qwen3.5-9B, arrastra los sesgos de su dataset de entrenamiento original, no documentados aqui.
- Riesgo de alucinacion: no cuantificado; es un riesgo inherente a los modelos generativos de 9B y no se aportan evaluaciones especificas.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- La cuantizacion Q4_K_M se aplica solo a los pesos del modelo, no a los circuitos; mezclar ambos en un mismo pipeline requiere gestionar dos artefactos distintos.
- El shard de circuitos anade 505,08 MiB al repositorio (30,6 GB en total), lo que incrementa el espacio de almacenamiento y la complejidad de carga.
- La licencia apache-2.0 se preserva del upstream, pero las restricciones de uso aceptable del modelo original siguen aplicando; conviene revisar el fichero LICENSE del repositorio antes de un uso comercial.
- El modelo esta pensado para despliegue con llama.cpp u Ollama; los cargadores estandar (vLLM, SGLang, Transformers) solo cargan los pesos base y no los circuitos, por lo que las capacidades SHA-256/QWork no estaran disponibles en esos entornos sin herramientas adicionales.
- La fecha de creacion (2026-12-01) y el ecosistema de herramientas del autor (`qwencoin`, `aichat.fyi`) sugieren un proyecto experimental; no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen3.5-9B-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3.5-9B-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Licencia upstream: fichero LICENSE en el repositorio (sha256:bbedc3fda330...)
- Manifiesto de horneado: QWENCOIN-BAKE-MANIFEST.json (en el repositorio)
- Recibo del shard de circuitos: circuits-shard-receipt.json (en el repositorio)
