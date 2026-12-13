# staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin es un repositorio de cuantizaciones GGUF publicado por el usuario staccs sobre el modelo base Qwen/Qwen4-35B-A3B, en su variante "abliterated" y "unslop" producida por mr-andrey-isachenko (Tenet). El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4MoeForConditionalGeneration con capacidades multimodales (image-text-to-text), tool calling y decodificacion especulativa. Este repositorio concreto ofrece los pesos en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan.

La relevancia del repositorio es doble. Por un lado, pone a disposicion cuantizaciones de 3 a 8 bits de un MoE multimodal de gran tamano, lo que permite ejecutarlo en hardware de consumo de gama alta (36 GB de VRAM) y en equipos con memoria unificada como el Strix Halo de 128 GB. Por otro, la model card documenta de forma explicita que el repositorio es un "open bake" incompleto: la mayoria de las comprobaciones de integridad (carga con loader estandar, identidad del modelo base, trazas SHA-256, Leanify y de nodo) estan en estado pendiente o fallido, y el autor retira formalmente afirmaciones de versiones anteriores de la ficha.

Conviene subrayar que el autor indica que este repositorio "no es Qwencoin ni Leanify": el circuito que supuestamente se pretendia integrar en los pesos no esta probado en el commit actual. El dato de parametros totales reportado en safetensors es de 139.264 (expresado en el campo de metadatos), aunque el nombre del modelo sugiere 35B totales con 3B activos; esta discrepancia no se resuelve en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration, model_type qwen4_moe) |
| Parametros totales | 139.264 (segun metadatos safetensors); el nombre indica 35B, discrepancia no resuelta |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen4MoeForConditionalGeneration, una arquitectura de mezcla de expertos con router aprendido, disenada para generacion multimodal image-text-to-text. La model card menciona soporte de decodificacion especulativa (tag speculative-decoding) y de multi-token prediction (tag mtp), ademas de vision. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La variante publicada aqui incorpora dos modificaciones sobre el modelo base: "abliteration" (eliminacion de capas de rechazo, realizada por mr-andrey-isachenko/Tenet) y "unslop" (presumiblemente un ajuste para reducir estilo verboso o generico, sin detalles tecnicos en la ficha). El repositorio incluye un archivo adicional `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, y el autor declara que la construccion del circuito no ha superado la puerta de validacion: "a construction that produced no tensors is not a bake". No hay informacion sobre el proceso de cuantizacion mas alla de los tipos y tamanos listados.

## Capacidades

- Generacion de texto conversacional multi-turno (tags conversational).
- Generacion de codigo (tag coding).
- Uso agentico y tool calling / function calling (tags agentic, tool-use).
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text, tag vision).
- Decodificacion especulativa para acelerar la inferencia (tag speculative-decoding).
- Prediccion multi-token (tag mtp).
- Multilinguee limitado a ingles, chino y ruso segun los metadatos.
- Capacidad de ejecucion en llama.cpp con backends HIP, Vulkan y Metal (runtime nativo qwen4 desde llama.cpp >= b12971, PR #33626).
- No se documenta modo thinking explicito ni capacidades de audio en la informacion disponible.

## Casos de uso

- Asistente de codigo local: el modelo puede integrarse en entornos de desarrollo con llama.cpp u Ollama para autocompletado y generacion de funciones, aprovechando su tag coding y su naturaleza MoE que reduce el coste de inferencia al activar solo una fraccion de parametros.
- Agente con tool calling en pipelines internos: gracias al soporte de tool-use y agentic, puede orquestar llamadas a APIs y ejecutar razonamiento multi-paso en flujos de automatizacion, ejecutandose en local para evitar enviar datos a terceros.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o formularios combinando vision y texto en una sola pasada.
- Despliegue en estaciones de trabajo con 36 GB de VRAM: las cuantizaciones IQ3_M (27,20 GiB totales) e IQ4_XS (30,31 GiB) caben en GPUs de 36 GB, lo que habilita inferencia local de un MoE multimodal sin infraestructura de centro de datos.
- Ejecucion en hardware de memoria unificada: en un Strix Halo de 128 GB caben todas las cuantizaciones hasta Q8_0 (56,03 GiB), permitiendo servir el modelo en un equipo compacto para prototipado y demos.
- Experimentacion en investigacion sobre alineacion: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados, con la advertencia de que la licencia Apache 2.0 permite uso comercial pero el autor no garantiza la integridad del bake.
- Chat multilinguee en ingles, chino y ruso: util para atencion al cliente o soporte tecnico en esos tres idiomas, con la salvedad de que no hay soporte documentado de castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (datos de la model card, columna "Total GiB"):
  - IQ3_M: 27,20 GiB
  - IQ4_XS: 30,31 GiB
  - Q4_K_M: 34,50 GiB
  - Q5_K_M: 38,93 GiB
  - Q6_K: 48,33 GiB
  - Q8_0: 56,03 GiB
- GPU de 24 GB: ninguna cuantizacion cabe (todas marcadas "no" en la tabla del autor).
- GPU de 36 GB: caben IQ3_M e IQ4_XS.
- Memoria unificada de 128 GB (Strix Halo): caben todas las cuantizaciones.
- Backends soportados: llama.cpp con compilaciones HIP, Vulkan y Metal; runtime nativo qwen4 desde llama.cpp >= b12971 (PR #33626).
- Herramientas de despliegue: llama.cpp, Ollama, LM Studio, Jan.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con PRs abiertos (#4, #5, #6) pero sin que se haya generado ningun token desde ningun checkpoint segun el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin | 35B totales / ~3B activos (segun nombre) | no disponible | apache-2.0 | GGUF | Variante abliterated; bake incompleto segun el autor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible en la informacion | safetensors | Modelo original sin modificaciones de alineacion |
| mr-andrey-isachenko/Tenet-...-Abliterated-Unslop-v3 | no disponible | no disponible | no disponible | no disponible | Variante intermedia antes de la cuantizacion |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que el bake esta incompleto: las comprobaciones stock-loader, base-identity, sha256-trace, leanify-trace y node-invariant estan pendientes, y forward-reads-circuit falla. No hay garantia de que los pesos cuantizados se carguen correctamente con el loader estandar.
- La construccion del circuito no ha producido tensores verificables; el archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- No hay plantilla de chat upstream ("Chat template: none upstream") ni slot nativo de herramientas detectado, lo que puede degradar el comportamiento conversacional y el tool calling en produccion.
- La variante abliterated elimina capas de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o danino sin filtros; debe evaluarse antes de cualquier despliegue publico.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Soporte de idiomas limitado a ingles, chino y ruso; no hay soporte documentado de castellano.
- La discrepancia entre el nombre (35B) y los metadatos (139.264 parametros) no se resuelve en la ficha; conviene verificar el config real antes de planificar hardware.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de validacion del bake hace arriesgado su uso en produccion sin pruebas propias.
- TensorFold para ROCm, MLX y MPS no esta operativo: no se ha generado ningun token desde ningun checkpoint con esos loaders.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated intermedia: https://huggingface.co/mr-andrey-isachenko/Tenet-…-Abliterated-Unslop-v3 (referencia parcial en la model card)
- DOI del repositorio: https://doi.org/10.5281/zenodo.24705758
- PR de llama.cpp con soporte nativo qwen4: https://github.com/ggml-org/llama.cpp/pull/33626 (referenciado como PR #33626)
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
