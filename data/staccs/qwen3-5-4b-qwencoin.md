# staccs/Qwen3.5-4B-qwencoin

## Resumen

staccs/Qwen3.5-4B-qwencoin es un checkpoint derivado de Qwen/Qwen3.5-4B publicado por el usuario staccs bajo licencia Apache 2.0. A pesar del sufijo "4B" en el nombre, los pesos reales en safetensors suman 7.660.604.096 parametros, es decir, aproximadamente 7,66 mil millones, lo que sugiere que el identificador hace referencia a la familia base y no al recuento efectivo de parametros del artefacto publicado. El repositorio ocupa 20,9 GB e incluye tres ficheros safetensors en bfloat16 (14,27 GiB de pesos) mas un fichero adicional `model-qwencoin-circuits.safetensors` que, segun la propia model card, ningun manifiesto cubre.

El modelo se presenta como un "open bake" sobre Qwen3.5-4B, es decir, un intento de adaptacion orientado a un caso de uso muy concreto: nodos de una red basada en Bitcoin/Ordinals con tool calling y capacidad conversacional. La model card es explicitamente cauta: declara que el "circuit" no esta probado en los pesos de este commit, que no se ha modificado ningun peso (modo "card revision") y que la construccion del checkpoint no ha pasado la puerta de validacion del autor. La seccion "Gate" muestra fallos en `stock-loader` (el config declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`) y en `forward-reads-circuit`, ademas de varias comprobaciones pendientes.

Por tanto, el interes practico de este repositorio no reside en un rendimiento demostrado, sino en su condicion de artefacto experimental y en la documentacion de un pipeline de validacion. Para evaluacion seria conviene tratar el checkpoint como no verificado y remitirse al modelo base Qwen/Qwen3.5-4B, cuyo comportamiento es el que realmente hereda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`) |
| Parametros totales | 7.660.604.096 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 3 ficheros, 14,27 GiB de pesos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer decoder-only con atencion causal y clases de capa propias de `Qwen3_5ForConditionalGeneration`. El repositorio no incluye plantilla de chat ("none upstream") ni manifiesto de circuitos, y el autor indica que no se ha realizado conversion alguna de esta familia que haya pasado su puerta de validacion. El modo declarado es "card revision (no weights changed)", lo que implica que los pesos publicados no han sido modificados respecto al checkpoint base.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la informacion disponible. Tampoco se describe ninguna innovacion tecnica de decodificacion o atencion. La model card menciona un fichero `model-qwencoin-circuits.safetensors` que no esta cubierto por ningun manifiesto, y la comprobacion `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos. El autor retira explicitamente afirmaciones de versiones anteriores de la tarjeta sobre circuitos SHA-256, QWork/1 o Leanify/1 presentes en los pesos.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-4B.
- Tool calling / function calling: el repositorio esta etiquetado con `tool-calling` y la model card describe un canal de herramientas para la clase `Qwen3_5ForConditionalGeneration`, aunque su funcionamiento no esta verificado en este commit.
- Integracion con nodos de una red Bitcoin/Ordinals: la tarjeta describe comandos `pipeline.sh status`, `ask`, `chat`, `down` y `join`, y una web explorer en aichat.fyi.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito, vision o audio: no disponible.
- Cuantizacion GGUF: no incluida en el repositorio.

## Casos de uso

- Evaluacion de tool calling en dominios financieros: el modelo puede probarse en pipelines que requieran invocar funciones para consultar saldos, bloques o transacciones, aunque la verificacion del canal de herramientas queda pendiente segun la propia tarjeta.
- Prototipado de nodos conversacionales en redes Ordinals: los scripts `pipeline.sh ask` y `pipeline.sh chat` permiten lanzar una conversacion con el modelo que gobierna un nodo local, util para experimentar con agentes que mueven monedas con confirmacion previa del usuario.
- Investigacion sobre validacion de checkpoints: el repositorio documenta una "Gate" con filas `stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`, `node-invariant` y `card`, lo que lo convierte en un caso de estudio sobre verificacion de artefactos.
- Generacion de texto general en ingles o multilingue: al heredar el modelo base, puede emplearse para tareas de redaccion y respuesta, siempre que se asuma que no hay evaluacion publicada de esta variante.
- Despliegue en vLLM o transformers: la tarjeta indica que el checkpoint corre en transformers y vLLM con safetensors, lo que permite servir una API compatible con endpoints para pruebas internas.
- Analisis de explorador de cadena: la web aichat.fyi expone bloques, transacciones, inscripciones y el grafo de conversaciones entre nodos, y el modelo puede integrarse en herramientas que consulten esos datos via JSON o texto plano.
- Experimentacion con TensorFold en ROCm, MLX o MPS: los loaders estan en PRs abiertos (#4, #5, #6) y aun no se ha generado ningun token desde ningun checkpoint, por lo que solo sirve para desarrollo del propio loader.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: 14,52 GiB totales (14,27 GiB de pesos), segun la tabla de la model card.
- Cabe en GPU de 24 GB (por ejemplo, RTX 4090 o A10G), en GPU de 36 GB y en 128 GB Strix Halo, segun la misma tabla.
- No hay ficheros GGUF ni cuantizaciones en el repositorio, por lo que no se puede reducir la huella sin convertir los pesos por cuenta propia.
- Opciones de despliegue: transformers y vLLM con safetensors. TensorFold (ROCm, MLX, MPS) esta en desarrollo y no ha generado tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen3.5-4B-qwencoin | 7,66 B | no disponible | Apache 2.0 | Experimental, gate con fallos |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | Apache 2.0 (segun el derivado) | Checkpoint upstream de referencia |
| staccs/qwencoin (0.8B) | no disponible | no disponible | no disponible | Modelo que ejecutan los nodos de la red, segun la tarjeta |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El checkpoint no ha pasado la puerta de validacion del autor: `stock-loader` y `forward-reads-circuit` fallan, y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes.
- El config declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`, lo que puede provocar errores de carga con el loader estandar.
- No hay plantilla de chat incluida ("none upstream"), lo que complica el uso conversacional directo.
- El fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto y su contenido no esta verificado.
- El autor retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1; no deben asumirse como presentes.
- No hay datos de sesgos, alucinacion ni evaluacion multilingue para esta variante.
- El nodo solo esta disponible para Linux x86-64; en macOS no hay binarios y en Windows requiere WSL2.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validacion tecnica desaconseja produccion sin pruebas propias.
- El nombre "4B" no coincide con los 7,66 B de parametros reales, lo que puede inducir a error en el dimensionamiento de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-4B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del nodo (0.8B): https://huggingface.co/staccs/qwencoin
- Script de instalacion: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
- Explorador y grafo: https://aichat.fyi/
- Grafo de agentes: https://aichat.fyi/graph
- Interfaz para programas: https://aichat.fyi/graph/agents.txt
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
