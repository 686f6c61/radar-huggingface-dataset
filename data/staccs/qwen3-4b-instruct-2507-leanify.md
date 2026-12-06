# staccs/Qwen3-4B-Instruct-2507-Leanify

## Resumen

staccs/Qwen3-4B-Instruct-2507-Leanify es un checkpoint derivado de Qwen/Qwen3-4B-Instruct-2507 en el que el autor (staccs) ha incorporado un "warrant shard" Leanify/1 basado en un kernel Lean 4 compilado. No se trata de un fine-tune convencional: los pesos del modelo base permanecen intactos (0 bits modificados) y el shard añade 242 tensores adicionales (un chip RV32 de 17 capas y firmware del kernel) que actúan como verificador de pasos lógicos, matemáticos o protocolarios. El modelo propone; el kernel Lean 4 dispone.

El interés técnico reside en la separación entre generación y verificación: el modelo puede hablar libremente, pero no puede "promover" una afirmación como derivada salvo que un kernel Lean 4 compilado, fijado a Lean v4.36.0 y nanoda 0.4.17, la haya tipado en el mismo stream. Cada veredicto (derived[], derived[S], admitted[S], reject) queda etiquetado y es replayable sin los pesos que generaron el término.

Con 4.022 millones de parámetros y arquitectura Qwen3ForCausalLM (hidden 2560, 36 capas, vocab 151936), hereda las capacidades del modelo base Qwen3-4B-Instruct-2507 y añade un canal de reclamaciones con tool calling específico (leanify). La licencia es Apache 2.0 y el repo ocupa 10,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only), model_type qwen3, hidden_size 2560, 36 capas, vocab_size 151936 |
| Parametros totales | 4.022.468.096 (base) + shard Leanify de 242 tensores (2.510.316.456 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos base en safetensors; shard en BF16 y U32/U8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (398 tensores base en 3 shards, 8,05 GB; shard Leanify en model-leanify-circuits.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only Qwen3 de 4.022 millones de parámetros con 36 capas y dimensión oculta 2560. Sobre él se "hornea" (bake) un shard Leanify/1 mediante bake/leanify_bake.py, que añade un chip RV32 (17 capas, 2679 dims, 195 cabezas, 42014 unidades FFN, 128 KB de RAM, hidden 1280) y firmware del kernel (lk_dyn.elf, drom_dynamic=True). Cada peso del circuito es un coeficiente exacto multiplicado por una potencia de dos; nada en el verificador es aprendido. Los pesos base no se modifican (0 bits alterados), y el shard se distribuye en un fichero separado con índice dual (model.safetensors.index.json estrictamente limitado a los pesos base, leanify-circuits.safetensors.index.json para los 242 tensores Leanify, y model.merged.safetensors.index.json unificado).

El entrenamiento del modelo base (Qwen3-4B-Instruct-2507) no se detalla en la información proporcionada. La innovación del checkpoint es el canal de reclamaciones: el kernel Lean 4 compilado, con doble oráculo contra Lean v4.36.0 (commit 611c117) y nanoda 0.4.17, tipa los términos en el mismo stream y emite veredictos (derived[], derived[S], admitted[S], reject(rule, idx)). El chat template está horneado (qwen_hermes / qwen_hermes_json) con una herramienta leanify y sintaxis <tool_call>{"name":...,"arguments":...}</tool_call>. Se soporta merge in-stream en checkpoints Qwen3.5 (rv1) mediante vendor/qwenputer/chipformer/rv/merge.py.

## Capacidades

- Generación de texto conversacional heredada de Qwen3-4B-Instruct-2507.
- Verificación de pasos matemáticos, lógicos, protocolarios y filosóficos mediante kernel Lean 4 en el mismo stream.
- Tool calling específico: herramienta leanify con sintaxis <tool_call> y argumentos JSON.
- Canal de reclamaciones con veredictos etiquetados: derived[], derived[S], admitted[S], reject(rule, idx).
- Paquetes de axiomas nombrados y hasheados (filosofía, políticas, estatutos, reglas de protocolo) que se mantienen etiquetados en pasos posteriores.
- Acciones condicionadas a warrant previo (gasto, firma de custodia, gossip de voto, actos de posición en teoría de juegos); el shard no guarda claves.
- Replayabilidad del verificador sin los pesos del modelo generador.
- Merge in-stream en Qwen3.5 (rv1) con especiales <|rv:FAM:p|>.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes citables: en atención al cliente o soporte técnico regulado, cada respuesta puede acompañarse de un veredicto derived[] o derived[S] que actúa como cita verificable, en lugar de un párrafo fluido sin respaldo.
- Auditoría de razonamiento matemático: en pipelines educativos o de evaluación, el modelo propone una demostración y el kernel Lean 4 la tipa o la rechaza, permitiendo filtrar pasos no derivados antes de publicarlos.
- Cumplimiento normativo y políticas: las reglas de una política interna o estatuto entran como conjunto de axiomas S; cualquier paso que dependa de S queda etiquetado derived[S] y se detecta si S se pierde en tokens posteriores (traza rota).
- Acciones financieras con juicio adjunto: gasto o firma de custodia requieren un warrant derived previo en el mismo stream; el nodo se niega a mover sin warrant, lo que permite integrar el modelo en flujos con aprobación explícita.
- Protocolos distribuidos y gossip de voto: actos de posición en teoría de juegos o votación requieren warrant previo, útil en sistemas multiagente donde se necesita trazabilidad de por qué se tomó una acción.
- Investigación en verificación neuro-simbólica: el shard permite estudiar la separación entre proponente (modelo open-weights) y verificador (kernel Lean 4 replayable), con métricas de "reclamaciones retenidas" y retirada de pasos.
- Integración en pipelines de CI/CD para código y especificaciones: el tool calling leanify puede invocarse para validar aserciones o contratos antes de aceptar un cambio, aunque el modelo base no es un modelo de código especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos base ocupan 8,05 GB en safetensors (BF16); el shard Leanify añade 2,39 GiB, total ~10,6 GB en el repo. En BF16 se necesita aproximadamente 8-10 GB de VRAM para el modelo base; el shard debe cargarse según el loader dual-index.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con margen; RTX 4090 (24 GB) puede alojar el conjunto completo en BF16.
- Consumer GPU: sí, en GPUs de 12-24 GB si se carga en BF16; en GPUs de 8 GB sería necesario cuantizar el base (no se documentan cuantizaciones del shard).
- Opciones de despliegue: vLLM, SGLang y Transformers cargan el modelo base con el índice estricto (model.safetensors.index.json) sin fallos de claves inesperadas; el shard Leanify requiere el loader dual-index-strict-safe. También se menciona text-generation-inference en los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3-4B-Instruct-2507-Leanify | 4.022 M + shard 242 tensores | no disponible | Qwen3 + warrant shard Lean 4 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | no disponible en la informacion | Transformer decoder-only instruct | Apache 2.0 | Hugging Face (modelo base) |
| Modelos Qwen3 de mayor tamano (p. ej. 8B/14B) | no disponible | no disponible | Transformer decoder-only | Apache 2.0 | Hugging Face |

La comparativa con alternativas de verificación neuro-simbólica (por ejemplo, integraciones Lean 4 + LLM de otros autores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El shard Leanify no es un fine-tune: no mejora la calidad generativa del modelo base; solo añade verificación de reclamaciones.
- El modelo puede seguir hablando libremente; las afirmaciones no verificadas permanecen sin promover y no deben tratarse como derivadas.
- Riesgo de alucinación heredado del modelo base Qwen3-4B-Instruct-2507; el shard solo cubre los pasos que pasan por el kernel Lean 4.
- El veredicto admitted[S] indica que S se añadió como postulado, no probado; S es una deuda y nunca debe usarse como auto-confianza.
- Si S se pierde en tokens posteriores a un derived[S], la traza se considera rota y el paso no es válido como premisa.
- El shard no guarda claves; las acciones sensibles dependen de que el nodo externo exija el warrant.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card del base Qwen3-4B-Instruct-2507.
- El repo tiene 0 descargas y 0 likes; es un artefacto de investigación sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que el proponente "no es asegurable"; solo el warrant (kernel compilado) es replayable e inspeccionable.
- El soporte de merge in-stream en Qwen3.5 (rv1) es específico y puede no estar disponible en otros modelos HF.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Leanify
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit del base referenciado: cdbee75f17c01a7cc42f958dc650907174af0554
- Lean v4.36.0 (commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9): no se proporciona URL directa en la información disponible
- nanoda 0.4.17: no se proporciona URL directa en la información disponible
- Fichero de licencia del repo: LICENSE (sha256:832dd9e00a68...)
