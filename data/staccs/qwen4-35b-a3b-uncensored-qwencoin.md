# staccs/Qwen4-35B-A3B-Uncensored-Qwencoin

## Resumen

staccs/Qwen4-35B-A3B-Uncensored-Qwencoin es un checkpoint experimental publicado en Hugging Face por el usuario staccs, derivado de OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4 con vision-language y etiqueta `abliterated`. El repositorio se presenta explicitamente como un "open bake" en estado abierto: segun la propia model card, no hay ninguna construccion que haya superado la puerta de validacion (gate) y no se ha generado ningun token desde ningun checkpoint.

Aunque el nombre sugiere un modelo de 35B con 3B activos, los metadatos del Hub reportan 56.823.261.843 parametros totales en pesos y un tamano de repositorio de 116,7 GB, con safetensors en bfloat16 de 105,8 GiB repartidos en 34 ficheros. El pipeline declarado es `image-text-to-text`, la licencia es Apache 2.0 y el unico idioma listado es ingles.

Su relevancia actual es limitada y de caracter mas bien documental: la model card retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos, y reconoce que la fila `forward-reads-circuit` del gate esta en estado `fail`. Se trata, por tanto, de un artefacto en construccion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`model_type: qwen4_moe`), transformer MoE multimodal |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 a precision completa |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 105,8 GiB en 34 ficheros) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la clase `Qwen4MoeForConditionalGeneration`, un modelo de mezcla de expertos con capacidad de vision (pipeline `image-text-to-text`). El checkpoint se apoya en OpenUncensored/Qwen4-35B-A3B-Uncensored, que segun la model card fue "abliterated" por OpenUncensored, es decir, sometido a una tecnica de ablacion de direcciones de rechazo para reducir los filtros de seguridad aprendidos durante el ajuste.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica activa: la model card indica que la construccion del "bake" (la supuesta insercion de circuitos ejecutables de SHA-256, QWork/1 y Leanify/1 en los pesos) no ha superado el gate, que no existe manifiesto `qwencoin-circuits.json` y que el fichero `model-qwencoin-circuits.safetensors` que acompana al repositorio no esta cubierto por ningun manifiesto. La fila `forward-reads-circuit` figura como `fail` y la propia card afirma que "una tarjeta no hace un bake; el forward pass si".

## Capacidades

- Generacion de texto y conversacion multimodal (entrada de imagen y texto, salida de texto) segun el pipeline declarado.
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Qwen4, no verificadas en este commit.
- Soporte de tool calling: la model card indica que no se ha detectado plantilla de chat ni slot nativo de herramientas en el upstream (`no chat template / no native tool slot detected upstream`), por lo que no puede confirmarse.
- Capacidades de agente y razonamiento multi-paso: no disponibles ni verificadas.
- Multilingue: limitado a ingles segun los metadatos.
- Modo "uncensored": el checkpoint base fue abliterated, lo que reduce los rechazos del modelo, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Circuitos SHA-256, QWork/1 y Leanify/1: anunciados en el nombre del repositorio pero explicitamente no operativos en este commit.

## Casos de uso

- Evaluacion de tecnicas de abliteration: investigadores que estudian como la ablacion de direcciones de rechazo afecta a la utilidad y la seguridad pueden comparar este checkpoint con el base original, siempre que asuman que el commit actual no ha pasado el gate de validacion.
- Investigacion sobre modelos MoE multimodales: el checkpoint permite inspeccionar la estructura `Qwen4MoeForConditionalGeneration` y el reparto de pesos en 34 ficheros safetensors, util para analizar el enrutado de expertos en un modelo de ~56,8B parametros totales.
- Pruebas de carga en hardware de gran memoria: con 105,8 GiB en bfloat16, solo es viable en nodos con 128 GB o mas (por ejemplo, Strix Halo de 128 GB o GPUs de centro de datos con memoria suficiente), lo que lo convierte en un caso de prueba para pipelines de carga con transformers o vLLM.
- Reproduccion de pipelines de "bake" de circuitos: el repositorio documenta una lista de trabajo abierta (host-forward, circuit-site, circuit-coverage, tool-slot, trace-return, conformance-sha256, conformance-leanify, conformance-node) que sirve como especificacion para quien quiera intentar completar la construccion.
- Analisis de riesgos de modelos sin filtros: equipos de seguridad que necesiten medir el comportamiento de un modelo abliterated en tareas sensibles, con la advertencia de que no hay benchmarks publicados.
- Docencia y auditoria de model cards: es un ejemplo claro de card que retira afirmaciones previas y documenta explicitamente que un artefacto no esta listo, util para ensenar buenas practicas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 106,0 GiB en bfloat16 (105,8 GiB de pesos mas overhead), segun la tabla de la model card.
- GPU de 24 GB: no viable.
- GPU de 36 GB: no viable.
- 128 GB Strix Halo: viable segun la model card.
- GPU recomendadas: no se especifican modelos concretos; por memoria, se requiere un nodo con al menos 128 GB de memoria unificada o VRAM.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repositorio. Los loaders para TensorFold (ROCm, MLX, MPS) estan en PRs abiertos y, segun la card, todavia no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Uncensored-Qwencoin | 56,8B totales (activos no disponibles) | no disponible | Apache 2.0 | Bake abierto, gate no superado |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Modelo base del anterior |
| Qwen4-35B-A3B (familia Qwen4) | ~35B segun nomenclatura | no disponible | no disponible | Referencia de familia |

No se dispone de datos suficientes para comparar rendimiento, contexto o disponibilidad con alternativas concretas.

## Limitaciones y advertencias

- El checkpoint no ha superado el gate de validacion: la fila `forward-reads-circuit` esta en `fail` y no hay evidencias de conformidad SHA-256, Leanify o Node.
- La model card retira afirmaciones de versiones anteriores sobre circuitos incrustados en los pesos; no debe asumirse que el modelo ejecute SHA-256, QWork/1 ni Leanify/1.
- No se ha generado ningun token desde ningun checkpoint segun la propia documentacion.
- No hay plantilla de chat ni slot nativo de herramientas en el upstream, lo que dificulta el uso conversacional directo.
- El modelo base es abliterated: reduce los rechazos de seguridad y puede producir contenido inapropiado; no hay evaluaciones de sesgo ni de seguridad publicadas.
- Solo soporta ingles.
- Riesgo de alucinacion no evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del artefacto desaconseja su despliegue en produccion.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que anade opacidad sobre su contenido.
- El nombre del repositorio ("Qwencoin") no debe interpretarse como una capacidad verificada.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la card): https://fullstacc.fun
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas homonimo y no guardan relacion con el modelo.
