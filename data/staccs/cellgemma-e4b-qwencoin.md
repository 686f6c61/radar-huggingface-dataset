# staccs/cellgemma-e4b-Qwencoin

## Resumen

cellgemma-e4b-Qwencoin es un checkpoint derivado de google/cellgemma-e4b publicado por el usuario staccs en Hugging Face. Se presenta como un "open bake" (un proceso de construccion de pesos sobre el modelo base) orientado a tareas de biologia computacional: celula unica, transcriptomica, prediccion de perturbaciones y expresion genica. La arquitectura subyacente es Gemma4ForCausalLM con model_type gemma4_text, con 7.730.531.370 parametros totales y pesos en bfloat16 (14,40 GiB repartidos en 16 ficheros safetensors).

El punto critico es que el propio autor declara en la model card que el "bake" esta en estado OPEN: el circuito que da nombre al repositorio no esta probado en los pesos de este commit. La card retira explicitamente afirmaciones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 embebidos en los pesos, y presenta una tabla de compuertas (gate) en la que la mayoria de filas figuran como pendientes y la fila forward-reads-circuit figura como fail. En la practica, el repositorio contiene los pesos del modelo base en precision completa y un fichero adicional model-qwencoin-circuits.safetensors sin manifiesto que lo respalde.

Por tanto, esta ficha debe leerse como la de un checkpoint experimental de investigacion, no como la de un modelo listo para produccion. La relevancia actual es limitada: el interes esta en el dominio biologico del modelo base (CellGemma) y en la documentacion transparente del proceso de bake, no en capacidades verificadas del derivado. No hay datos de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Gemma4ForCausalLM (model_type: gemma4_text) |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16); no hay GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (terminos upstream preservados de google/cellgemma-e4b) |
| Formato de pesos | safetensors (bfloat16), 14,40 GiB en 16 ficheros; fichero adicional model-qwencoin-circuits.safetensors |

## Arquitectura y entrenamiento

El modelo base es google/cellgemma-e4b, un Gemma 4 con adaptacion al dominio de biologia de celula unica. La familia declarada es Gemma4ForCausalLM; la card menciona modulos de atencion completa y atencion deslizante (full_attention, sliding_attention) en el decoder, aunque no detalla el numero de capas, dimensiones ocultas ni cabezas de atencion. El checkpoint de este repositorio se distribuye en bfloat16 sin conversion ni cuantizacion.

Sobre el entrenamiento del derivado no hay informacion verificable: la card indica que la construccion es "none: no conversion of this family has passed the gate" y que el modo del commit es "card revision (no weights changed)". Es decir, segun la propia documentacion, este commit no modifica los pesos del modelo base; el trabajo pendiente (host-forward, circuit-site, circuit-coverage, tool-slot, trace-return, base-integrity y las tres pruebas de conformidad) queda listado como work list abierta. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada al dominio biologico del modelo base (celula unica, transcriptomica, expresion genica, prediccion de perturbaciones), segun las etiquetas del repositorio.
- Razonamiento y generacion de texto genericos heredados de la familia Gemma 4, sin verificacion especifica en este commit.
- Soporte de tool calling: la card lo plantea como objetivo pendiente (fila tool-slot), no como capacidad demostrada; indica que no se detecto plantilla de chat ni slot nativo de herramientas en el upstream.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.
- Ejecucion de circuitos SHA-256, QWork/1 o Leanify/1 dentro del forward: explicitamente no probada; la fila forward-reads-circuit figura como fail.

## Casos de uso

- Investigacion sobre tecnicas de "baking" de circuitos en pesos: el repositorio sirve como artefacto documental de un proceso de construccion con compuertas de conformidad, util para estudiar metodologias de verificacion de pesos.
- Analisis de transcriptomica de celula unica: el modelo base esta orientado a este dominio; se usaria para tareas de representacion y generacion sobre datos de expresion genica, siempre que se valide el comportamiento real del checkpoint.
- Prediccion de perturbaciones genicas en entornos de laboratorio seco: adecuado como punto de partida experimental, con validacion contra datos held-out antes de cualquier conclusion.
- Reproducibilidad de checkpoints: util para equipos que auditan la trazabilidad entre modelo base, commits y ficheros de pesos, dado el detalle de la card sobre commits upstream y de bake.
- Docencia y formacion en IA open source: ejemplo realista de model card que documenta estados pendientes y no afirmaciones no verificadas.
- Evaluacion de riesgos de supply chain de modelos: permite practicar la deteccion de ficheros sin manifiesto (model-qwencoin-circuits.safetensors) y de afirmaciones retiradas.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni pipelines automatizados: no hay evidencia de capacidades verificadas ni de conformidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,5 GiB de pesos mas overhead de activaciones y cache KV; la card cifra el total en 14,51 GiB para los pesos.
- Cabe en GPU de 24 GB (por ejemplo, RTX 4090) segun la tabla de la card, en 36 GB y en 128 GB (Strix Halo).
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en A100 40 GB, H100, L40S y RTX 4090 con margen para contexto moderado.
- Opciones de despliegue: transformers y vLLM con safetensors; no hay GGUF en el repositorio, por lo que llama.cpp u Ollama requeririan conversion propia no validada.
- Soporte ROCm, MLX y MPS: anunciado como "coming" mediante PRs abiertos del proyecto TensorFold; la card indica que aun no se ha generado ningun token desde ningun checkpoint con esos loaders.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/cellgemma-e4b-Qwencoin | 7,73 mil millones | no disponible | apache-2.0 | Bake abierto, sin conformidad verificada |
| google/cellgemma-e4b | no disponible en la informacion | no disponible | apache-2.0 (upstream) | Modelo base de referencia |
| Gemma 4 de 7-8 mil millones (familia general) | orden de 7-8 mil millones | no disponible | terminos Gemma | Modelos generalistas; no especializados en biologia de celula unica |

La comparacion con alternativas especializadas en transcriptomica (por ejemplo, modelos tipo scGPT o Geneformer) no puede completarse con los datos disponibles; se indica como no disponible.

## Limitaciones y advertencias

- El circuito que da nombre al repositorio no esta probado en los pesos de este commit; la propia card retira afirmaciones previas y marca la compuerta forward-reads-circuit como fail.
- El commit es una revision de card sin cambios de pesos: el contenido efectivo equivale al modelo base en bfloat16.
- Existe un fichero model-qwencoin-circuits.safetensors sin manifiesto que lo cubra, lo que complica la auditoria y la reproducibilidad.
- No hay plantilla de chat ni slot nativo de herramientas detectado en el upstream, lo que limita el uso conversacional directo.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni cobertura idiomatica; cualquier uso en produccion carece de base empirica.
- Licencia apache-2.0 con terminos upstream preservados de google/cellgemma-e4b; conviene revisar las politicas de uso aceptable del modelo base antes de un uso comercial.
- El dominio biologico exige validacion cientifica independiente: las salidas no deben interpretarse como evidencia experimental.
- El soporte en ROCm, MLX y MPS esta en PRs abiertos y sin validacion de generacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/cellgemma-e4b-Qwencoin
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
