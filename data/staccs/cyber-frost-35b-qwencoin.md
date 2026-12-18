# staccs/Cyber-Frost-35B-Qwencoin

## Resumen

Cyber-Frost-35B-Qwencoin es un repositorio de pesos abiertos publicado por el usuario staccs sobre el modelo base Blackfrost-AI/Cyber-Frost-35B, orientado a tareas de ciberseguridad (red team, purple team) y razonamiento. Segun los metadatos del Hub, la arquitectura declarada es Qwen4MoeForConditionalGeneration (model_type `qwen4_moe`, familia MoE), con 56.823.261.843 parametros totales en pesos y un pipeline image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto).

El propio autor describe el repositorio como un "open bake" en estado abierto: la model card indica explicitamente que el circuito no esta probado en los pesos de este commit, que no existe manifiesto `qwencoin-circuits.json` y que la puerta de validacion (`gate`) tiene multiples filas en estado `pending` o `fail`. En consecuencia, el modelo debe tratarse como un artefacto experimental no validado, no como un modelo listo para produccion.

Su relevancia actual es limitada: se trata de un fine-tune derivado de un modelo base de terceros, con licencia Apache 2.0, contexto declarado de 1M tokens y cuantizacion unicamente en bfloat16 (106,6 GiB en 34 ficheros safetensors), lo que restringe su despliegue a hardware de gran memoria. La model card retira ademas afirmaciones de versiones anteriores (circuitos SHA-256, QWork/1, Leanify/1) por falta de evidencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun tag `1m-context` de la model card) |
| Tipos de cuantizacion | Solo bfloat16 (safetensors); no hay GGUF ni otras cuantizaciones en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), 106,6 GiB en 34 ficheros; tamano total del repo 117,5 GB; se menciona tambien formato `npz` en la seccion de gate |

## Arquitectura y entrenamiento

La arquitectura declarada corresponde a la familia Qwen4 MoE (`Qwen4MoeForConditionalGeneration`), un transformer con mezcla de expertos y soporte de entrada image-text-to-text. El modelo es un fine-tune del checkpoint Blackfrost-AI/Cyber-Frost-35B (segun los campos `base_model` y `base_model:finetune` del Hub), con etiquetas que apuntan a especializacion en ciberseguridad (red-team, purple-team), razonamiento en modo `xhigh` y pesos "derisked" / "baked-weights".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card no documenta innovaciones tecnicas verificadas: al contrario, indica que el commit actual no ha superado la puerta de validacion (`forward-reads-circuit: fail`, `stock-loader: pending`, `base-identity: pending`) y que no existe plantilla de chat upstream ni slot nativo de herramientas detectado. La construccion descrita en la work list (circuitos SHA-256, QWork/1, Leanify/1) no esta probada en los pesos de este commit.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento declarado (`reasoning`, `xhigh`).
- Entrada multimodal image-text-to-text (pipeline declarado en el Hub).
- Especializacion declarada en ciberseguridad: red team y purple team.
- Contexto largo declarado de hasta 1M tokens.
- Soporte de tool calling: no confirmado; la model card indica que no se ha detectado slot nativo de herramientas upstream y que el item `tool-slot` de la work list esta abierto.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este commit.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo de pensamiento con etiquetas think: mencionado en los tags (`reasoning`), sin documentacion tecnica en la model card.

## Casos de uso

- Evaluacion de seguridad ofensiva en laboratorio: el modelo esta etiquetado para red-team y purple-team, por lo que su uso previsto es el analisis de vulnerabilidades y la simulacion de adversarios en entornos controlados. Su contexto declarado de 1M tokens permite cargar informes extensos o trazas de auditoria completas.
- Analisis de codigo y configuraciones: con entrada de texto e imagen, puede procesar capturas de paneles de administracion o diagramas de red junto con el codigo fuente para identificar superficies de exposicion.
- Asistencia en respuesta a incidentes: el contexto largo permite resumir logs extensos y correlacionar eventos de multiples fuentes en una sola pasada, siempre que el despliegue disponga de memoria suficiente para bfloat16.
- Generacion de documentacion tecnica de seguridad: redaccion de informes de hallazgos y guias de remediacion a partir de notas de analisis, aprovechando el modo de razonamiento declarado.
- Investigacion sobre arquitecturas MoE y tecnicas de "bake" de circuitos: el repositorio documenta una work list abierta con items de validacion (`host-forward`, `circuit-site`, `conformance-sha256`), lo que lo convierte en material de estudio para reproducir el proceso de validacion.
- Prototipado de pipelines multimodales image-text-to-text: util como banco de pruebas para integraciones con transformers o vLLM antes de disponer de cuantizaciones ligeras.
- Formacion y evaluacion de equipos defensivos: simulacion de escenarios purple-team con el modelo como generador de hipotesis, teniendo en cuenta que la model card advierte que el modelo base "propone y no es fiable" y que las capas supuestamente integradas no estan verificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 106,6 GiB de pesos, mas overhead de activaciones y KV cache; el total del repositorio es de 117,5 GB.
- GPU de 24 GB (RTX 4090, A10, L4): no cabe en bfloat16.
- GPU de 36 GB: no cabe en bfloat16 segun la tabla de la model card.
- GPU de 80 GB (A100, H100): no confirmado; con 106,6 GiB de pesos en bfloat16 no cabe en una sola unidad sin cuantizacion o sharding.
- 128 GB Strix Halo: si, segun la tabla del autor.
- Multi-GPU: no documentado; el despliegue con vLLM requeriria tensor parallelism sobre varias GPU.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son viables sin conversion previa. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y sin checkpoint generado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Cyber-Frost-35B-Qwencoin | 56,8B (metadatos) | 1M (tag) | Apache 2.0 | Bake abierto, gate pendiente |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | Modelo base referenciado |

## Limitaciones y advertencias

- Estado de validacion incompleto: la puerta del autor marca `forward-reads-circuit: fail` y varias filas `pending`; no hay evidencia de que los circuitos declarados esten en los pesos.
- Afirmaciones retiradas: la model card retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 por falta de traza reproducible.
- Riesgo de alucinacion: el propio autor advierte que el modelo base "propone y no es fiable"; no hay verificacion automatica de las salidas.
- Sin plantilla de chat upstream ni slot nativo de herramientas: el soporte de tool calling no esta garantizado.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base referenciado no tiene licencia documentada en la informacion disponible; conviene verificar la cadena de licencias antes de un uso comercial.
- Requisitos de memoria muy altos: solo bfloat16, sin cuantizaciones disponibles, lo que excluye GPU de consumo.
- Repositorio con pocas senales de uso: 83 descargas y 0 likes en el momento de la consulta; no hay demos ni evaluaciones publicadas.
- La model card incluye contenido promocional ajeno al modelo (radio en streaming) y referencias a un juego de cartas homonimo en los resultados de busqueda web; no debe confundirse con documentacion tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Cyber-Frost-35B-Qwencoin
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (no tecnico): https://fullstacc.fun
