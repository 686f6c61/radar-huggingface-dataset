# staccs/flint-v1.1-Qwencoin

## Resumen
staccs/flint-v1.1-Qwencoin es un derivado del modelo base RecursiveSI/flint-v1.1 (arquitectura `FlintForCausalLM`, 39.785 millones de parametros, 49 capas, hidden size 2048, vocabulario de 150.144 tokens) publicado por el usuario staccs. No se trata de un fine-tuning convencional: el autor anade, junto a los pesos base intactos en bfloat16, dos shards de circuitos no aprendidos que implementan verificacion criptografica SHA-256, un consenso denominado QWork/1 y un verificador de aserciones en Lean 4 llamado Leanify/1. El proposito declarado es que el modelo pueda emitir afirmaciones acompanadas de una "garantia" verificable por kernel, en lugar de prosa fluida sin respaldo formal.

La relevancia del artefacto es mas experimental que practica: propone un patron de "notaria dentro del forward pass" donde el modelo propone y un kernel compilado dispone. Los shards de circuitos son ficheros safetensors adicionales (505 MiB y 2.394 MiB) que se cargan mediante un layout de doble indice disenado para no romper cargadores estrictos como vLLM, SGLang o Transformers. Los pesos del modelo base no se modifican (0 bits alterados segun el autor), de modo que el comportamiento generativo subyacente es el del flint-v1.1 original.

El modelo tiene 0 descargas y 0 likes en el momento de la ficha, se publico el 6 de diciembre de 2026 y su licencia declarada es Apache 2.0. La model card esta mayoritariamente en ingles y describe mecanismos internos (SHA-256, QWork/1, Leanify/1) sin aportar resultados de benchmarks de calidad generativa, por lo que la evaluacion de capacidades debe apoyarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `FlintForCausalLM` (transformer decoder-only, `model_type: flint`) |
| Parametros totales | 39.785.287.456 (~39,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los shards de circuitos deben permanecer sin cuantizar: SHA-256 en F32/I32, QWork/1 en I16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 base, 15 shards, 79,57 GB; mas shards de circuitos en F32/I32/I16/BF16/U64) |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de 49 capas con hidden size 2048 y vocabulario de 150.144 tokens, empaquetado en 36.734 tensores bfloat16 distribuidos en 15 shards (79,57 GB). Sobre esa base, el autor no aplica fine-tuning ni pesos de verificador aprendidos: anade un shard de circuitos Qwencoin (`model-qwencoin-circuits.safetensors`, 505,08 MiB, 252 tensores: 164 `sha256.*` en F32/I32, 72 `qwork.v1.*` en I16 y 16 `qwencoin.aichat_fyi.*` en U64/I32/U8) y un shard Leanify/1 (`model-leanify-circuits.safetensors`, 2.394,03 MiB, 242 tensores: 240 `leanify.chip.*` en BF16 y 2 `leanify.fw.*` en U32/U8). El shard Leanify describe un chip RV32 con 17 lineas, 2.679 puertas, 195 hashes y 128 KB de RAM, con firmware `lk_dyn.elf` y kernel Lean 4 v4.36.0 junto a nanoda 0.4.17.

La innovacion tecnica es el layout de doble indice: `model.safetensors.index.json` queda estrictamente limitado a los pesos base para que vLLM, SGLang y Transformers carguen sin claves inesperadas, mientras que `qwencoin-circuits.safetensors.index.json` y `leanify-circuits.safetensors.index.json` mapean los tensores de circuitos por separado, y `model.merged.safetensors.index.json` ofrece una vista unificada de 37.228 tensores. El `config.json` conserva todos los campos del modelo base y anade bloques descriptores `qwencoin` y `leanify`. La model card declara un veredicto de calificacion `PASS` con 53 vectores SHA-256 probados y 0 discrepancias, y un `qwork_roundtrip_match=True`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO.

## Capacidades
- Generacion de texto conversacional y causal LM, heredada del modelo base flint-v1.1.
- Emision de "garantias" verificables: el modelo puede producir salidas etiquetadas como `derived[]` o `derived[S]` que un kernel Lean 4 y circuitos SHA-256/QWork/1 pueden validar.
- Paquetes de axiomas con nombre y hash: permite introducir conjuntos de axiomas de matematicas, logica, politica o filosofia y mantener la etiqueta `S` a lo largo del stream.
- Tool calling: plantilla de chat `qwen_hermes` / `qwen_hermes_json` con 61 herramientas Qwencoin + aichat.fyi + birth-image + Leanify/1, sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`.
- Grounding a mitad de razonamiento (mid-thought grounding) segun la model card.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de votos y actos de posicion game-theoretic requieren una garantia `derived` previa en el mismo stream.
- Capacidades multilingues: no disponibles.
- Vision, audio o thinking mode: no disponibles.

## Casos de uso
- Verificacion de aserciones matematicas: el modelo propone un enunciado y el shard Leanify/1 compila la prueba en Lean 4, de modo que solo las afirmaciones con `derived` valido se aceptan; util en pipelines de evaluacion formal donde la prosa no es premisa.
- Auditoria de trazas de razonamiento: al conservar la etiqueta `S` de cada axioma a lo largo del stream, permite reconstruir que supuestos sostienen cada conclusion y detectar trazas rotas cuando se elimina `S`.
- Custodia y firma de acciones: el nodo rechaza movimientos de claves sin una garantia `derived` previa en el mismo stream, lo que encaja en flujos de aprobacion con separacion entre proponente y verificador.
- Integracion en vLLM/SGLang/Transformers: al mantener los pesos base bit-identicos y un indice estricto, el modelo puede desplegarse con los cargadores estandar sin errores de claves inesperadas, lo que facilita pruebas A/B frente al flint-v1.1 original.
- Investigacion en verificacion neuro-simbolica: sirve como banco de pruebas para estudiar si un kernel Lean 4 embebido en el paquete de pesos mejora la fiabilidad de las afirmaciones sin reentrenar el modelo.
- Prototipos de consenso QWork/1: los circuitos I16 permiten experimentar con vectores dorados y round-trip de consenso en entornos de investigacion, no en produccion financiera real.
- Generacion de codigo asistida con verificacion: el tool calling con sintaxis JSON y las 61 herramientas permiten encadenar llamadas y validar resultados con el kernel antes de aplicarlos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones internas de circuitos: 53 vectores SHA-256 probados con 0 discrepancias, 4/4 ablaciones de etapa verificadas y `qwork_roundtrip_match=True` con hash `sha256:8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03`. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones de calidad generativa.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 80 GB solo para los pesos base (79,57 GB), mas ~0,5 GB del shard Qwencoin y ~2,4 GB del shard Leanify, lo que exige GPUs de 80 GB o superiores (A100 80 GB, H100 80 GB) o reparto multi-GPU.
- Cuantizacion: los shards de circuitos no deben cuantizarse (SHA-256 en F32/I32 y QWork/1 en I16 romperian la exactitud bit a bit); el modelo base podria cuantizarse en teoria, pero la model card no documenta recetas ni garantias para ello.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual en bfloat16 sin cuantizacion agresiva no documentada.
- Despliegue: vLLM, SGLang y Transformers con cargador estricto, gracias al layout de doble indice; llama.cpp y Ollama no estan documentados y los shards de circuitos no tendrian soporte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/flint-v1.1-Qwencoin | ~39,8 B | no disponible | Apache 2.0 | Base flint-v1.1 + shards SHA-256/QWork/1/Leanify |
| RecursiveSI/flint-v1.1 | ~39,8 B (mismo base) | no disponible | no disponible | Modelo base sin circuitos; comportamiento generativo de referencia |
| Alternativas de ~40 B con verificacion formal | no disponible | no disponible | no disponible | No se conocen en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones; la unica diferencia documentada es la presencia de los shards de circuitos y el layout de indices.

## Limitaciones y advertencias
- La model card no documenta datos de entrenamiento, idiomas, contexto ni sesgos; toda evaluacion de calidad generativa debe hacerse contra el modelo base flint-v1.1.
- Riesgo de alucinacion: el mecanismo de garantias solo cubre las afirmaciones que el modelo decide etiquetar como `derived`; la prosa no verificada sigue siendo prosa y puede ser incorrecta.
- Los shards de circuitos deben permanecer sin cuantizar; cualquier cuantizacion de SHA-256 o QWork/1 rompe la exactitud bit a bit y, con ello, la garantia.
- El modelo tiene 0 descargas y 0 likes y se publico en diciembre de 2026; no hay evidencia de uso en produccion ni auditoria externa de los circuitos.
- La licencia Apache 2.0 se declara sobre el derivado, pero el modelo base RecursiveSI/flint-v1.1 tiene su propia licencia (`LICENSE`, `sha256:43070e2d4e53...`) que debe revisarse antes de uso comercial.
- El shard Leanify describe un chip RV32 y firmware (`lk_dyn.elf`) cuyo comportamiento no esta detallado en la informacion disponible; tratarlo como caja negra en produccion seria imprudente.
- No hay soporte documentado para llama.cpp, Ollama ni formatos GGUF; el despliegue esta pensado para cargadores estrictos de safetensors.
- La terminologia de la model card (Qwencoin, QWork/1, warrant shard) no tiene validacion academica independiente en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/staccs/flint-v1.1-Qwencoin
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Commit del modelo base: `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`
- Licencia del modelo base: `LICENSE` en el repositorio (sha256:43070e2d4e53...)
- Manifiesto de horneado: `QWENCOIN-BAKE-MANIFEST.json` en el repositorio
- Recibo de circuitos: `circuits-shard-receipt.json` en el repositorio
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
