# wchai/swe-pretrain-swarm-recipe-22.8m

## Resumen

`wchai/swe-pretrain-swarm-recipe-22.8m` es el checkpoint de 22,8 millones de parametros no de embedding (56,3 millones totales) de la escalera de modelos SWE-PreTrain, una familia de modelos causales entrenados desde cero para tareas de ingenieria de software y agentes de codigo. Lo desarrolla el autor independiente wchai y se distribuye con licencia MIT. Su interes no reside en el rendimiento absoluto, sino en servir como punto de partida de una escalera que escala hasta 905 millones de parametros con una receta de entrenamiento y evaluacion comun y reproducible.

La arquitectura es una variante propia denominada Inkling 2 Mini en pasada unica (`loop_num_passes = 1`), con atencion hibrida deslizante/completa en proporcion 5:1, ventana deslizante de 1.024 tokens, convoluciones cortas causales de 4 taps, atencion con sinks por cabeza y proyecciones de lag relativo. El contexto declarado es de 32.768 tokens y el vocabulario tambien de 32.768, con un tokenizador byte-level BPE propio llamado CopyTikTok.

El modelo ha sido entrenado durante una epoca sobre la mezcla SWE-PreTrain (62.884.675.584 tokens en 119.943 pasos) y se evalua con metricas especificas del dominio: AgenticBPB sobre argumentos JSON de tool calls y SWE-bench Verified en un arnes offline alineado. Es relevante ahora como referencia de investigacion para estudiar como escala la capacidad agentica de codigo en modelos muy pequenos con una receta controlada, no como sustituto de un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 Mini causal de pasada unica (atencion hibrida 5:1 deslizante/completa, convs cortas de 4 taps, Block Attention Residuals) |
| Parametros totales | 56.341.505 (56,3M) |
| Parametros activos | no disponible (no es MoE) |
| Parametros no de embedding | 22.787.073 (22,8M) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (checkpoint original en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict PyTorch float32, `weights_only=True`) + `config.json`; existe version `transformers` con `model.safetensors` en el repo hermano `-hf` |
| Capas / oculto / intermedio MLP | 12 / 512 / 576 |
| Cabezas de atencion / KV / dim por cabeza | 8 / 2 / 64 |
| Vocabulario | 32.768 (tokenizador propio `CopyTikTok` byte-level BPE, `custom_tok.json`) |
| Ventana deslizante | 1.024 tokens (`rel_extent = 1.024`) |
| Block Attention Residuals | `block_size = 3` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Inkling 2 Mini en configuracion de una sola pasada. La atencion combina capas deslizantes y completas en proporcion 5:1 con ventana de 1.024 tokens, incorpora sinks de atencion por cabeza, proyecciones de lag relativo y clipping L2 sobre Q/K/rel. Ademas de la atencion, el bloque incluye convoluciones cortas causales de 4 taps (`static_sconv` y `dynamic_sconv`), un mecanismo SmearGate aislado por `<eos>` y Block Attention Residuals con `block_size = 3`. Los MLP son SwiGLU con softcap en la compuerta (`gate_cap = 4.0`) y en la proyeccion up (`up_cap = 25.0`), y se aplica SublayerScale(2.0, 0.5). Los embeddings usan DualSurface plegado y la cabeza LM esta desligada de los embeddings (16,7M + 16,7M parametros).

El entrenamiento se realizo desde cero sobre la mezcla SWE-PreTrain durante una epoca completa: 119.943 pasos y 62.884.675.584 tokens. No se documentan en la informacion disponible fases de RLHF, DPO ni ajuste por preferencias; el checkpoint es resultado de preentrenamiento sobre la mezcla citada. El tokenizador tambien se entreno desde cero y es lossless, byte-level BPE de 32.768 entradas con un componente `SystemBodyMacro` orientado a la estructura de sesiones de agente. El paquete de inferencia `swe_pretrain.models` ejecuta en PyTorch puro y activa kernels FlashAttention-3 de Hopper o kernels Triton en GPUs CUDA Linux compatibles.

## Capacidades

- Generacion de texto causal en ingles con contexto de hasta 32.768 tokens.
- Generacion de tool calls en formato estructurado (spans `<tool_call>...</tool_call>`), el objetivo principal de la receta.
- Razonamiento agentico multi-paso orientado a resolucion de issues de repositorios (inspeccion de tests, edicion de codigo, ejecucion de herramientas).
- Modo de razonamiento previo a la respuesta mediante etiquetas think, excluidas de la metrica principal de evaluacion.
- Formato de chat con cabeceras `start_header_id`/`end_header_id` y terminadores `eot_id`.
- Capacidad de codigo y comprension de estructura de repositorios derivada de la mezcla SWE-PreTrain.
- Soporte de evaluacion estandarizada sobre el split de desarrollo publico de SWE-PreTrain (495 sesiones).
- No se documentan capacidades de vision, audio, matemáticas avanzadas ni soporte multilingue mas alla del ingles.

## Casos de uso

- Investigacion sobre escalado de capacidad agentica: el modelo sirve como escalon base de una escalera de 22,8M a 905M parametros con receta y metricas identicas, lo que permite estudiar la relacion entre tamano y AgenticBPB sin confundir variables.
- Generacion de argumentos JSON para tool calls en prototipos: el checkpoint esta optimizado explicitamente para `bpb_tool_args`, por lo que es util para validar pipelines de function calling en entornos de laboratorio antes de pasar a modelos mayores de la misma familia.
- Baseline de referencia en experimentos de agentes de codigo: con 3,30% de resolucion en el subset de 91 tareas de SWE-bench Verified, sirve como suelo de comparacion para tecnicas de prompting, decodificacion o andamiaje agentico.
- Pruebas de tokenizadores y formatos de sesion: al incluir un tokenizador byte-level BPE propio con `SystemBodyMacro`, permite experimentar con la representacion de sesiones de agente (system, user, thinking, tool calls, tool responses) de forma aislada.
- Desarrollo y depuracion del paquete `swe_pretrain`: el modelo es el checkpoint mas ligero de la familia y permite ejecutar el flujo completo de carga, generacion y scoring en CPU o en una sola GPU consumer.
- Educacion y divulgacion: su tamano reducido (0,2 GB, 12 capas, oculto 512) permite inspeccionar y explicar mecanismos modernos de atencion hibrida, sinks y convoluciones cortas en un modelo que cabe en memoria de cualquier portatil.
- Validacion de kernels: sirve para comprobar la ruta de kernels FlashAttention-3/Triton del paquete frente a la ruta PyTorch pura con `use_fast_kernels=False`.

## Benchmarks y rendimiento

Resultados publicados por el autor. AgenticBPB es bits por byte UTF-8 sobre argumentos JSON de tool calls en el split de desarrollo publico de 495 sesiones (menor es mejor). SWE-bench Verified pass@1 medido a temperatura 0,7 en arnes offline alineado.

| Modelo | No embedding | Total | Dev AgenticBPB | SWE-bench Verified subset91 | SWE-bench Verified (484 tareas) |
|---|---:|---:|---:|---|---|
| **swe-pretrain-swarm-recipe-22.8m** | 22.787.073 | 56.341.505 | 0,13159 | 3,30% (3/91, K=1); 1,32% pass@1 / 6,59% pass@5 (K=5) | no evaluado |
| swe-pretrain-swarm-recipe-103m | 102.569.473 | 152.901.121 | 0,10609 | 8,79% (8/91, K=1); 7,91% pass@1 / 25,27% pass@5 (K=5) | no evaluado |
| swe-pretrain-swarm-recipe-341m | 341.099.521 | 408.208.385 | 0,08638 | 25,27% (23/91) | 5,58% (27/484) |
| swe-pretrain-swarm-recipe-905m | 905.353.729 | 1.039.571.457 | 0,07955 | 37,36% (34/91) | 8,88% (43/484) |

Desglose del split de desarrollo (495 sesiones) para el modelo de 22,8M:

| Metrica | Valor | Descripcion |
|---|---:|---|
| `bpb_tool_args` (AgenticBPB) | 0,13159 | Bits por byte UTF-8 en argumentos JSON de tool calls |
| `bpb_tool_call` | 0,11899 | Spans completos `<tool_call>...</tool_call>` |
| `bpb` | 0,13789 | Tokens de salida del asistente excluyendo etiquetas think iniciales |
| `bpb_reply` | 0,27546 | Texto de respuesta sin tool call y cierre `eot_id` |
| `bpb_all` | 0,29054 | Todos los tokens de la sesion (system, user, thinking, tool calls, respuestas de herramienta) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en float32 ocupa aproximadamente 225 MB (56,3M parametros x 4 bytes), por lo que cabe holgadamente en cualquier GPU con 1 GB o mas; no se documentan variantes cuantizadas.
- GPU recomendadas: cualquier GPU CUDA; se activan kernels FlashAttention-3 en GPUs Hopper (H100) y kernels Triton en GPUs CUDA Linux compatibles. Tambien funciona en CPU con PyTorch puro.
- Cabe en GPU consumer: si, en cualquier RTX o incluso en iGPU con suficiente memoria; el cuello de botella es el contexto de 32.768 tokens, no los pesos.
- Opciones de despliegue: paquete `swe_pretrain` (`pip install -e ./swe-pretrain`) con `swe_pretrain.models.load`; tambien carga directa con `torch.load("model.pt", map_location="cpu", weights_only=True)`. La version `transformers` esta en `wchai/swe-pretrain-swarm-recipe-22.8m-hf` con `trust_remote_code=True`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Flags utiles: `use_fast_kernels=False` o `SWE_PRETRAIN_NO_FAST_KERNELS=1` para forzar la ruta PyTorch pura; el scoring distribuido admite `--gpus 8`.

## Comparativa con modelos similares

La comparacion mas directa es dentro de la propia escalera SWE-PreTrain, ya que no se dispone de datos de modelos externos de tamano comparable en la informacion proporcionada.

| Modelo | No embedding | Total | Contexto | Dev AgenticBPB | SWE-bench subset91 | Licencia |
|---|---:|---:|---:|---:|---|---|
| swe-pretrain-swarm-recipe-22.8m | 22,8M | 56,3M | 32.768 | 0,13159 | 3,30% | MIT |
| swe-pretrain-swarm-recipe-103m | 102,6M | 152,9M | no disponible | 0,10609 | 8,79% | no disponible |
| swe-pretrain-swarm-recipe-341m | 341,1M | 408,2M | no disponible | 0,08638 | 25,27% | no disponible |
| swe-pretrain-swarm-recipe-905m | 905,4M | 1.039,6M | no disponible | 0,07955 | 37,36% | no disponible |

La comparacion con modelos externos de proposito general (por ejemplo, modelos de menos de 100M parametros de otras familias) no esta disponible en la informacion proporcionada, y las metricas AgenticBPB y SWE-bench subset91 no son directamente trasladables a resultados publicados de terceros.

## Limitaciones y advertencias

- Rendimiento muy bajo en resolucion real de tareas: 3,30% en el subset de 91 tareas de SWE-bench Verified y 1,32% pass@1 en la configuracion K=5. No es apto para uso en produccion como agente autonomo.
- Solo ingles: la model card declara unicamente `en`; no hay evidencia de capacidad multilingue.
- Riesgo alto de alucinacion y de tool calls malformados dado el reducido numero de parametros y la naturaleza de preentrenamiento sin ajuste por preferencias documentado.
- El modelo no ha sido evaluado en el conjunto completo de 484 tareas de SWE-bench Verified, solo en el subset de 91, lo que limita la comparabilidad con resultados publicos de terceros.
- No se documentan fases de alineacion (RLHF/DPO) ni filtros de seguridad; no hay garantias sobre sesgos, contenido danino o robustez frente a prompts adversarios.
- El formato de pesos original es un `state_dict` float32 con embeddings DualSurface plegados; requiere el paquete `swe_pretrain` o la version `-hf` con `trust_remote_code=True`, lo que implica ejecutar codigo del autor.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones de seguridad y la baja calidad de salida desaconsejan cualquier despliegue comercial directo.
- Las metricas AgenticBPB y el arnes offline son especificos del proyecto SWE-PreTrain; no son directamente comparables con cifras de benchmarks estandar de la industria.
- El contexto de 32.768 tokens es nominal; no se documenta el rendimiento efectivo en el extremo de la ventana ni pruebas de aguja en pajar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-22.8m
- Version en formato transformers: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-22.8m-hf
- Repositorio del proyecto SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
- No se han encontrado en la busqueda web papers, blogs, demos ni otros repositorios adicionales asociados al modelo.
