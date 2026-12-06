# staccs/MiniCPM5-15B-A2.5B-Qwencoin

## Resumen

MiniCPM5-15B-A2.5B-Qwencoin es una variante instrumental del modelo abierto MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario staccs. Se trata de un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, disenado para generacion de texto, contexto largo y tool calling en entornos de borde. La intervencion del autor no modifica ni un bit de los pesos base (precisión bfloat16, 13.269 tensores en 6 shards): lo que anade son dos shards laterales de circuitos no aprendidos.

El primero es un shard de consenso criptografico (`model-qwencoin-circuits.safetensors`, 529.619.912 bytes) con 252 tensores que implementan SHA-256 y un protocolo denominado QWork/1 en precision exacta. El segundo es un shard de garantia formal (`model-leanify-circuits.safetensors`, 2.510.318.232 bytes) con 242 tensores que empaquetan un kernel Lean 4 (version 4.36.0 con nanoda 0.4.17) sobre un chip RV32 emulado. La propuesta conceptual es que las afirmaciones del modelo puedan verificarse mediante un kernel compilado en lugar de aceptarse por fluidez del texto.

El modelo es relevante por su enfoque poco habitual: separa el proponente (el LLM) del verificador (el kernel Lean y los circuitos SHA-256), de modo que la confianza se deposita en la garantia verificable y no en el tono del modelo. La licencia es Apache 2.0, los idiomas declarados son ingles y chino, y el repositorio ocupa 33 GB. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`MiniCPM5MoEForCausalLM`, `model_type: minicpm5_moe`), 28 capas, `hidden_size` 2048, `vocab_size` 130560 |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (aproximado, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los shards de circuitos se distribuyen sin cuantizar: F32/I32, I16, U64/U8, BF16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 en base; shards de circuitos en precision exacta) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de mezcla de expertos con 28 capas, dimension oculta de 2048 y vocabulario de 130.560 tokens, empaquetado como `MiniCPM5MoEForCausalLM`. Los pesos base, 13.269 tensores en 6 shards que suman 30,01 GB en bfloat16, se conservan intactos respecto al modelo original de OpenBMB (commit `7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6`): el autor declara explicitamente cero bits modificados y compatibilidad con cargadores estrictos de vLLM, SGLang y Transformers.

Sobre esa base se anaden dos shards no aprendidos. El shard Qwencoin contiene 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8, con un SHA-256 de shard `140d1f59...`. El shard Leanify contiene 240 tensores `leanify.chip.*` en BF16 y 2 tensores `leanify.fw.*`, con SHA-256 `56f531b0...`. El layout de carga es de doble indice (`model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `leanify-circuits.safetensors.index.json` y un indice unificado `model.merged.safetensors.index.json` con 13.763 tensores). La plantilla de chat esta horneada (`qwen_hermes` / `qwen_hermes_json`) e incluye 61 herramientas Qwencoin, aichat.fyi, birth-image y un canal de afirmaciones Leanify/1, con sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con contexto largo (etiqueta `long-context` en el repositorio, aunque la longitud exacta no esta disponible).
- Tool calling y function calling mediante la plantilla `qwen_hermes_json` y la sintaxis `<tool_call>`.
- Uso de 61 herramientas predefinidas de los ecosistemas Qwencoin, aichat.fyi, birth-image y Leanify/1.
- Afirmaciones citables: cada asercion puede acompanarse de una sentencia de kernel (`derived[]` o `derived[S]`) en lugar de prosa.
- Paquetes de axiomas con nombre y hash para matematicas, logica, politica y teoria filosofica.
- Acciones con garantia previa: gasto, firma de custodia, gossip de voto y actos de posicion game-theoretic requieren una garantia `derived` coincidente en el mismo flujo.
- Verificacion criptografica SHA-256 con precision de bits y consenso QWork/1.
- Verificacion formal de pruebas en Lean 4 mediante el kernel Leanify/1 (Lean 4.36.0, nanoda 0.4.17).
- Orientacion a despliegue en borde y dispositivos (`on-device`, `edge-ai`).

## Casos de uso

- Asistentes citables en atencion al cliente: el modelo puede responder con afirmaciones respaldadas por sentencias de kernel (`derived[]`), de modo que cada respuesta sea auditable en lugar de aceptarse por confianza en el tono.
- Verificacion de pruebas matematicas y logicas: integrado en un flujo de trabajo Lean 4, el shard Leanify permite comprobar si una proposicion se deriva de un conjunto de axiomas nombrado y hasheado antes de publicarla.
- Auditoria de integridad en pipelines de datos: los tensores SHA-256 residentes en pesos permiten calcular y contrastar hashes de vectores de entrada sin depender de librerias externas, util para pipelines que exigen verificacion criptografica end-to-end.
- Agentes con control de acciones sensibles: en escenarios de gasto, firma de custodia o gossip de voto, el nodo rechaza ejecutar la accion si no existe una garantia `derived` previa en el mismo flujo, lo que reduce el riesgo de acciones no justificadas.
- Sistemas de consenso distribuido: el protocolo QWork/1 empaquetado en los pesos permite a nodos de borde participar en verificaciones de consenso sin cargar software adicional.
- Despliegue en dispositivos de borde: con 2.500 millones de parametros activos y pesos base en bfloat16, el modelo esta pensado para entornos con recursos limitados (etiquetas `on-device` y `edge-ai`).
- Investigacion en verificacion de LLM: el modelo sirve como banco de pruebas para estudiar la separacion entre proponente y verificador, midiendo cuantas afirmaciones retiene el modelo frente a cuantas retira al no poder garantizarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de cualificacion reportada es interna: el veredicto de cualificacion de circuitos es `PASS`, con 53 vectores SHA-256 probados y 0 discrepancias (un vector de 121 bytes fue rechazado; se verificaron 4 de 4 ablaciones de etapa), y `qwork_roundtrip_match=True` con hash `sha256:8f53884f...`.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos base ocupan 30,01 GB en bfloat16; en cuantizacion de 8 bits quedarian en torno a 15 GB y en 4 bits alrededor de 7,5 GB, aunque no se documentan cuantizaciones oficiales.
- Los shards de circuitos anaden 529,62 MB (Qwencoin) y 2.510,32 MB (Leanify), que deben cargarse junto al modelo si se requiere verificacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una A100 40 GB o H100 encajan en bfloat16, y una RTX 4090 de 24 GB requeriria cuantizacion.
- Cabe en GPU de consumo solo con cuantizacion (por ejemplo, 4 u 8 bits en una RTX 4090 o RTX 3090), aunque el autor no documenta este extremo.
- Opciones de despliegue: el autor declara compatibilidad con cargadores estrictos de vLLM, SGLang y Transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| staccs/MiniCPM5-15B-A2.5B-Qwencoin | 15.002.556.640 | 2.500 millones | no disponible | Apache 2.0 | MoE con circuitos de verificacion SHA-256 y Lean 4 |
| openbmb/MiniCPM5-15B-A2.5B | 15.002.556.640 | 2.500 millones | no disponible | Apache 2.0 (upstream) | MoE base, sin shards de verificacion |
| Modelos MoE de ~15B con ~2,5B activos de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base de OpenBMB, del que esta variante hereda la totalidad de los pesos sin modificacion. Frente a el, la diferencia es la presencia de los shards de circuitos y de la plantilla de chat ampliada, no el rendimiento del modelo en tareas generativas.

## Limitaciones y advertencias

- Los shards de circuitos no son pesos aprendidos: no mejoran la calidad generativa del modelo base, solo anaden capacidades de verificacion.
- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, pese a la etiqueta `long-context`.
- El autor no publica benchmarks de calidad generativa (MMLU, HumanEval, GSM8K u otros), por lo que no es posible evaluar su rendimiento frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- El repositorio incluye terminologia y componentes propios del autor (Qwencoin, QWork/1, Leanify/1, aichat.fyi, birth-image) sin especificacion publica detallada; conviene auditar los shards antes de usarlos en produccion.
- Aunque la licencia es Apache 2.0, el autor indica que se preserva la licencia upstream; conviene verificar los terminos del modelo base de OpenBMB.
- La cuantizacion de los shards de circuitos rompe la verificacion bit-exacta, segun advierte el propio autor; deben mantenerse en su precision original.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica; el mecanismo de garantias mitiga afirmaciones no verificadas, pero no elimina el riesgo en texto libre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/MiniCPM5-15B-A2.5B-Qwencoin
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Commit del modelo base: `7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6`
