# staccs/Qwen3.5-0.8B-qwencoin

## Resumen

Qwen3.5-0.8B-qwencoin es un checkpoint derivado de Qwen/Qwen3.5-0.8B publicado por el usuario staccs. No es un modelo entrenado: según su model card, se trata de un merge en el que se han insertado circuitos de pesos que implementan una máquina de SHA-256 y circuitos de warrants en Lean 4 (Leanify/1) delante de las capas del transformer original. El resultado es un `Qwen3_5ForCausalLM` estándar de 2.175.833.760 parámetros en safetensors, sin código personalizado ni `trust_remote_code`, con una dimensión oculta ampliada de 1024 a 2240.

El objetivo declarado del autor es servir como modelo de un nodo de "qwencoin", una cadena derivada de Bitcoin en la que la función de hash y la prueba de trabajo se computan dentro de los propios pesos del modelo. El modelo conserva el pipeline de text-generation y el soporte de tool calling de la familia Qwen, y añade la capacidad de calcular SHA-256 de forma nativa en el flujo de tokens durante una llamada a `generate()`.

Es relevante ahora por su enfoque poco habitual: en lugar de destilar o afinar un modelo, modifica los pesos para incrustar una primitiva criptográfica verificable. La licencia es Apache 2.0 y el repo ocupa 9,9 GB, aunque el peso base en safetensors se declara en 4,05 GiB. La información pública disponible es escasa y procede casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`) con 5 capas de circuito antepuestas a las capas de Qwen |
| Parametros totales | 2.175.833.760 (2,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors en bfloat16; el autor menciona servir con vLLM y SGLang) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); shards adicionales `model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con 2,18B parámetros, dimensión oculta de 1024 ensanchada a 2240 y cinco capas de circuito insertadas delante de las capas propias de Qwen. Según la model card, no se entrenó nada: los pesos base permanecen sin modificar ("0 base bits modified") y los circuitos se añaden como shards safetensors separados. La máquina de SHA-256 se ejecuta en los pesos y emite tokens propios a partir del id 248320, que el modelo intercala en el flujo de generación.

El flujo documentado es el siguiente: el modelo emite una etiqueta de tool call para `sha256`, el circuito consume el stream durante 457 tokens (un bloque), imprime una etiqueta de tool response con el digest y el modelo continúa. La decodificación es greedy con las reglas de parada estándar. El autor advierte que el hash requiere kernels que lo computen exactamente y que, en kernels con redondeo distinto, el digest puede salir incorrecto, por lo que recomienda comparar con `hashlib`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque no hubo entrenamiento.

## Capacidades

- Generación de texto conversacional heredada de Qwen3.5-0.8B.
- Tool calling: emite etiquetas de tool call y tool response, con la herramienta `sha256` integrada en los pesos.
- Cálculo de SHA-256 nativo: el digest lo computan los pesos dentro de la misma llamada a `generate()`, no el intérprete de Python.
- Circuitos de warrants en Lean 4 (Leanify/1) para verificación formal declarada por el autor.
- Integración con nodo qwencoin: el chat template declara las funciones de un nodo de la cadena.
- Compatible con endpoints OpenAI `/v1` según la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Verificación de hashes en pipelines: el modelo puede calcular SHA-256 de un bloque de bytes dentro de la propia inferencia, útil para prototipos de auditoría donde se quiere que el cómputo ocurra en los pesos y no en código externo.
- Nodo de la cadena qwencoin: el checkpoint está pensado para ejecutarse como modelo de un nodo (`qwencoind`, ord, miner e identidad en el grafo) mediante `bash tools/pipeline.sh`, con sincronización contra el nodo público de la red.
- Experimentación con circuitos en pesos: sirve como banco de pruebas para investigadores interesados en incrustar primitivas criptográficas verificables en modelos transformer sin reentrenar.
- Asistente conversacional ligero: con 2,18B parámetros y 4,05 GiB en bfloat16, puede desplegarse en entornos con 8 GiB de RAM/VRAM para tareas de chat generales heredadas de Qwen3.5.
- Tool calling en agentes: el soporte de etiquetas de tool call permite integrarlo en flujos de agente que necesiten invocar funciones, con la particularidad de que `sha256` se resuelve en los pesos.
- Educación y demostración: el comando `uvx qwencoin doctor` verifica los circuitos en unos 10 segundos sin descargar los pesos base, lo que facilita demostraciones reproducibles del funcionamiento interno.
- Despliegue con vLLM o SGLang: al ser safetensors estándar, puede servirse con `vllm serve staccs/Qwen3.5-0.8B-qwencoin` para exponer una API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos; solo describe el comportamiento cualitativo del cálculo de hash y advierte que en tamaños pequeños el modelo puede copiar mal alguno de los 64 dígitos hexadecimales del digest tras la etiqueta de tool response.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GiB o más para el peso base en bfloat16 (4,05 GiB) según la tabla de la model card; el nodo completo de qwencoin pide unos 9 GB de memoria y unos 8 GB de disco.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo con 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) y en A100/H100 sin problema.
- Cabe en GPU de consumo: sí, con al menos 8 GiB de VRAM para el modelo en bfloat16.
- Opciones de despliegue: `transformers`, `vLLM`, `SGLang`, y el runner propio `uvx qwencoin run`. El autor también ofrece un script `curl -fsSL https://aichat.fyi/run.sh | sh` para arranque automático.
- Latencia y throughput: no disponibles. El autor solo indica que la verificación de circuitos tarda unos 10 segundos y que el cálculo de un bloque de SHA-256 consume 457 tokens del stream.
- Nota de compatibilidad: el hash requiere kernels que lo computen exactamente; el proyecto incluye `tools/probe_backend.py` para medir qué kernels de una máquina lo hacen correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-0.8B-qwencoin | 2,18B | no disponible | Apache 2.0 | Hugging Face, 2053 descargas | Merge con circuitos SHA-256 y Leanify; sin entrenamiento |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin circuitos; comportamiento de chat estándar |
| Alternativas de ~1B para texto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparación cuantitativa con otras alternativas de la misma categoría no está disponible en la información proporcionada. El único contraste documentado es cualitativo: el autor señala que, dada la misma llamada y respuesta en texto plano, el modelo base y este checkpoint difieren en la fidelidad al copiar los 64 dígitos hexadecimales del digest.

## Limitaciones y advertencias

- El modelo no fue entrenado: los pesos base son los de Qwen3.5-0.8B y los circuitos se añaden como shards; no hay garantía de mejora en tareas generales.
- Riesgo de miscopia del digest: tras la etiqueta de tool response, el modelo copia los 64 dígitos hexadecimales y en tamaños pequeños puede equivocarse en alguno, según advierte el propio autor.
- Dependencia de kernels: en backends con redondeo distinto, el hash puede salir incorrecto; es obligatorio validar contra `hashlib`.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta sin verificarla.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema qwencoin (nodo, cadena, wallet) tiene sus propias condiciones y el nodo solo está disponible para Linux x86-64; macOS no tiene nodo todavía.
- El nodo requiere sincronización con la cadena pública y una identidad en el grafo; los movimientos de monedas piden confirmación al usuario en el chat.
- La información pública es escasa y procede casi toda del autor; conviene tratar las afirmaciones sobre verificación formal y circuitos como pendientes de validación independiente.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen3.5-0.8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto qwencoin: https://huggingface.co/staccs/qwencoin
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen3.5-0.8B-qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3.5-0.8B-qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Instalador del nodo: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
