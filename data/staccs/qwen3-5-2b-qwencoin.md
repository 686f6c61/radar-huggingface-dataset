# staccs/Qwen3.5-2B-qwencoin

## Resumen

Qwen3.5-2B-qwencoin es un repositorio de Hugging Face publicado por el usuario staccs que se presenta como un "open bake" (un ajuste o derivado abierto) del modelo base Qwen/Qwen3.5-2B de Alibaba. El autor declara explicitamente que el repositorio no contiene pesos modificados respecto al checkpoint base: el estado declarado es "full-precision only" y el modo es "card revision (no weights changed)". Se trata, por tanto, de una ficha de model card con metadatos orientados a un proyecto de cadena de bloques (bitcoin, ordinals, tool-calling) mas que de un modelo con entrenamiento propio verificado.

El modelo base pertenece a la familia Qwen3.5, con arquitectura transformer densa y un tamano nominal de 2B parametros. El checkpoint real en safetensors suma 3.973.601.632 parametros (aproximadamente 4B), lo que sugiere que el nombre comercial "2B" no coincide con el recuento de tensores del repositorio. El contexto, los idiomas y las capacidades concretas del modelo base no estan documentados en la informacion disponible.

La relevancia de esta ficha es limitada y sobre todo critica: el propio autor reconoce en la model card que la "bake" no ha pasado su puerta de verificacion (gate), que no hay manifiesto de circuitos, que el loader estandar falla por un desajuste entre `Qwen3_5ForConditionalGeneration` y `Qwen3_5ForCausalLM`, y que las afirmaciones de versiones anteriores de la card han sido retiradas. Para un desarrollador, esto significa que el repositorio no debe tratarse como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (`model_type: qwen3_5`, clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 3.973.601.632 (segun safetensors); el nombre indica 2B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en el repositorio (solo bfloat16); no se incluye GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 7,40 GiB en 2 archivos) |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre el entrenamiento del modelo base ni sobre un ajuste propio. La model card indica que no ha habido conversion de pesos ("Construction: none"), que el checkpoint es el base sin ablacion ("Abliterated: no (stock base)") y que no se ha modificado ningun peso ("card revision (no weights changed)"). La unica innovacion declarada es un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, y que el autor reconoce que no ha sido validado por la puerta de verificacion.

La puerta de verificacion (gate) documentada en la card refleja fallos y estados pendientes: `stock-loader` falla porque la configuracion declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`; `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos; y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes por falta de los ficheros de conformidad correspondientes. No hay datos de tokens de entrenamiento, composicion del dataset, RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y la clase base es un modelo causal de la familia Qwen3.5.
- Tool calling / function calling: aparece como tag del repositorio, aunque no se documenta esquema ni formato de llamada en la informacion disponible.
- Razonamiento multi-paso y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Vision o audio: no documentado; la clase `Qwen3_5ForConditionalGeneration` podria implicar entrada multimodal, pero no se confirma.
- Modo thinking: no documentado en la informacion disponible.
- Integracion con nodos de cadena: la card describe comandos `tools/pipeline.sh ask` y `chat` para interactuar con un nodo, pero el modelo que ejecuta esos comandos es el 0.8B de la red, no este checkpoint de 2B/4B.

## Casos de uso

- Evaluacion de la familia Qwen3.5 en tamano pequeno: cargar el checkpoint con transformers para probar generacion de texto en bfloat16 en una GPU de 24 GB, dado que el repo ocupa 7,5 GiB en total.
- Prototipado de tool calling: usar el tag declarado para experimentar con llamadas a funciones en un pipeline de agentes, verificando antes que el chat template existe (la card indica "none upstream").
- Investigacion sobre verificacion de checkpoints: el repositorio es un caso de estudio de una model card con puerta de verificacion explicita y estados de fallo documentados, util para disenar procesos de validacion de pesos.
- Despliegue en vLLM o transformers: la card indica que el checkpoint corre en ambos, aunque el loader estandar falla por el desajuste de clase, por lo que requiere ajuste manual de la configuracion.
- Experimentacion con cadenas de bloques y ordinals: el ecosistema descrito (explorador en aichat.fyi, grafo de conversaciones) sugiere uso en demos de agentes que interactuan con una cadena, aunque el modelo que opera el nodo es el 0.8B.
- Fine-tuning posterior: al ser apache-2.0 y estar en safetensors bfloat16, puede servir como punto de partida para ajustes propios, siempre que se resuelva el desajuste de clase del loader.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,5 GiB de pesos mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GiB para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bfloat16 segun la propia tabla de la card (columna "24 GB: yes").
- Cabe en GPU de consumo: si, en tarjetas de 24 GB; en 16 GB requeriria cuantizacion, que no se incluye en el repositorio.
- Opciones de despliegue: transformers y vLLM segun la card; no hay GGUF para llama.cpp u Ollama; TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y sin tokens generados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-2B-qwencoin | 3.973.601.632 (safetensors) | no disponible | apache-2.0 | Hugging Face, safetensors bfloat16 | Card revision sin pesos modificados; gate con fallos |
| Qwen/Qwen3.5-2B (base) | 2B nominal | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva el repositorio |
| Qwen3-8B (mencionado en la card) | 8B | no disponible | no disponible en esta ficha | Hugging Face | Citado en la cronologia del proyecto, no comparable directamente |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor reconoce que la "bake" no ha pasado la puerta de verificacion: `stock-loader` y `forward-reads-circuit` fallan, y cuatro comprobaciones estan pendientes.
- El loader estandar falla por un desajuste entre `Qwen3_5ForConditionalGeneration` (config) y `Qwen3_5ForCausalLM` (receta), por lo que la carga directa con transformers puede no funcionar sin ajustes.
- No hay chat template upstream, lo que complica el uso conversacional sin plantilla propia.
- No hay pesos cuantizados (GGUF) ni soporte verificado en ROCm, MLX o MPS; los loaders estan en PRs sin tokens generados.
- Las afirmaciones de versiones anteriores de la card (circuitos SHA-256, QWork/1, Leanify/1) han sido retiradas por el propio autor.
- El nombre "2B" no coincide con el recuento real de parametros (aproximadamente 4B), lo que puede llevar a estimaciones erroneas de VRAM.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a cualquier modelo de lenguaje sin evaluacion publicada.
- Licencia apache-2.0 permite uso comercial, pero la falta de validacion tecnica desaconseja su uso en produccion.
- El repositorio incluye scripts de instalacion (`install.sh`) y comandos de nodo que descargan binarios; deben revisarse antes de ejecutarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-2B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto qwencoin: https://huggingface.co/staccs/qwencoin
- Explorador y grafo: https://aichat.fyi/
- Grafo de conversaciones: https://aichat.fyi/graph
- Interfaz para programas: https://aichat.fyi/graph/agents.txt
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
