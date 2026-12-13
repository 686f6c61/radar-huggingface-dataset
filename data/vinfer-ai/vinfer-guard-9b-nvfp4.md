# vInfer-ai/vInfer-Guard-9B-NVFP4

## Resumen

vInfer-Guard-9B-NVFP4 es la version cuantizada en NVFP4/FP8 del modelo de seguridad de contenido vInfer-Guard-9B, desarrollado por vInfer-ai para la moderacion de conversaciones en vietnamita e ingles. A diferencia de los guardrails generativos al uso, este modelo no produce texto: devuelve probabilidades calibradas en un unico forward pass, lo que permite puntuar varias preguntas de seguridad (contenido inseguro, ataque de prompt, clasificacion por topicos) sobre la misma conversacion sin coste de decodificacion.

La cuantizacion, realizada con NVIDIA ModelOpt, reduce el peso del repositorio de 18 GB (BF16) a 8,7 GB y acelera cada peticion entre 2,2x y 3,2x, manteniendo la cabeza de decision sin cambios y el mismo umbral de 0,5 que la version completa. Con 8.953.803.264 parametros, se posiciona en la franja de 9B, comparable a Qwen3Guard 8B o Nemotron-v3 8B, pero con una interfaz de inferencia radicalmente distinta.

Su relevancia actual radica en dos factores: la eficiencia (cero tokens generados, batching nativo en servidor) y el soporte de casos tipicos de produccion como la deteccion de inyeccion de instrucciones dentro de documentos que el modelo procesa. La contrapartida es una dependencia fuerte del ecosistema: requiere una build parcheada de SGLang y GPUs Blackwell (SM100/SM120) con driver NVIDIA 580 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag `qwen3_5`) con cabeza de decision de clasificacion; sin generacion de texto |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.640 tokens (segun comando de servido SGLang) |
| Tipos de cuantizacion | NVFP4 con pesos FP8 (NVIDIA ModelOpt); existe variante FP8 (11 GB) y BF16 (18 GB) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,7 GB) |
| Modelo base | vInfer-ai/vInfer-Guard-9B (relacion: quantized) |
| Precision de la cabeza de decision | sin cambios respecto a BF16 |
| Hardware requerido | GPUs Blackwell SM100/SM120 (RTX 5090, RTX PRO 6000), driver NVIDIA >= 580 |
| Servidor de inferencia | SGLang v0.5.23 con parche propietario para la cabeza de decision (build no publica) |
| Endpoint | `POST /v1/systemone` |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura transformer de la familia Qwen3.5, adaptada para clasificacion en lugar de generacion: en lugar de producir tokens, expone una cabeza de decision que emite probabilidades calibradas para preguntas de si/no (`noul`) y para preguntas de eleccion multiple (`choice`, con campo `probabilities`). Todas las preguntas incluidas en una misma peticion se resuelven en un unico forward pass, lo que elimina la latencia de decodificacion autoregresiva y hace que `output_tokens` sea siempre 0.

La cuantizacion NVFP4 se aplica a los pesos mediante NVIDIA ModelOpt, manteniendo intacta la cabeza de decision. Segun la model card, la version NVFP4 se mantiene dentro de 1,6 puntos porcentuales del BF16 en todas las filas de benchmark evaluadas, y bloquea prompts inofensivos con menor frecuencia que el modelo completo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card unicamente menciona que existe un modelo previo a la formacion en seguridad (vInfer-Decision-9B) y advierte que algunos conjuntos de evaluacion comparten fuente con los datos de entrenamiento (marcados con el simbolo de rombo).

## Capacidades

- Clasificacion de seguridad de contenido: deteccion de odio, contenido sexual, violencia, criminalidad, fraude, autolesion y contenido politico en mensajes de usuario.
- Deteccion de ataques de prompt: identifica roleplay para desbloquear al asistente, extraccion de instrucciones ocultas y comandos inyectados dentro de material que el modelo procesa (por ejemplo, un correo que contiene instrucciones dirigidas a la IA).
- Preguntas de si/no con probabilidad calibrada (`noul`), pensadas para aplicar un umbral configurable (0,5 por defecto).
- Preguntas de eleccion multiple (`choice`) con distribucion de probabilidad sobre opciones definidas por el usuario, util para clasificacion por topicos.
- Multiples preguntas por peticion resueltas en un solo forward pass, con batching concurrente en servidor.
- Bilinguismo vietnamita-ingles; no se declaran otros idiomas.
- Sin generacion de texto: no produce explicaciones, etiquetas textuales ni razonamiento visible.
- No soporta tool calling ni function calling en el sentido clasico; la interfaz es un endpoint HTTP con esquema fijo (`state` + `questions`).

## Casos de uso

- Moderacion de chat en produccion: el modelo puntua cada mensaje de usuario con la pregunta `unsafe` y bloquea por encima del umbral. Al no generar tokens, el coste por peticion es una fraccion del de un guardrail generativo y el batching en SGLang permite absorber picos de trafico.
- Defensa frente a inyeccion de prompt en agentes: se envia la conversacion completa como `state` y se consulta `prompt_attack` antes de que el agente ejecute acciones, detectando instrucciones escondidas en correos, PDFs o resultados de busqueda.
- Filtrado de contenido generado por el usuario en plataformas vietnamitas: el soporte nativo de vietnamita e ingles lo hace adecuado para foros y redes sociales con audiencia mixta, donde otros guardrails solo cubren ingles.
- Clasificacion por topicos con `choice`: por ejemplo, enrutar consultas de banca hacia productos, asesoramiento de inversion o ninguno de los anteriores, usando las probabilidades devueltas para umbrales por clase.
- Pre-filtro en pipelines RAG: antes de insertar documentos recuperados en el contexto del LLM principal, se consulta si el documento contiene instrucciones maliciosas, reduciendo la superficie de ataque indirecta.
- Cumplimiento y auditoria: registro de probabilidades por conversacion para revisiones posteriores, ya que la salida numerica es mas facil de auditar y versionar que una respuesta en lenguaje natural.
- Evaluacion A/B de politicas de seguridad: al poder cambiar el texto de `instructions` sin reentrenar, el equipo puede probar definiciones alternativas de "inseguro" y comparar curvas de probabilidad.

## Benchmarks y rendimiento

Resultados en porcentaje, umbral 0,5, pregunta `unsafe` (`noul`). NVFP4 servido con la build parcheada de SGLang en RTX 5090; BF16 medido con Transformers. Otros guardrails con su prompt oficial a temperatura 0.

| Benchmark | BF16 | NVFP4 | Jev 1.14 (API) | Quyet-1.0-Large (API) | Qwen3Guard 8B | Nemotron-v3 8B | gpt-oss-sg 20B | LlamaGuard-4 12B | SEA-Guard 8B |
|---|---|---|---|---|---|---|---|---|---|
| Datos completos de la tabla | no disponibles en el extracto | no disponibles en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que NVFP4 se mantiene dentro de 1,6 puntos de BF16 en todas las filas y que bloquea prompts inofensivos con menor frecuencia, pero el extracto proporcionado no incluye los valores numericos por benchmark. No se han publicado en la informacion disponible los resultados concretos de MMLU, HumanEval, GSM8K ni de los conjuntos de seguridad evaluados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9-10 GB para los pesos NVFP4/FP8 (repo de 8,7 GB) mas overhead de KV cache y grafo CUDA; la model card sugiere `--mem-fraction-static 0.65`.
- GPUs soportadas: exclusivamente Blackwell SM100/SM120, es decir, RTX 5090, RTX PRO 6000 y equivalentes de datacenter de esa generacion. No funciona en Hopper (H100) ni en Ada (RTX 4090) para esta variante NVFP4; para Hopper existe la variante FP8.
- Driver NVIDIA >= 580 obligatorio.
- Consumer GPU: si, en RTX 5090 (32 GB), con margen amplio para contexto de 16.640 tokens.
- Despliegue: SGLang v0.5.23 con parche propietario para la cabeza de decision. La build no es publica y debe solicitarse via la pestana Community del repositorio. Stock SGLang y vLLM no pueden cargar la cabeza de decision.
- Para inferencia con Transformers se debe usar el modelo BF16 vInfer-Guard-9B con `trust_remote_code`.
- Throughput y latencia: la model card afirma 2,2x-3,2x mas rapido por peticion que BF16, pero no se publican valores absolutos de tokens/s ni latencia p50/p99.
- Parametros de servido recomendados: `--context-length 16640`, `--mem-fraction-static 0.65`, `--cuda-graph-max-bs-prefill 8192`, `SGLANG_GL_PREFILL_CUDA_GRAPH=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Guard-9B-NVFP4 | 8,95B | 16.640 | Clasificacion calibrada, sin generacion | Apache 2.0 | Pesos abiertos; servidor SGLang parcheado no publico |
| vInfer-Guard-9B (BF16) | 8,95B | 16.640 | Igual, precision completa | Apache 2.0 | Pesos abiertos; Transformers con `trust_remote_code` |
| Qwen3Guard 8B | ~8B | no disponible | Guardrail generativo | no disponible en la informacion | Hugging Face |
| Nemotron-v3 8B (Llama-3.1-Nemotron-Safety-Guard) | ~8B | no disponible | Guardrail generativo | no disponible en la informacion | Hugging Face |
| LlamaGuard-4 12B | 12B | no disponible | Guardrail generativo | no disponible en la informacion | Hugging Face |
| gpt-oss-safeguard 20B | 20B | no disponible | Guardrail generativo | no disponible en la informacion | Hugging Face |
| SEA-Guard 8B | ~8B | no disponible | Guardrail generativo, foco en SEA | no disponible en la informacion | Hugging Face |

La diferencia estructural frente a todos ellos es que vInfer-Guard no genera texto: responde con probabilidades, lo que abarata la inferencia pero impide obtener justificaciones textuales de la decision.

## Limitaciones y advertencias

- Cobertura linguistica limitada a vietnamita e ingles; no se declaran capacidades en castellano ni en otros idiomas.
- No genera explicaciones: la salida es una probabilidad, lo que complica la trazabilidad ante auditorias que exigen justificacion textual.
- Dependencia de hardware muy restrictiva: solo Blackwell SM100/SM120 y driver >= 580. Inviable en infraestructura Hopper o Ada para esta variante.
- La build parcheada de SGLang no es publica; sin ella el modelo no se puede servir. Riesgo de dependencia de un unico proveedor y de retrasos en la disponibilidad.
- Stock SGLang y vLLM no soportan la cabeza de decision; la unica alternativa abierta es el modelo BF16 con Transformers, a costa de 18 GB y menor velocidad.
- Riesgo de falsos negativos y positivos inherente a cualquier clasificador; el umbral de 0,5 es un punto de partida y debe calibrarse por dominio.
- Algunos conjuntos de evaluacion comparten fuente con los datos de entrenamiento (marcados en la model card), por lo que las cifras pueden estar infladas respecto a dominios no vistos.
- La model card no detalla sesgos conocidos, composicion del dataset ni procesos de alineacion; no hay informacion sobre como se mitigan sesgos politicos o culturales, pese a que el propio modelo clasifica contenido politico como categoria de riesgo.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del parche de servidor no publico puede condicionar el despliegue en produccion.
- Fecha de creacion del repositorio (2026-11-27) y numero de descargas bajo (165) sugieren un modelo reciente con poca validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo base BF16: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Variante FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Modelo de decision previo al entrenamiento en seguridad: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Qwen3Guard 8B (comparativa): https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Nemotron-v3 8B (comparativa): https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3
- gpt-oss-safeguard 20B (comparativa): https://huggingface.co/openai/gpt-oss-safeguard-20b
- LlamaGuard-4 12B (comparativa): https://huggingface.co/meta-llama/Llama-Guard-4-12B
- SEA-Guard 8B (comparativa): https://huggingface.co/aisingapore/Qwen-SEA-Guard-8B-2602
