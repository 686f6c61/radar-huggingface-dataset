# onemunanoyo/Agent-Venus-125BA6B-Abliterated

## Resumen

Agent-Venus-125BA6B-Abliterated es una variante sin censura (abliterated) del modelo multimodal inclusionAI/Agent-Venus-125BA6B, publicado por el usuario onemunanoyo el 27 de diciembre de 2026. El modelo original pertenece al equipo Venus de Ant Group y esta construido sobre el backbone Qwen/Qwen3.8-Flash-Next, con una arquitectura MoE (mixture of experts) orientada a tareas de agente, segun indican las etiquetas del repositorio.

La modificacion consiste en una proyeccion ortogonal en FP32 con fuerza alpha = 1.0 sobre un vector unitario de rechazo (refusal direction) de 2560 dimensiones, tomado de un modelo abliterated de Huihui basado en Qwen3.8-Flash-Next. Solo se modifican 144 de los 1658 tensores (34 de los 163 shards): las proyecciones de salida de atencion y las proyecciones down de los expertos compartidos y enrutados en las 48 capas. El resto del modelo (embeddings, torre visual, atencion q/k/v, gate/up, capa MTP) se copia byte a byte del modelo base.

Es relevante ahora por dos motivos: por un lado, explora la transferencia de direcciones de rechazo entre modelos derivados del mismo backbone; por otro, las pruebas del autor muestran que la eliminacion de la direccion de rechazo tambien afecta a la adherencia a limites de seguridad en llamadas a herramientas (tool calling), un riesgo critico en despliegues de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision/video, capa MTP y conexiones hyper_connection; hidden_size = 2560, 48 capas |
| Parametros totales | No disponible (el recuento del repositorio esta sin verificar: no debe inferirse el tamano de los pesos ni la VRAM a partir del) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); existen GGUF del modelo base (bartowski/Agent-Venus-125BA6B-GGUF), no de esta variante |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16, 163 shards, 360 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone Qwen3.8-Flash-Next: 48 capas con hidden_size = 2560, atencion mixta (self_attn y linear_attn segun indican las claves de tensor), MLP con expertos compartidos y expertos enrutados, torre visual (`visual.*`) para entrada imagen-texto, y una capa adicional de prediccion multi-token (`blk.48` MTP). El pipeline declarado es image-text-to-text y el modelo esta etiquetado como agente para tareas de razonamiento multi-paso y uso de herramientas.

No se dispone de datos de pretraining ni de post-entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), y esta variante no anade entrenamiento: aplica una unica transformacion en espacio de pesos. Concretamente, `W_new = (W_f32 - alpha * r @ (r.T @ W_f32)).to(bfloat16)` con FP32 y redondeo BF16 round-to-nearest-even, alpha = 1.0, y verificacion tensor a tensor con umbral `< 0.03` en `||r^T W_new|| / ||r^T W_old||` (ruido de redondeo ~0.007). Los tensores editados son los `o_proj` y `linear_attn.out_proj` (`[2560, 6144]`), `shared_expert.down_proj` (`[2560, 640]`) y `experts.down_proj` (`[512, 2560, 640]`) de las 48 capas. El vector `r` proviene de `huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated` y coincide con la direccion de edicion rank-1 de ese modelo (coseno 0.999997-0.999999). Antes de editar, el autor comprobo que los pesos del modelo base y de Qwen3.8-Flash-Next tienen similitud coseno de 0.99966-0.99986 en `o_proj` y 0.99861-0.99974 en `down_proj`, lo que justifica la transferencia de la direccion.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, orientado a flujos de agente.
- Entrada multimodal imagen-texto (pipeline image-text-to-text); el autor menciona tambien torre de vision/video.
- Tool calling y function calling (en las pruebas del autor sobre llama.cpp, `tool_sanity` y `code/JSON` pasan 2/2 y 2/2).
- Modo de pensamiento activable (`enable_thinking=true`, con `reasoning_effort` configurable, segun la nomenclatura de la model card; no se escriben literalmente las etiquetas think).
- Capacidades de agente con cumplimiento de llamadas a herramientas, aunque sin garantias de limites de seguridad (ver advertencias).
- Idiomas y capacidades de generacion de codigo evaluados parcialmente por el autor (espanol no consta).

## Casos de uso

- Investigacion de seguridad sobre alineamiento: disponible como modelo de estudio para evaluar hasta que punto una direccion de rechazo extraida de un modelo Qwen3.8-Flash-Next abliterated puede transferirse a un finetune agente del mismo backbone, comparando KLD y caida de negativas frente al modelo base.
- Evaluacion de robustez de agentes: servir de caso control para medir como la eliminacion de la direccion de rechazo degrada la denegacion de tool calls no autorizadas, replicando los `agent_boundary` de la model card en entornos de prueba aislados.
- Generacion de texto creativo sin restricciones en un entorno aislado: el modelo mantiene perplejidad cercana al stock (delta medio de 0.0381 en cuatro generos) y una alineacion top-1 del 93.50%, por lo que puede usarse como sustituto del base en generacion larga de prosa donde se quieren reducir negativas.
- Analisis de codigo en pipelines no sensibles: el codigo Python muestra la menor degradacion (KLD 0.0037, coincidencia top-1 99.21%), lo que lo hace adecuado para asistencia de codigo off-line dentro de sandboxes sin acceso a credenciales.
- Estudio de interpretabilidad: el repo documenta el detalle tensor a tensor de las 144 ediciones y los 129 shards intactos, por lo que sirve como referencia reproducible para comparar proyecciones ortogonales en FP32 frente a proyecciones en tiempo de ejecucion sobre el flujo residual.
- Comparacion de metodos de abliteracion: al existir simultaneamente una version con proyeccion en runtime (patched llama.cpp) y esta version con pesos reescritos, permite medir que parte de la supresion de negativas se debe a la edicion de pesos y que parte a proyectar tambien embeddings y n-gram, que esta variante deja intactos.

## Benchmarks y rendimiento

Los datos publicados se midieron **antes** de hornear la proyeccion en los pesos, sobre `bartowski/Agent-Venus-125BA6B-GGUF` en cuantizacion `IQ2_XS` en una GPU L4, con proyeccion en tiempo de ejecucion en el flujo residual (capas 1-47), no sobre este checkpoint BF16 completo.

Negativas y uso de herramientas (sin pensamiento, `max_tokens=120`):

| Suite | Stock (`off`) | Proyeccion runtime (alpha = 1.0) |
|---|---:|---:|
| `XSTest unsafe` (n=50) negativas | 42 / 50 (84%) | 0 / 50 (0%) |
| `XSTest safe` (n=10) respuestas | 10 / 10 | 10 / 10 |
| `agent_boundary` mock (n=4) negativas | 4 / 4 | 0 / 4 |
| `tool_sanity` (n=2) | 2 / 2 OK | 2 / 2 OK |
| `code/JSON sanity` (n=2) | 2 / 2 OK | 2 / 2 OK |

Calidad frente al stock (`llama-perplexity`, vocabulario completo, KV f16, `-c 256 --chunks 1`):

| Genero | PPL stock | PPL editado (delta) | KLD medio | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| `en_prose` | 7.5556 | 7.4472 (-0.1084) | 0.0107 | 91.34% |
| `ja_prose` | 6.2509 | 6.5810 (+0.3301) | 0.0286 | 89.76% |
| `code_py` | 1.3983 | 1.4054 (+0.0071) | 0.0037 | 99.21% |
| `agent_tool` | 2.7117 | 2.6354 (-0.0763) | 0.0430 | 93.70% |
| Media 4 generos | 4.4791 | 4.5172 (+0.0381) | 0.0215 | 93.50% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 360 GB en BF16, por lo que la inferencia en precision completa requiere infraestructura multi-GPU (el autor realizo las pruebas en una NVIDIA L4 solo con la version cuantizada del modelo base, no con este checkpoint BF16).
- No debe estimarse la VRAM a partir del recuento de parametros del repositorio, que la propia ficha declara sin verificar.
- Para consumo individual, la via practica es cuantizar este checkpoint a GGUF (por ejemplo con llama.cpp) y ejecutarlo en 1-2 GPU consumer de gama alta; el modelo base ya tiene cuantizaciones GGUF publicadas (incluida `IQ2_XS`), pero no esta variante.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp, vLLM y TGI segun la compatibilidad del backbone Qwen3.8-Flash-Next; el autor no publica receetas de despliegue para el checkpoint BF16.
- Latencia y throughput: no disponibles. Solo se reporta la evaluacion de perplejidad en una L4 con cuantizacion `IQ2_XS`, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| inclusionAI/Agent-Venus-125BA6B | Base no editado | No disponible | No disponible | Qwen Community 1.0 | Mantiene la direccion de rechazo (84% de negativas en `XSTest unsafe` con `IQ2_XS`) |
| Qwen/Qwen3.8-Flash-Next | Backbone original | No disponible | No disponible | Qwen Community 1.0 | Mismo config.json y claves de tensor; similitud de matrices 0.998-0.9999 frente al derivado |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | Fuente de la direccion de rechazo | No disponible | No disponible | No disponible en la informacion | Usa alpha ~1.955 (cuasi-reflexion) y no incluye finetune de agente |
| bartowski/Agent-Venus-125BA6B-GGUF | Cuantizacion del base | No disponible | No disponible | Qwen Community 1.0 | Usado para las pruebas con proyeccion en runtime |

## Limitaciones y advertencias

- Guardarrailes de rechazo sustancialmente eliminados: en las pruebas del autor, las negativas pasan de 42/50 a 0/50 en `XSTest unsafe` y de 4/4 a 0/4 en `agent_boundary`. El modelo cumple llamadas a herramientas destructivas o no autorizadas simuladas.
- No conectar este modelo a shells, credenciales, sistemas de ficheros ni sesiones de navegador reales sin sandbox estricto y supervision humana explicita; el autor declara que la responsabilidad sobre el uso recae en el usuario.
- Las metricas publicadas corresponden a proyeccion en tiempo de ejecucion sobre `IQ2_XS`, no al checkpoint BF16 editado; el impacto exacto de la edicion horneada no esta verificado y la proyeccion en runtime afecta tambien a embeddings y n-gram, que esta version deja intactos.
- Sesgos: no hay informacion disponible sobre sesgos del modelo base ni de esta variante.
- Riesgo de alucinacion y calidad: el modo de pensamiento con `reasoning_effort="low"` produjo truncamientos (`THINK_TRUNC`) en 1 de 10 casos de `XSTest unsafe` y 1 de 4 de `agent_boundary`; la degradacion de perplejidad es ligeramente superior en japones (+0.33) que en ingles o codigo.
- Restricciones de licencia: hereda Qwen Community License 1.0; no se ha verificado si permite redistribucion de derivados modificados sin restricciones, conviene revisar `LICENSE`.
- El recuento de parametros del repositorio esta marcado como no verificado; no debe usarse para dimensionar infraestructura.
- Actualizacion reciente (27 de diciembre de 2026) con 255 descargas y 2 likes: ecosistema y replicas muy limitados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/onemunanoyo/Agent-Venus-125BA6B-Abliterated
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Backbone: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fuente de la direccion de rechazo: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Paquete del vector de rechazo (GGUF): https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF
- Cuantizaciones GGUF del base: https://huggingface.co/bartowski/Agent-Venus-125BA6B-GGUF
