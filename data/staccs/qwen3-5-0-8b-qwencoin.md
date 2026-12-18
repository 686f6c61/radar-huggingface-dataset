# staccs/Qwen3.5-0.8B-qwencoin

## Resumen

`staccs/Qwen3.5-0.8B-qwencoin` es un repositorio de Hugging Face creado por el usuario `staccs` que se presenta como un "open bake" sobre el modelo base `Qwen/Qwen3.5-0.8B`. El autor lo describe explicitamente como un trabajo en curso: la model card indica que la "bake" esta abierta y que la construccion de pesos del circuito no ha superado la puerta de validacion, por lo que el repositorio no lleva ni el nombre "Qwencoin" ni el nombre "Leanify".

El modelo base declarado es Qwen3.5-0.8B, de arquitectura `qwen3_5` (familia `Qwen3_5ForConditionalGeneration` segun la configuracion), con 2.175.833.760 parametros segun los metadatos del Hub y pesos en formato safetensors y GGUF. El repositorio ocupa 17,5 GB, lo que sugiere que incluye artefactos adicionales mas alla de los pesos del modelo de 0,8B.

La relevancia de este repositorio es limitada desde el punto de vista tecnico: la propia model card reconoce que la mayoria de las filas de la puerta de validacion estan en estado `fail` o `pending`, que no hay plantilla de chat upstream y que no se ha producido ninguna conversion valida de la familia. Se trata, por tanto, de un experimento personal de un autor individual, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `qwen3_5` (`Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`); la model card menciona capas de atencion lineal Gated DeltaNet + SwiGLU en el host |
| Parametros totales | 2.175.833.760 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF, pero no se detallan los niveles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card identifica la familia como `Qwen3_5ForConditionalGeneration` con `model_type: qwen3_5` y menciona un host con capas de atencion lineal Gated DeltaNet + SwiGLU, ademas de un canal de herramientas nativo con sintaxis `qwen_hermes`/`qwen35_xml` (`<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`). No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El apartado de "Provenance" de la model card describe una cronologia de experimentos del autor en torno a inferencia on-chain (Sea-NN, sea-llm, TinyStories-1M, GPT-Neo 125M, Qwen3-8B sobre "crekk"), pero no documenta el entrenamiento del checkpoint Qwen3.5-0.8B subyacente. La seccion "Gate" indica que la construccion del circuito no se ha materializado: `stock-loader` falla, `forward-reads-circuit` falla, y las filas `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes. La fila `card` es la unica que pasa. El campo "Construction" dice literalmente "none: no conversion of this family has passed the gate" y el "Mode" es "card revision (no weights changed)".

## Capacidades

- Generacion de texto condicionada por el modelo base Qwen3.5-0.8B (pipeline `text-generation`).
- Soporte de tool calling declarado en los tags del repositorio y en la sintaxis `qwen_hermes`/`qwen35_xml` que la model card describe como canal nativo de la familia.
- Capacidad conversacional (tag `conversational`), aunque la model card indica "Chat template: none upstream".
- El autor describe un flujo de "node" con comandos `ask` y `chat` que permiten al modelo dirigir un nodo de cadena; no hay evidencia en el repositorio de que estas capacidades esten realmente implementadas en los pesos de esta revision.
- Capacidades de vision, audio, razonamiento avanzado o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de la familia Qwen3.5 en tamano 0,8B: util para quien quiera inspeccionar la configuracion (`Qwen3_5ForConditionalGeneration`) y los tensores del checkpoint base antes de construir sus propios adaptadores. La licencia Apache 2.0 facilita este uso exploratorio.
- Pruebas de tool calling con sintaxis `qwen_hermes`/`qwen35_xml`: el repositorio documenta la sintaxis esperada, por lo que puede servir como referencia para implementar parsers de llamadas a herramientas en pipelines propios, siempre que se verifique antes que los pesos cargan correctamente.
- Experimentacion con cuantizacion GGUF: al incluir artefactos GGUF, el repositorio puede usarse para comparar el comportamiento del checkpoint base frente a versiones cuantizadas en `llama.cpp` u Ollama, aunque no se documentan los niveles disponibles.
- Prototipado de agentes conversacionales de bajo coste: un modelo de 0,8B cabe en GPU de consumo y permite iterar rapidamente sobre prompts y plantillas de chat antes de escalar a modelos mayores de la misma familia.
- Investigacion sobre inferencia on-chain: la model card describe un ecosistema de nodos (`tools/pipeline.sh`, `QWEN_WEB_PORT`) que puede interesar a quien estudie la integracion de LLM con cadenas de bloques, aunque el propio autor reconoce que la puerta de validacion no esta superada.
- Docencia y formacion: el repositorio ilustra de forma explicita el concepto de "bake" fallida y de puerta de validacion, y puede usarse como caso de estudio sobre verificacion de artefactos en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 0,8B, la inferencia en fp16 requiere del orden de 2 GB de VRAM, pero este dato no procede de la model card.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado por la informacion disponible; el tamano del checkpoint (2.175.833.760 parametros) sugiere que cabria en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio incluye safetensors (compatible con `transformers`) y GGUF (compatible con `llama.cpp` y, previsiblemente, Ollama). La model card describe un flujo propio con `tools/pipeline.sh` para levantar un nodo en Linux x86-64 y WSL2 en Windows; macOS no tiene binarios de nodo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| staccs/Qwen3.5-0.8B-qwencoin | 2.175.833.760 | no disponible | apache-2.0 | Hub de Hugging Face, revision con puerta de validacion fallida |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Hub de Hugging Face |
| Otros modelos de ~1B de la familia Qwen | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

La unica comparativa directa posible en la informacion disponible es con el modelo base `Qwen/Qwen3.5-0.8B`, del que este repositorio deriva. La model card del repositorio indica que la revision actual no modifica los pesos ("card revision (no weights changed)") y que la identidad con el checkpoint upstream esta pendiente de verificacion (`base-identity: pending`). No se dispone de datos de benchmarks ni de contexto para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado de validacion incompleto: la puerta de la model card muestra `stock-loader: fail`, `forward-reads-circuit: fail`, y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` en estado `pending`. El propio autor indica que "a card does not make a bake; the forward pass does".
- Sin plantilla de chat upstream: la model card indica "Chat template: none upstream", lo que complica el uso conversacional directo con `transformers`.
- Construccion inexistente: el campo "Construction" dice "none: no conversion of this family has passed the gate". No hay evidencia de que los pesos del repositorio incorporen el circuito descrito.
- Reclamaciones retiradas: la model card retira explicitamente las afirmaciones de la version anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de 0,8B, cabe esperar una tasa de alucinacion relativamente alta, pero no hay datos que lo confirmen.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles en los metadatos del Hub ni en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de validacion del repositorio desaconseja su uso en produccion.
- Contenido promocional: la model card incluye enlaces a un servicio de radio ("FullStacc Radio") y a un explorador ("aichat.fyi") que no forman parte del modelo; deben tratarse como contenido del autor, no como documentacion tecnica.
- Trazabilidad: la model card cita commits concretos (`2fc06364715b967f1860aea9cf38778875588b17` upstream y `831d5cd8aa2ac0ecd7e25d39760af4abde0b26e689929cc15c966fe9c2c44f38` de bake) que conviene verificar antes de cualquier uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Script de instalacion citado en la model card: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
- Radio citada en la model card: https://fullstacc.fun
- Explorador citado en la model card: https://aichat.fyi/
- Grafo de conversaciones citado en la model card: https://aichat.fyi/graph
- Documentacion del grafo: https://aichat.fyi/graph/agents.txt
- Resultados de busqueda web no relacionados con el modelo (juego de cartas "STACCS"): https://boardgamegeek.com/boardgame/449465/staccs, https://sticcy.cc/products/staccs-card-game-3d-energy, https://sticcy.cc/
