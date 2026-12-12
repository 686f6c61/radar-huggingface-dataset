# TeamIDE/Qwen4-35B-A3B-Pantheon-K80

## Resumen

Qwen4-35B-A3B-Pantheon-K80 es una distribucion cuantizada del modelo Qwen4-35B-A3B de Qwen (Alibaba Cloud), preparada por TeamIDE para su uso con Pantheon Local en equipos con GPUs NVIDIA Tesla K80. No se trata de un fine-tune ni de una modificacion de pesos: la model card indica que los tensores Q8_0 coinciden byte a byte con el GGUF Q8_0 publicado por ggml-org, y que el unico procesamiento adicional es la codificacion en formato propietario `.ingot` (compresion exacta y reversible). El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos, segun se deduce de la nomenclatura A3B.

La relevancia de este artefacto es de infraestructura mas que de modelado: demuestra un despliegue funcional de un MoE de 35B en hardware Maxwell de 2015 (Tesla K80), un escenario tradicionalmente descartado por falta de soporte de kernels modernos. El autor reporta 20,4 tok/s en decodificacion a contexto de 8k con seis K80 (tres placas), y soporte de contexto de hasta 1M tokens con KV en Q8 sobre el mismo hardware. El repositorio ocupa 54,7 GB y contiene dos ficheros `.ingot` correspondientes al trunk y al shard del "engram".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 35.000 millones (inferido del nombre del modelo base) |
| Parametros activos | 3.000 millones (inferido del sufijo A3B) |
| Longitud de contexto | Hasta 1M tokens con KV en Q8 sobre 6 K80 (segun el autor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (unica incluida en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF Q8_0 empaquetado en contenedor `.ingot` (decodificable bit a bit a GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos, con 35B parametros totales y 3B activos por token. La model card de esta distribucion no aporta informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card original de Qwen, no incluida en la informacion disponible. Tampoco se detalla la innovacion arquitectonica concreta del modelo base.

La contribucion tecnica de este repositorio es el pipeline de conversion y despliegue: un conversor propio en C (`tools/qwen4exp_convert`) que produce Q8_0 de forma determinista entre maquinas, y un formato `.ingot` de compresion exacta que se decodifica al cargar. El trunk se decodifica en memoria al inicio; el shard del engram se lee tal cual. La capa MTP (multi-token prediction) del modelo base no esta incluida porque Pantheon no la utiliza para este modelo. El despliegue usa paralelismo tensorial en dos etapas: trunk en cuatro GPUs y engram en dos.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; no se documentan evaluaciones especificas en este repositorio.
- Codigo y matematicas: capacidades esperables del modelo base, sin datos de benchmark en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Capacidades especiales: el autor menciona que la capa MTP no se incluye en esta build, por lo que no hay decodificacion especulativa nativa via MTP.
- Contexto largo: soporte declarado de hasta 1M tokens con KV cache en Q8 sobre el hardware objetivo.

## Casos de uso

- Despliegue en infraestructura legacy con K80: organizaciones con servidores de Tesla K80 ya amortizados pueden ejecutar un MoE de 35B en local sin renovar hardware, usando los seis GPUs en tres placas que el autor valida. Es el caso de uso central del artefacto.
- Procesamiento de documentos largos en local: con contexto de hasta 1M tokens y KV en Q8, el modelo puede ingerir expedientes, contratos o corpus tecnicos completos en una sola pasada, util en entornos con requisitos de soberania de datos.
- Asistentes internos air-gapped: al ejecutarse integramente en hardware propio con pesos Apache 2.0, encaja en despliegues sin salida a Internet para equipos de ingenieria o legal.
- Analisis de repositorios de codigo: el contexto extendido permite cargar modulos completos o varios ficheros relacionados; requiere validar previamente la calidad del modelo base en tareas de codigo, no documentada aqui.
- Reproduccion de pipelines de cuantizacion: el conversor determinista y la verificacion byte a byte con el GGUF de ggml-org sirven como referencia para equipos que necesiten auditar procesos de cuantizacion propios.
- Laboratorio de investigacion en hardware antiguo: permite estudiar el comportamiento de un MoE grande bajo latencias altas (139 s de time to first token en un prompt de 10.423 tokens) y throughput bajo, un regimen poco explorado en la literatura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de sistema, medidos por el autor en Pantheon con 6 K80 y un solo usuario:

| Metrica | Valor |
|---|---|
| Decodificacion | ~20,4 tok/s a contexto de 8k |
| Time to first token | 139 s con prompt de 10.423 tokens |
| Hardware | 6 x Tesla K80 (3 placas) |
| Contexto maximo probado | 1M tokens con KV en Q8 |

## Requisitos de hardware

- VRAM: los dos shards GGUF decodificados suman 37,3 GB (trunk) + 21,8 GB (engram) = 59,1 GB en Q8_0; el KV cache en Q8 crece con el contexto y a 1M tokens exige capacidad adicional significativa.
- GPU validadas: 6 x NVIDIA Tesla K80 en 3 placas (12 GB por GPU, 24 GB por placa), repartidas como trunk en 4 GPUs y engram en 2.
- GPU consumer: no cabe en una unica GPU consumer de 24 GB (RTX 4090); el peso Q8_0 supera esa cifra. No hay datos de despliegue en configuraciones consumer.
- Otros aceleradores: no se documenta soporte para A100, H100 u otras GPUs en esta build; el artefacto esta orientado a K80.
- Opciones de despliegue: Pantheon (runtime del autor, repositorio en git.teamide.dev). Los ficheros `.ingot` requieren decodificacion previa; no se indica compatibilidad directa con llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: ~20,4 tok/s de decodificacion y 139 s de TTFT en el escenario medido; no hay datos para otros contextos u otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pantheon-K80 | 35B totales / 3B activos | hasta 1M (KV Q8, 6 K80) | Q8_0 en `.ingot` | Apache 2.0 | Hugging Face (este repo) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF (incluye Q8_0) | Apache 2.0 | Hugging Face |

La diferencia frente al GGUF de ggml-org es de empaquetado y runtime (Ingot + Pantheon), no de pesos: el autor afirma equivalencia byte a byte en los tensores Q8_0 verificados. No se dispone de datos de calidad comparada entre estas variantes.

## Limitaciones y advertencias

- Artefacto de infraestructura, no de modelado: no aporta mejoras de calidad sobre Qwen4-35B-A3B; cualquier evaluacion de capacidades debe hacerse sobre el modelo base.
- Formato propietario: los ficheros `.ingot` requieren Pantheon para decodificarse; no son cargables directamente por llama.cpp, Ollama, vLLM o TGI sin conversion previa.
- Hardware muy especifico: la build esta validada solo en Tesla K80; el rendimiento en otras GPUs no esta documentado y podria no estar soportado.
- Rendimiento bajo: 20,4 tok/s y 139 s de TTFT limitan su uso interactivo; es adecuado para procesamiento por lotes, no para chat en tiempo real.
- Capa MTP excluida: no se dispone de decodificacion especulativa via MTP en esta build.
- Idiomas no declarados: el repositorio no especifica cobertura linguistica; no se puede asumir soporte multilingue sin verificar el modelo base.
- Sesgos y alucinacion: no documentados en esta model card; se heredan los del modelo base, cuya model card no esta incluida en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base enlazada por el autor para confirmar terminos y atribucion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las afirmaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamIDE/Qwen4-35B-A3B-Pantheon-K80
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF Q8_0 de referencia (ggml-org): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime Pantheon: https://git.teamide.dev/David/Pantheon
