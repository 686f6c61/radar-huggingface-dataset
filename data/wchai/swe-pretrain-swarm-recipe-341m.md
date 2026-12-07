# wchai/swe-pretrain-swarm-recipe-341m

## Resumen

`wchai/swe-pretrain-swarm-recipe-341m` es un checkpoint de 341,1 millones de parametros no de embedding (408,2M totales) perteneciente a la escalera de modelos "swarm recipe" del proyecto SWE-PreTrain, desarrollado por el autor independiente wchai. Se trata de un modelo causal de lenguaje entrenado desde cero especificamente para tareas de agente de codigo sobre repositorios de software, no un modelo de proposito general. Su arquitectura es una variante propia denominada Inkling 2 Mini de una sola pasada, con atencion hibrida deslizante/completa en proporcion 5:1.

El modelo resuelve el problema de generar llamadas a herramientas (tool calls) y razonamiento sobre issues de repositorios con un coste computacional muy bajo, lo que lo hace adecuado para entornos con recursos limitados o para investigacion sobre agentes de codigo a pequena escala. Su contexto es de 32.768 tokens y emplea un tokenizador byte-level BPE propio de 32.768 entradas, entrenado tambien desde cero.

Es relevante ahora por su caracter abierto (licencia MIT), su publicacion de metricas especificas de dominio (AgenticBPB y SWE-bench Verified) y porque forma parte de una escalera de tamanos (22,8M, 103M, 341M y 905M) que permite estudiar el escalado en tareas de ingenieria de software. El entrenamiento cubre una sola epoca sobre la mezcla SWE-PreTrain, con 62.884.151.296 tokens y 59.971 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 Mini de una sola pasada (transformer causal con atencion hibrida 5:1 deslizante/completa, convoluciones cortas de 4 taps, Block Attention Residuals) |
| Parametros totales | 408.208.385 (408,2M) |
| Parametros activos | no disponible (no es MoE) |
| Parametros no de embedding | 341.099.521 (341,1M) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (checkpoint original en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` float32 (`model.pt`, cargable con `torch.load(..., weights_only=True)`); existe variante en `safetensors` en el repo `wchai/swe-pretrain-swarm-recipe-341m-hf` |
| Capas / oculto / intermedio MLP | 24 / 1024 / 3328 |
| Cabezas de atencion / KV / dimension de cabeza | 16 / 4 / 64 |
| Vocabulario | 32.768 (`custom_tok.json`, BPE byte-level CopyTikTok + SystemBodyMacro) |
| Ventana deslizante / extension relativa | 1.024 / 1.024 |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 24 capas con 1024 dimensiones ocultas y MLP intermedio de 3328, con 16 cabezas de atencion y 4 cabezas KV (GQA). La atencion es hibrida en proporcion 5:1 entre ventanas deslizantes y atencion completa, con ventana deslizante de 1.024 tokens y extension relativa de 1.024, e incorpora attention sinks por cabeza, proyecciones de lag relativo y clipping L2 de Q/K/rel. Ademas usa convoluciones cortas causales de 4 taps (estaticas y dinamicas), SmearGate aislado por `<eos>`, Block Attention Residuals con `block_size = 3`, SublayerScale(2.0, 0.5) y MLP SwiGLU con softcap (`gate_cap = 4.0`, `up_cap = 25.0`). Los embeddings son DualSurface plegados y la cabeza LM no esta atada a los embeddings (33.554.432 parametros cada una).

El entrenamiento cubre una unica epoca sobre la mezcla SWE-PreTrain (59.971 pasos, 62.884.151.296 tokens), con pesos y tokenizador entrenados desde cero. No se documenta en la informacion disponible si hubo RLHF, DPO u otra fase de alineamiento posterior al preentrenamiento. La innovacion tecnica destacable es la combinacion de atencion hibrida, convoluciones cortas y Block Attention Residuals orientada a mantener eficiencia en contexto largo (32.768 tokens) con un modelo de apenas 341M de parametros no de embedding.

## Capacidades

- Generacion de texto causal en ingles con contexto de 32.768 tokens.
- Generacion de llamadas a herramientas (tool calls) en formato estructurado, metrica central del proyecto (AgenticBPB mide bits por byte UTF-8 en argumentos JSON de tool calls).
- Razonamiento de agente multi-paso para resolver issues de repositorios (inspeccion de tests, edicion de codigo, ejecucion de comandos).
- Codigo y tareas de ingenieria de software: el entrenamiento se realiza especificamente sobre la mezcla SWE-PreTrain.
- Modo de razonamiento con etiquetas think (el modelo genera bloques `think` antes de la respuesta, segun la model card).
- Uso de formato de chat con cabeceras `start_header_id` / `end_header_id` y terminador `eot_id`.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni tool calling nativo fuera del formato de agente descrito.

## Casos de uso

- Agente de resolucion de issues en repositorios: el modelo puede recibir el enunciado de un issue y el contexto del repositorio, inspeccionar tests fallidos y proponer parches, gracias a su contexto de 32.768 tokens y a su entrenamiento especifico en la mezcla SWE-PreTrain.
- Generacion de tool calls en pipelines de CI/CD: su metrica AgenticBPB (0,08638) indica que produce argumentos JSON de herramientas con baja perplejidad, lo que resulta util para orquestar acciones como ejecutar tests o aplicar parches.
- Investigacion sobre escalado de agentes de codigo: al formar parte de una escalera de 22,8M a 905M, permite estudiar como escala el rendimiento en SWE-bench Verified con el tamano del modelo.
- Prototipado en entornos con recursos limitados: con 341M de parametros no de embedding y pesos float32, puede ejecutarse en una sola GPU consumer o incluso en CPU con PyTorch plano, lo que facilita experimentacion sin infraestructura dedicada.
- Evaluacion de tokenizadores byte-level en codigo: el tokenizador CopyTikTok lossless de 32.768 entradas permite medir el impacto del tokenizador en tareas de software sin perdida de informacion.
- Generacion de parches y edicion de codigo asistida: el modelo puede integrarse en un bucle de agente que lea archivos, proponga ediciones y valide con tests, usando su ventana de contexto para mantener el estado de la sesion.
- Fine-tuning posterior sobre dominios especificos: la licencia MIT y el checkpoint en formato PyTorch estandar permiten adaptar el modelo a otros lenguajes de programacion o flujos de trabajo internos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la escalera completa del proyecto. AgenticBPB es bits por byte UTF-8 en argumentos JSON de tool calls sobre las 495 sesiones del split publico de desarrollo (menor es mejor). SWE-bench Verified pass@1 se mide a temperatura 0,7 sobre el arnes offline alineado (subconjunto subset91 de 91 tareas y las 484 tareas gradables offline).

| Modelo | No embedding | Total | Dev AgenticBPB | SWE-bench Verified subset91 | SWE-bench Verified (484 tareas) |
|---|---:|---:|---|---|---|
| swarm-recipe-22.8m | 22,8M | 56,3M | 0,13159 | 3,30% (3/91, K=1); 1,32% pass@1 / 6,59% pass@5 (K=5) | no evaluado |
| swarm-recipe-103m | 102,6M | 152,9M | 0,10609 | 8,79% (8/91, K=1); 7,91% pass@1 / 25,27% pass@5 (K=5) | no evaluado |
| **swarm-recipe-341m** | **341,1M** | **408,2M** | **0,08638** | **25,27% (23/91)** | **5,58% (27/484)** |
| swarm-recipe-905m | 905,4M | 1.039,6M | 0,07955 | 37,36% (34/91) | 8,88% (43/484) |

Desglose del split de desarrollo (495 sesiones) para el modelo de 341M:

| Metrica | Valor | Descripcion |
|---|---:|---|
| `bpb_tool_args` (AgenticBPB) | 0,08638 | Bits por byte UTF-8 en argumentos JSON de tool calls |
| `bpb_tool_call` | 0,07875 | Spans completos de tool call |
| `bpb` | 0,09060 | Todos los tokens de salida del asistente excluyendo el bloque think inicial |
| `bpb_reply` | 0,17687 | Texto de respuesta no tool call y terminador eot_id |
| `bpb_all` | 0,21918 | Todos los tokens de sesion (sistema, usuario, razonamiento, tool calls, respuestas de herramientas) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB solo para pesos (408,2M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica cabe con holgura en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU CUDA con al menos 4-8 GB de VRAM para float32; el codigo activa automaticamente kernels FlashAttention-3 / Triton en GPUs Hopper (H100) bajo Linux CUDA.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU con PyTorch plano (`use_fast_kernels=False` o `SWE_PRETRAIN_NO_FAST_KERNELS=1`).
- Opciones de despliegue: paquete `swe-pretrain` (carga via `swe_pretrain.models.load`), PyTorch plano con `torch.load`, y la variante `transformers` en `wchai/swe-pretrain-swarm-recipe-341m-hf` cargada con `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El script de scoring soporta multiples GPUs (`--gpus 8`).

## Comparativa con modelos similares

La comparativa mas directa es con los otros miembros de la misma escalera, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

| Modelo | No embedding | Total | Contexto | AgenticBPB | SWE-bench Verified subset91 | Licencia |
|---|---:|---:|---|---|---|---|
| swarm-recipe-22.8m | 22,8M | 56,3M | no disponible | 0,13159 | 3,30% | MIT |
| swarm-recipe-103m | 102,6M | 152,9M | no disponible | 0,10609 | 8,79% | MIT |
| **swarm-recipe-341m** | **341,1M** | **408,2M** | **32.768** | **0,08638** | **25,27%** | **MIT** |
| swarm-recipe-905m | 905,4M | 1.039,6M | no disponible | 0,07955 | 37,36% | MIT |

Comparativa con modelos externos de la misma categoria (agentes de codigo de ~300-400M de parametros): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Entrenado exclusivamente sobre la mezcla SWE-PreTrain, por lo que su rendimiento fuera de tareas de ingenieria de software puede ser muy limitado.
- Riesgo de alucinacion en generacion de codigo y tool calls: el modelo puede inventar rutas, funciones o argumentos JSON; requiere validacion externa (tests, linters) en produccion.
- SWE-bench Verified completo alcanza solo 5,58% (27/484), por lo que no es adecuado como agente autonomo sin supervision en tareas complejas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse desde cero sobre un corpus especifico, pueden persistir sesgos del dataset de software.
- Restricciones de licencia: MIT permite uso comercial, pero no se documentan garantias ni condiciones adicionales.
- El checkpoint original esta en float32 y requiere el paquete `swe-pretrain` o `trust_remote_code=True`; no hay variantes cuantizadas publicadas en la informacion disponible.
- No se documenta si hubo fases de alineamiento (RLHF/DPO), lo que puede afectar a la calidad de las respuestas conversacionales fuera del formato de agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-341m
- Variante en formato transformers: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-341m-hf
- Repositorio del proyecto SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
