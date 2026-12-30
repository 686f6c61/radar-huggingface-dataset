# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen
Nemotron-3-Nano-30B-A3B es un modelo de lenguaje de 30.000 millones parametros totales (A3B: unos 3.000 millones activos por token) desarrollado por NVIDIA, disenado como un unico modelo unificado para tareas de razonamiento y no-razonamiento. Su caracteristica diferencial es una arquitectura hibrida que combina capas Mamba-2 con capas sigmoideas de atencion y capas Mixture-of-Experts, lo que reduce el coste de atencion cuadratica en contextos largos.

La version publicada por Xylolabs en este repositorio es una cuantizacion GGUF Q4_K_M de 22,422 GB del checkpoint BF16 original de NVIDIA, pensada para ejecucion local en `llama.cpp`. Incluye matrices `imatrix` para cuantizacion y tablas de divergencia KL frente al modelo BF16 (0,0093 en WikiText-2, 95,5 % de acuerdo Top-1), lo que permite evaluar de forma objetiva la perdida de fidelidad.

Es relevante ahora porque demuestra que un MoE de 30B con contexto de 64K o superior puede ejecutarse completo en una GPU consumer de 24 GB (RTX 4090, RTX 5090) o parcialmente en configuraciones de 32 GB, gracias a activar solo ~3B parametros por token. NVIDIA publica ademas los datasets de pre-entrenamiento y post-entrenamiento en Hugging Face, con cutoff de junio y noviembre de 2025 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 capas Mamba-2 + MoE, con capas sigmoideas de atencion (el model card se corta en 6, el numero total de capas no esta completo) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | ~3B (denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | 64K mencionado en el model card; 32K citado en el quickstart de `llama.cpp` (contexto maximo nominal no disponible) |
| Tipos de cuantizacion | Q4_K_M (22,422 GB); otros niveles tipo GGUF no detallados en la informacion disponible |
| Idiomas soportados | Ingles (en), coreano (ko) segun tags del Hub; model card original declara solo en |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | GGUF (formato original BF16: safetensors en el repo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`) |
| Autor de la cuantizacion | Xylolabs |
| Libreria | gguf / llama-cpp |
| Tamano del repositorio | 22,5 GB |

## Arquitectura y entrenamiento
El modelo base fue entrenado desde cero por NVIDIA entre septiembre y diciembre de 2025. La arquitectura es un hibrido MoE que combina 23 capas Mamba-2 y capas MoE, mas 6 capas adicionales cuya naturaleza exacta no queda recogida en la informacion disponible (la model card se interrumpe). Las capas Mamba-2 (state space model de segundo orden) reemplazan a la atencion densa en la mayoria de la profundidad, lo que reduce el coste computacional y de memoria frente a un transformer clasico de 30B con contexto 64K. El MoE activa aproximadamente 3B parametros por token, de modo que el coste de inferencia se acerca al de un modelo 3B mientras la capacidad representacional se acerca a la de un 30B.

Segun NVIDIA, el modelo es un unico checkpoint que soporta razonamiento y no razonamiento, configurable mediante un flag en la plantilla de chat: en modo razonamiento genera trazas intermedias antes de la respuesta final (mejor precision en prompts dificiles), y en modo directo omite las trazas (algo menos preciso pero mas rapido). La model card cita etiquetas think como parte del mecanismo de razonamiento del chat template, pero los detalles tecnicos del post-entrenamiento (RLHF, DPO, numero de tokens de entrenamiento) no estan disponibles en la informacion proporcionada. Los datasets de pre-entrenamiento y post-entrenamiento estan publicados en colecciones de Hugging Face, con cutoffs del 25 de junio de 2025 y 28 de noviembre de 2025 respectivamente.

## Capacidades
- Generacion de texto conversacional en ingles (y coreano segun tags) con soporte multi-turno.
- Razonamiento configurable: modo con traza intermedia y modo directo, accionable mediante `--jinja` y flag de chat template.
- Razonamiento de varios pasos y flujos de agente, segun el proposito declarado del modelo en su model card.
- Integracion con `llama.cpp` y compatibilidad con `endpoints_compatible` (formato de API tipo OpenAI).
- Capacidad de ejecucion en contexto largo (64K en 24 GB de VRAM con Q4_K_M).
- Soporte de cuantizacion imatrix de alta fidelidad (KL 0,0093 frente a BF16).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso
- Asistente de programacion en local: el modelo puede ejecutarse en una RTX 4090 con `llama-cli --jinja -c 8192 -ngl 99`, util para autocompletado, generacion de codigo y revision en entornos sin nube.
- Chat conversacional privado en estacion de trabajo: 24 GB de VRAM permiten contexto de 64K, suficiente para pegar documentacion tecnica extensa sin truncar.
- Agentes de investigacion multi-paso: el modo de razonamiento configurable y el contexto largo permiten planificar y ejecutar tareas encadenadas con historial completo.
- Prototipado de pipelines de razonamiento: usar el flag de chat template para alternar entre modo con traza y modo directo y medir coste/precision en cada caso.
- Generacion de texto en entornos air-gapped: al ser GGUF portable y no requerir dependencias de red, encaja en despliegues on-premise de administraciones o defensa (sujeto a la licencia Nemotron).
- Evaluacion de cuantizaciones: las tablas KL y Top-1 publicadas por Xylolabs sirven de referencia para validar variantes Q4_K_M frente al BF16 en tareas de WikiText-2.
- Inferencia en servidores de gama media: en GPU de 32 GB (A10, RTX 5090) se puede hacer offload completo con contexto 64K, util para servicios internos de resumen y analisis.
- Fine-tuning tipo LoRA con PEFT: aunque el foco del repo es inferencia GGUF, el checkpoint base BF16 de NVIDIA esta publicado y puede servir de punto de partida (requiere hardware de entrenamiento no disponible).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se dispone de metricas de fidelidad de la cuantizacion frente al BF16:

| Metrica | Q4_K_M Xylolabs |
|---|---|
| Tamano | 22,422 GB |
| WikiText-2 KL | 0,0093 |
| WikiText-2 Top-1 | 95,5 % |
| Held-out KL | 0,0114 |
| Held-out Top-1 | 95,4 % |

## Requisitos de hardware
- VRAM para inferencia con Q4_K_M: 22,4 GB de pesos; con KV cache, cabe en 24 GB con contexto 64K segun el autor de la cuantizacion.
- Para contexto 32K: offload parcial con 24 GB de GPU, o completo con 32 GB.
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto hasta 64K; RTX 5090 o GPU de 32 GB para offload completo; A100/H100 no son necesarias dado el tamano, pero funcionan.
- No cabe en GPUs consumer de 16 GB o menos con Q4_K_M; opciones menores tipo Q3/Q2 no estan documentadas en este repositorio.
- Opciones de despliegue: `llama.cpp` (commit `cd959ba` o superior, requerido para el soporte hibrido Mamba-2/MoE), `llama-cli -hf Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`. No se documentan recetas para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, al activar ~3B parametros por token, el coste de decodificacion tiende a acercarse al de un modelo 3B, pero no hay cifras publicadas aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B (este) | 31,58B | ~3B | 64K | NVIDIA Nemotron Open Model License | Si (Q4_K_M Xylolabs) |
| Alternativa de arquitectura MoE 30B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa hibrida Mamba 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no identifica modelos comparables con datos verificados; no se han incluido filas inventadas.

## Limitaciones y advertencias
- La model card del repo original de NVIDIA aparece truncada en la seccion de arquitectura ("6 "), por lo que el numero exacto de capas de atencion y el contexto maximo nominal no se pueden confirmar aqui.
- Idiomas: la model card original declara solo ingles; los tags del Hub anaden coreano, pero el soporte real y su calidad no estan documentados.
- Riesgo de alucinacion: no hay datos publiados de evaluacion de factualidad ni tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgo para este modelo.
- Licencia: NVIDIA Nemotron Open Model License, con restricciones especificas (ver LICENSE y NOTICE del repo); no es una licencia permisiva tipo Apache 2.0, conviene revisar los terminos antes de uso comercial.
- Modo razonamiento: desactivar las trazas reduce la precision en prompts dificiles segun NVIDIA; no forzar el modo directo en tareas que requieran razonamiento.
- El quickstart recomienda `-c 8192` por defecto; usar 32K o 64K exige comprobar VRAM disponible y version de `llama.cpp` (commit `cd959ba` o superior).
- La cuantizacion Q4_K_M introduce una divergencia KL pequena pero no nula (0,0093-0,0114); para tareas muy sensibles se recomienda BF16.
- No se ha verificado en este repositorio el soporte de tool calling/function calling; los tags incluyen `endpoints_compatible` pero no documentan esquema de herramientas.
- La cuantizacion pertenece a un tercero (Xylolabs), no a NVIDIA; los problemas de reproducibilidad deben reportarse contra el repo de Xylolabs.

## Enlaces
- Repositorio GGUF (Xylolabs): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base BF16 (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-gguf/
- Paper (arXiv 2512.20848): https://arxiv.org/abs/2512.20848
- Paper adicional citado en tags (arXiv 2512.20856): https://arxiv.org/abs/2512.20856
- Pagina Nemotron Developer: https://developer.nvidia.com/nemotron
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Coleccion datasets de pre-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion datasets de post-entrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Demo de chat NVIDIA: https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repo `llama.cpp` (commit cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
