# staccs/Qwen4-35B-A3B-Qwencoin

## Resumen

Qwen4-35B-A3B-Qwencoin es una variante del modelo base Qwen/Qwen4-35B-A3B publicada por el usuario staccs en Hugging Face. No se trata de un fine-tuning convencional: el autor mantiene los pesos del modelo base bit a bit intactos (0 bits modificados) y añade, junto a ellos, dos shards de tensores no aprendidos que implementan circuitos de consenso (SHA-256 y QWork/1) y un verificador Lean 4 empaquetado como firmware de un chip RV32 simulado. El objetivo declarado es que las afirmaciones del modelo puedan citarse y verificarse mediante un kernel formal en lugar de aceptarse por fluidez del texto.

La arquitectura subyacente es la del modelo base, un transformer disperso (MoE) identificado como `Qwen4MoeForConditionalGeneration` con `model_type: qwen4_moe`. El repositorio declara 56.823.261.843 parámetros totales según los safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos); esta discrepancia no se resuelve en la información disponible. El contexto, la composición del dataset y los detalles de entrenamiento del modelo base no se detallan en la model card proporcionada.

La relevancia de esta ficha es doble: por un lado, documenta una propuesta poco habitual de "modelo con verificador formal embebido" orientada a trazabilidad y auditoría; por otro, sirve como caso de estudio de empaquetado seguro para cargadores estrictos (vLLM, SGLang, Transformers) mediante índices duales que evitan errores de claves inesperadas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`); detalles de capas y hidden size no disponibles |
| Parametros totales | 56.823.261.843 (safetensors); el nombre indica 35B-A3B, discrepancia no aclarada |
| Parametros activos | 3B segun el nombre del modelo (no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el modelo base; los shards de circuitos (SHA-256, QWork/1, Leanify) se distribuyen sin cuantizar (F32/I32/I16/BF16/U32/U8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards base, 113,65 GB; shard de circuitos de 505,08 MiB; shard Leanify de 2394,03 MiB); índice unificado `model.merged.safetensors.index.json` con 1960 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4. El autor no ha entrenado ni ajustado los pesos: los 1466 tensores del checkpoint upstream (commit `849378c8db0d4537b7c6731738147378729d8920`) se conservan bit a bit. Sobre esa base se añaden dos shards: `model-qwencoin-circuits.safetensors` (252 tensores: 164 de SHA-256 en F32/I32, 72 de QWork/1 en I16 y 16 de un componente `qwencoin.aichat_fyi.*` en U64/I32/U8) y `model-leanify-circuits.safetensors` (242 tensores: 240 `leanify.chip.*` en BF16 más 2 `leanify.fw.*` en U32/U8, que corresponden a firmware de un chip RV32 con 17 niveles, 2679 bits de datos, 195 bits de hash y 128 KB de RAM).

La innovación técnica principal es el empaquetado "dual-index strict-safe": el índice `model.safetensors.index.json` se limita estrictamente a los pesos base, de modo que vLLM, SGLang y Transformers cargan el modelo sin claves inesperadas; los circuitos y el verificador Lean se mapean en índices separados y se combinan en un índice de inspección unificado sin colisiones de nombres. El verificador Leanify/1 usa Lean v4.36.0 y nanoda 0.4.17, y el autor declara cero pesos de verificador aprendidos y cero fine-tuning. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, porque el modelo no ha sido reentrenado.

## Capacidades

- Generación de texto y razonamiento propios del modelo base Qwen4-35B-A3B (no verificados en la información disponible).
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`).
- Emisión de "veredictos de kernel": tokens `derived[]` o `derived[S]` que actúan como premisas citables, con el conjunto de axiomas `S` preservado en la etiqueta.
- Paquetes de axiomas nombrados y hasheados para matemáticas, lógica, políticas y teorías filosóficas.
- Acciones condicionadas a garantía previa: gasto, firma de custodia, gossip de voto y actos de posición en teoría de juegos requieren un `derived` previo en el mismo flujo; el shard no contiene claves.
- Verificación bit-exacta SHA-256 y consenso QWork/1 dentro del propio forward pass.
- Verificación formal en Lean 4 mediante el shard Leanify/1 (kernel compilado, no aprendido).
- Soporte declarado de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente; el mecanismo de warrants encadenados sugiere flujos multi-paso auditables.
- Capacidades multilingües: no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Auditoría de aserciones matemáticas: el modelo puede emitir un `derived[S]` respaldado por el kernel Lean 4, de modo que un revisor humano verifica el veredicto en lugar de confiar en la prosa; adecuado para documentación técnica con requisitos de trazabilidad.
- Cumplimiento normativo y políticas internas: los conjuntos de axiomas hasheados permiten fijar reglas de negocio y comprobar que cada decisión del modelo cita el conjunto correcto, lo que facilita auditorías regulatorias.
- Custodia y firma de operaciones: en flujos donde una acción (por ejemplo, firmar una transacción) exige un warrant previo en el mismo stream, el nodo puede rechazar la acción si falta la garantía, reduciendo el riesgo de ejecuciones no autorizadas.
- Sistemas de votación o gobernanza: el gossip de voto condicionado a un `derived` previo permite construir registros verificables de por qué se emitió cada voto, útil en DAOs o procesos de gobernanza distribuida.
- Investigación en verificación formal aplicada a LLM: el repositorio sirve como banco de pruebas para estudiar cómo integrar kernels Lean y circuitos de hash en el pipeline de inferencia sin romper cargadores estándar.
- Despliegue en infraestructura existente: gracias al índice dual strict-safe, el modelo base puede servirse con vLLM o SGLang sin modificaciones, y los shards de circuitos añadirse como capa de auditoría separada.
- Docencia y divulgación: el contraste entre "prosa fluida" y "veredicto de kernel" es un ejemplo didáctico de por qué la confianza en un LLM no debe basarse en el tono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta un "qualification receipt" interno: veredicto de circuito `PASS`, 53 vectores SHA-256 probados con 0 discrepancias, 4/4 ablaciones de etapa verificadas y coincidencia de ida y vuelta de QWork/1 (`qwork_roundtrip_match=True`). No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el repositorio ocupa 116,7 GB en total; los pesos base suman 113,65 GB en 33 shards, más 505,08 MiB de circuitos y 2394,03 MiB de Leanify.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del checkpoint, un despliegue en precisión original requeriría múltiples aceleradores de gama alta (A100/H100) o cuantización agresiva.
- ¿Cabe en GPU de consumo? No hay datos oficiales; con 56,8B parámetros totales y pesos en el rango de 113 GB, no cabría en una sola GPU de consumo sin cuantización.
- Opciones de despliegue: vLLM, SGLang y Transformers están declarados como compatibles con el cargador estricto gracias al índice dual. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Qwencoin (este) | 56,8B totales (nombre: 35B-A3B) | no disponible | Apache 2.0 | Base Qwen4 más circuitos SHA-256/QWork/1 y verificador Lean 4 |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B según nombre | no disponible | Apache 2.0 | Sin shards de verificación; mismo rendimiento de generación |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada modelos comparables con verificación formal embebida |

## Limitaciones y advertencias

- Los shards de circuitos y Leanify no son pesos aprendidos: no mejoran la calidad de generación del modelo base, solo añaden un canal de verificación.
- El modelo base se distribuye sin plantilla de chat (`Chat Template: None in upstream checkpoint`), por lo que el uso conversacional requiere aportar una plantilla propia.
- La discrepancia entre el nombre (35B-A3B) y el recuento real de safetensors (56,8B) no está explicada y debe verificarse antes de dimensionar infraestructura.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; el mecanismo de warrants mitiga la confianza injustificada en prosa, pero no elimina errores del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los componentes Lean ni sobre el firmware empaquetado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-06), lo que indica ausencia de validación comunitaria.
- El shard Leanify declara un chip RV32 con 128 KB de RAM y un kernel Lean concreto; cambios de versión de Lean o nanoda pueden romper la reproducibilidad de los veredictos.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base citado: `849378c8db0d4537b7c6731738147378729d8920`
- Lean 4: https://lean-lang.org/
- nanoda (verificador Lean): no disponible en la información proporcionada
- Repositorio del empaquetador `qwencoin-universal-baker`: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
