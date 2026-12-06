# staccs/Qwen3-4B-Instruct-2507-Qwencoin

## Resumen

Qwen3-4B-Instruct-2507-Qwencoin es una distribucion empaquetada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario staccs. No se trata de un reentrenamiento ni de un fine-tuning: los pesos base del transformer (398 tensores, 8,05 GB en bfloat16) se mantienen bit a bit identicos al modelo original, mientras se anade un shard separado de 505 MiB con circuitos de consenso criptografico (SHA-256 y QWork/1) y un verificador Lean 4 (Leanify/1). El objetivo declarado es ofrecer un mecanismo de "garantia" donde las afirmaciones del modelo se acompanan de una traza verificable en lugar de prosa.

La arquitectura subyacente es un transformer denso Qwen3 con 36 capas, hidden size 2560 y vocabulario de 151.936 tokens, con aproximadamente 4.022 millones de parametros totales. El modelo base es un instruct de julio de 2025 sin modo thinking, optimizado para conversacion, codigo y tool calling. Sobre el se anaden 252 tensores de circuitos (164 de SHA-256 en F32/I32, 72 de QWork/1 en I16 y 16 de aichat.fyi en U64/I32/U8) que no participan en la generacion de texto sino que actuan como verificadores deterministas.

La relevancia practica es limitada pero conceptualmente interesante: propone separar al "proponente" (el LLM) del "verificador" (un kernel Lean 4 compilado junto a circuitos SHA-256 bit-exactos), de modo que las acciones sensibles (firmas de custodia, gasto, votos) requieran una garantia previa registrada en el mismo stream. El repositorio es compatible con cargadores estandar (vLLM, SGLang, Transformers) gracias a un layout de doble indice que aisla los tensores base de los circuitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3ForCausalLM (36 capas, hidden size 2560) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | safetensors bfloat16 para pesos base; circuitos sin cuantizar (F32/I32/I16/U64/U8); se menciona GGUF/llama.cpp en tags |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (doble indice), GGUF mencionado en tags |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 36 capas con hidden size 2560 y vocabulario de 151.936 tokens, entrenado por Alibaba Qwen. El autor de esta distribucion no ha realizado entrenamiento ni fine-tuning: los 398 tensores base (8,05 GB en bfloat16) se conservan sin modificacion alguna, lo que garantiza compatibilidad con cargadores estandar (vLLM, SGLang, Transformers) sin errores de claves inesperadas.

La innovacion de este empaquetado es la incorporacion de un shard de circuitos (model-qwencoin-circuits.safetensors, 529.619.912 bytes, SHA-256 140d1f59...) que contiene 252 tensores con circuitos de consenso SHA-256 y QWork/1, ademas de herramientas aichat.fyi. Estos circuitos no forman parte del forward pass del LLM: actuan como verificadores deterministas que operan junto al modelo. El sistema se completa con un verificador Lean 4 (version 4.36.0 + nanoda 0.4.17) que valida las garantias. El layout de doble indice (model.safetensors.index.json y qwencoin-circuits.safetensors.index.json) permite cargar solo los pesos base con herramientas estandar, mientras que un tercer indice merged facilita la inspeccion unificada. El chat template esta integrado con 50 herramientas Qwencoin y aichat.fyi, usando la sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento, generacion de codigo y matematicas propias del modelo base.
- Tool calling / function calling mediante el chat template integrado con 50 herramientas declaradas.
- Soporte de agentes con grounding intermedio durante el razonamiento (active mid-thought grounding).
- Sistema de "garantias" (warrants): las afirmaciones del modelo se acompanan de una traza verificable (derived[] o derived[S]) en lugar de prosa.
- Paquetes de axiomas nombrados y hasheados (matematicas, logica, politica, teorias filosoficas) que se mantienen etiquetados en el stream.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de votos y actos de posicion game-theoretic requieren una garantia previa en el mismo stream.
- Verificacion bit-exacta de SHA-256 y consenso QWork/1 mediante circuitos residentes en pesos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de afirmaciones en asistentes conversacionales: cuando el modelo responde, la respuesta puede acompanarse de una traza derived[] verificable por el kernel Lean 4, permitiendo citar la salida con una garantia formal en lugar de confiar en la prosa.
- Sistemas de custodia con firma controlada: cualquier operacion de firma requiere una garantia previa registrada en el stream; el nodo se niega a mover claves sin el warrant correspondiente, lo que encaja en flujos de custodia de activos digitales.
- Integracion de paquetes de axiomas en dominios regulados: permite cargar conjuntos de axiomas nombrados y hasheados (por ejemplo, normativa fiscal o politica) y verificar que una derivacion mantiene la etiqueta del conjunto S a lo largo del stream.
- Verificacion criptografica de integridad en pipelines de datos: los circuitos SHA-256 residentes en pesos permiten reconstruir hashes bit-exactos (se reportan 53 vectores probados sin discrepancias), util en entornos donde se necesita garantia de integridad sin depender de librerias externas.
- Investigacion en separacion proponente/verificador: el diseno permite estudiar como un LLM open-weights se combina con un kernel Lean 4 compilado para producir garantias formales, con interes en verificacion de razonamiento y agentes seguros.
- Prototipos de consenso QWork/1: el shard incluye matrices INT16 de QWork/1 con vectores golden y round-trip verificado, util para experimentar con mecanicas de consenso en entornos de investigacion.
- Despliegue estandar de Qwen3-4B-Instruct-2507: al mantener los pesos base intactos, el repositorio sirve tambien como distribucion normal del modelo base en vLLM, SGLang o Transformers, sin coste adicional de rendimiento en la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta resultados de cualificacion de los circuitos: 53 vectores SHA-256 probados con 0 discrepancias, round-trip de QWork/1 con match (sha256:8f53884f...) y verificacion de ablaciones en 4/4 etapas. No hay datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento del LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos base en bfloat16 ocupan 8,05 GB; el shard de circuitos anade 505 MiB, por lo que se necesita aproximadamente 9-10 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: A100, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) caben con holgura en bfloat16.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizacion a 8 bits, potencialmente en GPUs de 12-16 GB; en 4 bits podria caber en 8 GB, aunque los circuitos deben permanecer sin cuantizar para preservar la verificacion bit-exacta.
- Opciones de despliegue: vLLM, SGLang, Transformers (carga estandar mediante model.safetensors.index.json); llama.cpp y GGUF aparecen en los tags, aunque la cuantizacion de los circuitos rompe el consenso segun el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Qwencoin | 4,02 B | no disponible | Apache 2.0 | Base Qwen3 + circuitos de verificacion |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | Apache 2.0 | LLM instruct denso estandar |
| Otros modelos de 4 B | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo base, del que este repositorio hereda todas las capacidades de generacion. Frente a el, la diferencia es el shard de circuitos y el sistema de garantias, que anaden 505 MiB y un verificador Lean 4. No se dispone de datos de rendimiento para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no ha sido entrenado ni ajustado: todas las capacidades de generacion provienen del Qwen3-4B-Instruct-2507 original, con sus sesgos y riesgos de alucinacion inherentes.
- El sistema de garantias no elimina la alucinacion del LLM: solo permite verificar afirmaciones que se hayan derivado formalmente; la prosa libre sigue sin ser una premisa valida.
- La cuantizacion de los circuitos SHA-256 o QWork/1 rompe la verificacion bit-exacta, por lo que las versiones GGUF/cuantizadas no preservan el consenso.
- El shard de circuitos no contiene claves: la seguridad de las operaciones de custodia depende de la implementacion del nodo que consume el modelo.
- No se dispone de informacion sobre idiomas soportados ni sobre longitud de contexto especifica de esta distribucion.
- La licencia Apache 2.0 permite uso comercial, pero la verificacion Lean 4 y el consenso QWork/1 son componentes propios del autor sin documentacion externa sobre su robustez en produccion.
- El repositorio tiene 0 likes y 2.333 descargas, lo que sugiere una adopcion limitada y escasa validacion por parte de la comunidad.
- El modelo fue creado en diciembre de 2026 segun los metadatos, fecha posterior al conocimiento disponible; conviene verificar la procedencia y el commit del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit del modelo base: cdbee75f17c01a7cc42f958dc650907174af0554
- Licencia upstream: LICENSE (sha256:832dd9e00a68...)
