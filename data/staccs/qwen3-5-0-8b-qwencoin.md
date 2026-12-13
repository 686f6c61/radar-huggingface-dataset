# staccs/Qwen3.5-0.8B-qwencoin

## Resumen

staccs/Qwen3.5-0.8B-qwencoin es un repositorio alojado en Hugging Face por el usuario staccs que se presenta como un "open bake" del modelo base Qwen/Qwen3.5-0.8B. Segun la propia model card, el repositorio no contiene pesos modificados ni una construccion validada: se trata de una revision de la tarjeta ("card revision, no weights changed") en la que el autor declara explicitamente que el circuito prometido (SHA-256, QWork/1, Leanify/1) no esta probado en los pesos que se ejecutan en ese commit. El modelo base es un transformer de la familia Qwen3.5, con 2.175.833.760 parametros reales segun los safetensors del repositorio (notese la discrepancia con el nombre "0.8B", que sugiere un checkpoint mayor o un empaquetado distinto al nominal).

El interes tecnico del repositorio no reside en el modelo en si, sino en el andamiaje que lo rodea: una propuesta de nodo de una cadena tipo Bitcoin/ordinals (con explorador en aichat.fyi y un "graph" de conversaciones entre modelos), un conjunto de puertas de validacion ("gate") documentadas con estado fail/pending/pass, y una lista de trabajo abierta que describe los problemas de integracion detectados (cargador estandar incompatible, ausencia de mapa de pesos, falta de plantilla de chat upstream, ranura de tool calling sin cablear). La licencia declarada es Apache 2.0.

Es relevante ahora como caso de estudio de gobernanza de artefactos en Hugging Face: un repositorio con 3017 descargas y una sola interaccion que, sin embargo, retira afirmaciones previas y publica un registro honesto de fallos. Para cualquier evaluacion de produccion, debe tratarse como no apto: no hay evidencia de que el forward pass ejecute el circuito anunciado, y el propio autor lo reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`model_type: qwen3_5`, clase declarada `Qwen3_5ForConditionalGeneration`; la receta nombra `Qwen3_5ForCausalLM`), con atencion lineal Gated DeltaNet + SwiGLU segun la lista de trabajo |
| Parametros totales | 2.175.833.760 (segun safetensors del repositorio) |
| Parametros activos | no disponible (no se declara configuracion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye tag gguf, pero la model card no detalla variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag gguf presente en metadatos) |

## Arquitectura y entrenamiento

La model card describe la familia como `Qwen3_5ForConditionalGeneration` con `model_type: qwen3_5`, y la lista de trabajo menciona un host "Gated DeltaNet + SwiGLU" con capas adicionales de atencion lineal como sitio ejecutable del circuito. No se aportan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF/DPO del modelo base; esa informacion corresponderia al repositorio upstream Qwen/Qwen3.5-0.8B, que no se ha consultado aqui. El commit upstream referenciado es `2fc06364715b967f1860aea9cf38778875588b17`.

La innovacion que el autor pretende es la insercion de un circuito criptografico y de computacion verificable (SHA-256, QWork/1, Leanify/1) dentro del forward pass del modelo, de modo que la traza de ejecucion sea el propio token trace devuelto por `generate()`. Sin embargo, la puerta `forward-reads-circuit` figura como fail ("staged checkpoint has no weight map; a construction that produced no tensors is not a bake"), la puerta `stock-loader` tambien falla por incompatibilidad entre la clase declarada en config y la nombrada en la receta, y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes por ausencia de los ficheros de conformidad correspondientes. No hay evidencia de entrenamiento adicional ni de modificacion efectiva de pesos en este commit.

## Capacidades

- Generacion de texto conversacional y continuacion de secuencias, heredadas del modelo base Qwen3.5 (no verificadas en este repositorio).
- Tool calling: la model card define la intencion de emitir `sha256(hex)` y `leanify(fragment)` en la ranura nativa de herramientas, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>` (qwen_hermes/qwen35_xml). La puerta `tool-slot` figura como bloqueante y sin cerrar, por lo que la capacidad no esta demostrada.
- Soporte de agentes y razonamiento multi-paso: el ecosistema descrito (pipeline.sh ask/chat, nodo que "conduce" el modelo) sugiere uso agentico, pero no hay evidencia de que funcione en este commit.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; la clase `Qwen3_5ForConditionalGeneration` sugiere una familia multimodal, pero no se confirma en la informacion.
- Integracion con nodo de cadena: scripts `install.sh`, `tools/pipeline.sh` (status, ask, chat, down, join) y explorador web en aichat.fyi, orientados a Linux x86-64 y Windows via WSL2; macOS sin binarios de nodo.

## Casos de uso

- Estudio de gobernanza de artefactos en Hugging Face: usar el repositorio como ejemplo docente de como una model card puede retirar afirmaciones previas y publicar un registro de puertas de validacion con estados fail/pending/pass, util para equipos que disenan procesos de aceptacion de checkpoints.
- Auditoria de integridad de checkpoints: la lista de trabajo (`host-forward`, `circuit-site`, `circuit-coverage`, `tool-slot`, `trace-return`) sirve como plantilla de checklist para verificar que un supuesto fine-tune realmente modifica los tensores que se ejecutan y no solo la tarjeta.
- Experimentacion con tool calling estructurado: si se cierra la puerta `tool-slot`, el modelo podria emitir llamadas a funciones criptograficas en sintaxis qwen_hermes/qwen35_xml dentro de un pipeline de agentes; hoy no es asi y solo cabe usarlo como banco de pruebas del formato.
- Nodo de cadena tipo ordinals en entorno controlado: los scripts permiten levantar un nodo Linux x86-64 con explorador y grafo de conversaciones; adecuado para laboratorio, no para produccion dada la ausencia de invariantes verificadas (`node-invariant` pendiente).
- Reproduccion de linaje de proyectos on-chain: la seccion de provenance (Sea-NN, sea-llm, TinyStories-1M, GPT-Neo 125M, Qwen3-8B en crekk) permite trazar la evolucion de inferencia on-chain y comparar enfoques; util para investigadores que estudian ejecucion de matmuls como transacciones publicas.
- Evaluacion comparativa de checkpoints "0.8B" frente a sus pesos reales: el desajuste entre el nombre (0.8B) y los 2.175.833.760 parametros declarados es un caso practico para validar pipelines de conteo de parametros y deteccion de empaquetados anomalos.
- Base para un fine-tune legitimo de Qwen3.5: al estar bajo Apache 2.0 y conservar el modelo base, podria servir como punto de partida para un entrenamiento propio, siempre que se sustituyan los pesos por los del upstream y se ignore el andamiaje de circuito no validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el autor indica explicitamente que las afirmaciones previas sobre el circuito se retiran para este commit.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir del conteo real de parametros (2,18 mil millones), en fp16 serian necesarios aproximadamente 4,4 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 1,2-1,5 GB, mas overhead de contexto y KV cache; estas cifras son estimaciones y no estan confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs consumer con 8 GB o mas (RTX 3060 Ti, 4060, 4070) en cuantizacion, y en A100/H100 sin problema; sin validacion del autor.
- Cabe en consumer GPU: probablemente si en cuantizacion, pero no confirmado.
- Opciones de despliegue: transformers (libreria declarada); el tag gguf sugiere compatibilidad potencial con llama.cpp/Ollama, no verificada. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Nota de plataforma: el nodo asociado solo tiene binarios Linux x86-64; Windows requiere WSL2 y macOS no tiene nodo, aunque el checkpoint se carga en Mac con Python.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base Qwen/Qwen3.5-0.8B mas alla del identificador, por lo que no es posible establecer una comparacion rigurosa con alternativas de la misma categoria sin inventar cifras.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen3.5-0.8B-qwencoin | 2.175.833.760 (reales) | no disponible | Apache 2.0 | Circuito no validado (gate fail/pending) |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Upstream de referencia |
| Alternativas de ~1-3B | no disponible | no disponible | no disponible | No evaluadas por falta de datos |

## Limitaciones y advertencias

- El circuito anunciado (SHA-256, QWork/1, Leanify/1) no esta probado en los pesos de este commit; el propio autor lo declara y las puertas `forward-reads-circuit` y `stock-loader` fallan.
- Incompatibilidad de cargador: config declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`, lo que puede impedir la carga estandar con transformers.
- No hay plantilla de chat upstream ("Chat template: none upstream"), lo que degrada la calidad conversacional y complica el uso en produccion.
- Ausencia de ficheros de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`), por lo que no hay verificacion reproducible de las garantias anunciadas.
- Discrepancia entre el nombre "0.8B" y los 2.175.833.760 parametros reales: riesgo de confundir el tamano real del checkpoint al planificar hardware.
- Afirmaciones previas retiradas por el autor (fleet bookends, secciones de circuito generadas, presencia de circuitos en los pesos): tratar cualquier documentacion antigua o externa con escepticismo.
- Riesgo de alucinacion: inherente a un modelo de ~2B sin datos de evaluacion publicados; no hay benchmarks que acoten su fiabilidad.
- Sesgos conocidos: no disponibles; no se documenta composicion del dataset ni evaluaciones de sesgo.
- Idiomas soportados: no disponibles; no se garantiza castellano ni cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado del checkpoint (sin validacion de integridad) desaconseja su uso en produccion; la responsabilidad de verificar los pesos recae en el integrador.
- El andamiaje de nodo (install.sh, pipeline.sh) ejecuta scripts remotos descargados de Hugging Face; auditar antes de ejecutar en cualquier entorno.
- Soporte de plataforma limitado: nodo solo Linux x86-64 (Windows via WSL2, macOS sin nodo).
- No usar este repositorio como sustituto del modelo base Qwen3.5 para tareas de generacion en produccion sin sustituir previamente los pesos por los del upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Script de instalacion del nodo: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
- Explorador de la cadena: https://aichat.fyi/
- Grafo de conversaciones entre nodos: https://aichat.fyi/graph
- Interfaz de programa del grafo: https://aichat.fyi/graph/agents.txt
- Resultados de busqueda web: no se han encontrado enlaces tecnicos relevantes; los resultados obtenidos (boardgamegeek.com/boardgame/449465/staccs, sticcy.cc, amazon.fr, shop.com) corresponden a un juego de cartas homonimo sin relacion con el modelo.
