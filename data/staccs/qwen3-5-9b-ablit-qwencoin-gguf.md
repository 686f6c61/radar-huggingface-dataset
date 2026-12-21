# staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF

## Resumen

`staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF` es un repositorio de cuantizaciones GGUF publicadas por el usuario staccs a partir de un modelo derivado de la familia Qwen3.5 de 9B, concretamente del checkpoint `DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF`. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo en los pesos) por parte de DavidAU, lo que produce un modelo sin censura orientado a generacion de texto conversacional en ingles.

El repositorio se presenta explicitamente como un "open bake" en estado abierto: la model card declara que el trabajo experimental anunciado (circuitos SHA-256, QWork/1 y Leanify/1 dentro de los pesos) no esta verificado y que ninguna de las comprobaciones tecnicas del "gate" ha pasado. Es decir, el artefacto publicado es una cuantizacion del modelo base sin modificaciones funcionales demostradas, y el propio autor retira las afirmaciones de versiones anteriores de la ficha.

Su relevancia practica es limitada pero concreta: ofrece pesos GGUF en cuatro niveles de cuantizacion (IQ4_NL, Q4_K_M, Q6_K, Q8_0) que caben en GPU de consumo de 24 GB o en un Strix Halo de 128 GB, ejecutables con llama.cpp en backends HIP, Vulkan y Metal. La arquitectura declarada es `Qwen35ForCausalLM` (`model_type: qwen35`), con soporte de MTP (multi-token prediction) segun las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (`Qwen35ForCausalLM`, `model_type: qwen35`) con MTP segun etiquetas del repo |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (6,29 GiB de pesos), Q4_K_M (6,50 GiB), Q6_K (8,16 GiB), Q8_0 (10,00 GiB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, runtime llama.cpp); el repo incluye ademas un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante de 9B parametros, identificada en la model card como `Qwen35ForCausalLM` con `model_type: qwen35`. Las etiquetas del repositorio mencionan MTP (multi-token prediction), una tecnica de decodificacion especulativa integrada en el modelo que permite predecir varios tokens por paso de inferencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original de Qwen.

Sobre ese checkpoint original, el autor DavidAU aplico un proceso de abliteration ("Heretic uncensored base") que elimina direcciones de activacion asociadas al rechazo de peticiones, y un post-procesado etiquetado como "IMATRIX-MAX". El repositorio de staccs es una cuantizacion de ese derivado. La model card indica que el modelo upstream es `DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF` y que no existe plantilla de chat upstream ("Chat template: none upstream"), lo que es un caveat importante para el despliegue conversacional. Tampoco hay evidencia de que los circuitos anunciados (SHA-256, QWork/1, Leanify/1) esten efectivamente presentes en los pesos: la tabla de gate marca `forward-reads-circuit` como fallo y `stock-loader` como fallo porque `Qwen35ForCausalLM` no existe en transformers.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline declarado `image-text-to-text`, aunque la ficha no documenta capacidad de vision verificada).
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Qwen3.5, no documentadas especificamente en este repositorio.
- Modo sin censura (abliterated): el modelo no aplica los filtros de rechazo tipicos del checkpoint original.
- Multi-token prediction (MTP) segun las etiquetas del repositorio, util para decodificacion especulativa.
- Soporte de tool calling: no disponible; la model card senala explicitamente que no se ha detectado slot nativo de herramientas upstream.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidad de vision: el pipeline se declara `image-text-to-text`, pero no hay documentacion que la respalde en esta ficha.

## Casos de uso

- Generacion de texto creativo sin filtros editoriales: el proceso de abliteration elimina los rechazos del checkpoint original, lo que permite usar el modelo en tareas de escritura de ficcion o guiones donde el modelo base se negaria a responder. Adecuado para entornos controlados donde el operador asume la responsabilidad del contenido.
- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_NL y Q4_K_M (6,29 y 6,50 GiB de pesos) caben en una GPU de 24 GB con margen amplio para el contexto KV, lo que permite ejecutar el modelo en una RTX 4090 o similar con llama.cpp.
- Despliegue en hardware Strix Halo: la model card documenta que la cuantizacion Q4_K_M (6.979.975.392 bytes) es el modelo 9B por defecto de HoloIO Userland en AMD Strix Halo, verificado en un ASUS ROG Flow Z13 GZ302EA (Ryzen AI MAX+ 395, Radeon 8060S) con arranque y turnos RPC en vivo.
- Prototipado de pipelines de decodificacion especulativa: la etiqueta MTP sugiere que el modelo puede aprovecharse en esquemas de prediccion multi-token, aunque no hay benchmarks publicados que cuantifiquen la ganancia.
- Evaluacion de tecnicas de abliteration: investigadores que estudien el efecto de la eliminacion de direcciones de rechazo pueden comparar este modelo con el checkpoint Qwen3.5-9B original usando los mismos prompts y cuantizaciones.
- Base para experimentos de "bake" de circuitos: el repositorio expone explicitamente una lista de trabajo abierta (host-forward, circuit-site, circuit-coverage, tool-slot, trace-return, format, base-integrity, conformance-sha256) que sirve como referencia para quien quiera reproducir o continuar el trabajo de incrustar circuitos ejecutables en pesos GGUF.
- Generacion de codigo en entornos sin restricciones de contenido: al no aplicar rechazos, el modelo puede responder a peticiones de codigo que un modelo alineado rechazaria por su tematica (por ejemplo, analisis de malware o exploits), siempre que el operador asuma la responsabilidad legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): IQ4_NL 6,29 GiB; Q4_K_M 6,50 GiB; Q6_K 8,16 GiB; Q8_0 10,00 GiB. La model card anade el total con overhead: 6,54 / 6,75 / 8,41 / 10,25 GiB respectivamente.
- GPU recomendadas: cualquier GPU con 24 GB o mas (RTX 4090, RTX 3090, A10G, L4) ejecuta las cuatro cuantizaciones; la model card confirma compatibilidad con 24 GB, 36 GB y 128 GB Strix Halo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en tarjetas de 16 GB para las cuantizaciones IQ4_NL y Q4_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp en builds HIP (AMD), Vulkan y Metal (Apple). La model card menciona TensorFold para ROCm, MLX y MPS como "coming", con PRs abiertos (#4, #5, #6) pero sin tokens generados aun desde ningun checkpoint. No se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: la model card declara explicitamente que el benchmark de throughput en Vulkan sobre hardware real esta pendiente ("real-hardware Vulkan throughput benchmark still pending").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF` | 9B | no disponible | Apache 2.0 | GGUF (4 cuantizaciones) | Abliterated, solo ingles, sin plantilla de chat upstream |
| `DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF` | 9B | no disponible | no disponible | GGUF | Modelo base directo de este repo; mismo proceso de abliteration |
| Qwen3.5-9B original (familia Qwen) | 9B | no disponible | no disponible | safetensors / GGUF | Checkpoint alineado de referencia; no es objeto de esta ficha |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado del "bake" no verificado: la model card retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos. La tabla de gate marca `stock-loader` como fallo (`Qwen35ForCausalLM` no existe en transformers) y `forward-reads-circuit` como fallo. No debe asumirse que el modelo ejecute ninguna de esas funciones.
- Sin plantilla de chat upstream: la model card indica "Chat template: none upstream". El modelo no tiene un formato de conversacion nativo, lo que complica su uso en pipelines conversacionales sin un wrapper externo.
- Sin slot nativo de herramientas: no se ha detectado soporte de tool calling en el modelo upstream, por lo que no es adecuado para agentes que dependan de function calling.
- Modelo abliterated: la eliminacion de mecanismos de rechazo implica que el modelo puede generar contenido sensible sin filtros. El operador asume la responsabilidad legal y etica del uso.
- Solo ingles: el campo `language` del repositorio es `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion, y el proceso de abliteration puede degradar la coherencia en dominios tecnicos.
- Licencia Apache 2.0 declarada, pero el modelo base tiene licencia "no disponible" en la informacion proporcionada; conviene verificar la cadena de licencias antes de uso comercial.
- Fichero `model-qwencoin-circuits.safetensors` sin manifiesto: la model card advierte que ningun manifiesto lo cubre, por lo que su contenido y proposito no estan documentados.
- Sin benchmarks de rendimiento: no hay datos de MMLU, HumanEval, GSM8K ni throughput en hardware real.
- Soporte de vision no verificado: el pipeline se declara `image-text-to-text` pero la ficha no documenta capacidad multimodal real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
