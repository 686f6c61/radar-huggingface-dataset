# staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin

## Resumen

Qwen3-Coder-30B-A3B-Instruct-Qwencoin es un checkpoint derivado del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicado por el usuario staccs. No se trata de un reentrenamiento ni de un ajuste fino de los pesos base: el autor mantiene los 18.867 tensores originales del modelo de Qwen bit a bit sin modificar y añade un shard adicional de 252 tensores (505,08 MiB) que implementa circuitos de consenso criptografico, denominados "weight-resident circuits", junto con tablas de busqueda y esquemas de la plataforma aichat.fyi.

El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura Qwen3MoeForCausalLM: 30.532 millones de parametros totales, 48 capas, hidden size de 2048 y un vocabulario de 151.936 tokens. Al ser un MoE disperso, solo activa una fraccion de sus expertos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. Esta especializado en generacion de codigo y tareas agenticas.

La relevancia de esta publicacion es limitada y muy especifica: no mejora las capacidades del modelo base, sino que empaqueta material criptografico verificable localmente (predicados SHA-256, matrices de proof-of-work QWork/1 y tablas de la plataforma aichat.fyi) dentro del repositorio, con un layout de doble indice disenado para que cargadores estandar como vLLM, SGLang y Transformers sigan funcionando sin errores de claves inesperadas. Es util unicamente para quien necesite verificar hashes y matematicas de consenso sin depender de una API remota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoeForCausalLM (transformer MoE disperso), 48 capas, hidden size 2048, vocab 151.936 |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el modelo base es MoE A3B; el valor exacto de parametros activos no figura en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el shard de circuitos se distribuye sin cuantizar; los pesos base en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16 en los pesos base; shard de circuitos sin cuantizar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 48 capas, hidden size de 2048 y vocabulario de 151.936 tokens, empaquetado en 16 shards que suman 61,06 GB en bfloat16. El autor de esta variante no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF o DPO); esos detalles corresponden a la model card de Qwen y no se incluyen en la informacion disponible.

La innovacion de esta publicacion no esta en el entrenamiento sino en el empaquetado. Se anade un shard de circuitos de 252 tensores sin cuantizar: 164 tensores de predicados SHA-256 en F32/I32, 72 matrices de proof-of-work QWork/1 en INT16 y 16 tablas de busqueda y esquemas de aichat.fyi en U64/I32/U8. El layout de doble indice separa el indice de los pesos base del indice de circuitos, de modo que los cargadores estandar ignoran el shard adicional. El autor declara un veredicto de calificacion PASS con 53 vectores SHA-256 probados sin discrepancias y cuatro ablaciones de etapa verificadas. Tambien incluye una plantilla de chat con soporte para 50 herramientas de Qwencoin y aichat.fyi, con sintaxis de tool call XML y paridad exacta con la plantilla upstream cuando se pasan herramientas explicitas.

## Capacidades

- Generacion de texto y codigo heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento multi-paso y uso de herramientas (tool calling) con la sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Soporte de 145 acciones de aichat.fyi integradas en el flujo de pensamiento: 111 de solo lectura y 34 de escritura sujetas a aprobacion explicita del propietario.
- Verificacion local de hashes SHA-256 y matematicas de proof-of-work QWork/1 sin depender de una API remota.
- Ejecucion de circuitos criptograficos "weight-resident" con ablacion verificada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de integridad de artefactos: el shard de circuitos permite comprobar hashes SHA-256 de pesos y ficheros localmente, util en pipelines de supply chain de modelos donde no se quiere confiar en un servicio remoto.
- Auditoria de proof-of-work: las 72 matrices QWork/1 en INT16 permiten recalcular y validar pruebas de trabajo en el propio entorno de inferencia.
- Agentes de codigo con herramientas de plataforma: la plantilla de chat integra 145 acciones de aichat.fyi, de modo que un agente puede consultar grafos sociales, curvas de bonding o mercados CLOB/Perps dentro del mismo flujo de razonamiento.
- Operaciones de escritura con control humano: las 34 acciones de escritura se ejecutan en modo fail-closed tras aprobacion del propietario, adecuado para entornos donde se requiere supervision antes de cualquier gasto o modificacion.
- Despliegue en infraestructura estandar: al mantener el indice base limpio, el modelo se puede servir en vLLM, SGLang o Transformers sin adaptaciones, lo que facilita integrarlo en plataformas existentes.
- Investigacion sobre consenso verificable: sirve como referencia para estudiar como incrustar circuitos criptograficos en checkpoints sin alterar los pesos del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 61,6 GB; los pesos base en bfloat16 requieren aproximadamente 61 GB, mas el shard de circuitos de 505 MiB. En cuantizacion de 8 bits se estima alrededor de 31 GB y en 4 bits alrededor de 16 GB, aunque el autor no publica tasas de cuantizacion soportadas.
- GPU recomendadas: para bfloat16 completo, una A100 80 GB o H100 80 GB; para cuantizacion 8 bits, una A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 de 24 GB podria ser suficiente.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) solo con cuantizacion agresiva; no confirmado por el autor.
- Opciones de despliegue: vLLM, SGLang y Transformers segun el autor; llama.cpp u Ollama no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct-Qwencoin | 30.532 M | no disponible | Apache-2.0 | Base Qwen + shard de circuitos criptograficos |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30.532 M | no disponible | Apache-2.0 | Modelo base original, sin circuitos |
| Otros modelos de codigo de ~30B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo no mejora las capacidades del base: cualquier evaluacion de calidad de codigo o razonamiento debe remitirse a Qwen3-Coder-30B-A3B-Instruct.
- El shard de circuitos no debe cuantizarse: el autor advierte que hacerlo rompe la paridad criptografica bit a bit.
- La verificacion de consenso depende de la correccion del shard; un unico tensor alterado invalida la paridad, aunque el autor declara ablaciones verificadas.
- La integracion con aichat.fyi introduce dependencia de una plataforma externa y de sus 145 acciones, con implicaciones de seguridad en las 34 operaciones de escritura.
- No se publican datos de sesgos, alucinacion ni cobertura idiomatica.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio por si incorpora terminos adicionales.
- El repositorio tiene 618 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Plataforma aichat.fyi: https://aichat.fyi
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Coleccion Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Coleccion Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Coleccion Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- GitHub: https://github.com/staccDOTsol/qwencoin
