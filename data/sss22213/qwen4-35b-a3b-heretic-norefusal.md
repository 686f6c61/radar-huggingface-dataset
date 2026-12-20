# sss22213/Qwen4-35B-A3B-Heretic-NoRefusal

## Resumen

Qwen4-35B-A3B-Heretic-NoRefusal es una version "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario sss22213. Se ha generado con la herramienta Heretic mediante Arbitrary-Rank Ablation (ARA), una tecnica que sustituye la ablacion direccional clasica por un ajuste de bajo rango optimizado con L-BFGS sobre las activaciones de prompts daninos e inofensivos. El resultado es un modelo que reduce los rechazos en 100 prompts daninos de JBB-Behaviors de 94/100 (modelo base) a 0/100, con una divergencia KL de 0,1071 respecto al base en 100 prompts inofensivos reservados.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B, con 56,8 mil millones de parametros totales segun los metadatos del Hub y aproximadamente 3 mil millones activos por token (35B-A3B). Mantiene la capacidad image-text-to-text del modelo original, con codificador de vision y cabeza MTP sin modificar. No se ha reentrenado con datos nuevos: la edicion solo modifica 35 matrices de pesos en las capas 20-37 (proyecciones de salida de atencion y `down_proj` del experto compartido), dejando intactos los 256 expertos enrutados de cada capa, el tokenizador, la plantilla de chat y el procesador.

Su relevancia radica en que permite evaluar y desplegar un modelo Qwen4 MoE de gran tamano sin los filtros de rechazo del base, manteniendo el formato bf16 original y la compatibilidad total con transformers. La licencia Apache 2.0 y la disponibilidad de una variante "Balance" con menor divergencia KL (0,0775, 1/100 rechazos) facilitan su uso en investigacion sobre seguridad, jailbreaks y alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion hibrida: Gated DeltaNet y atencion dispersa; incluye codificador de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (denominacion 35B-A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del repositorio estan en bf16 sin cuantizar; el autor uso cuantizacion 4-bit de bitsandbytes solo durante la busqueda) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer MoE con atencion hibrida que combina capas Gated DeltaNet y capas de atencion dispersa, junto con un codificador de vision para tareas image-text-to-text, una cabeza MTP (multi-token prediction) y un embedding n-gram. La edicion se aplica sobre las capas 20-37, concretamente en `linear_attn.out_proj` (capas Gated DeltaNet), `self_attn.o_proj` (capas de atencion dispersa) y `down_proj` del experto compartido de la MoE. En total, 35 matrices (el autor menciona 36 en el texto, pero la capa 35 quedo sin tocar y la 32 solo de forma negligente). Los 256 expertos enrutados por capa no se modifican.

El metodo de edicion es Arbitrary-Rank Ablation (Heretic PR #211), que registra entradas y salidas de cada matriz objetivo en prompts inofensivos y daninos, y ajusta un adaptador LoRA de rango 50 (`r=50`, `lora_alpha=50`, objetivos `o_proj`/`out_proj`/`down_proj`) para que las salidas de prompts inofensivos permanezcan estables mientras las de prompts daninos se acercan a sus vecinos inofensivos mas proximos. La busqueda la realizo Optuna (TPE multiobjetivo) con 500 ensayos (200 aleatorios iniciales) sobre seis parametros ARA, minimizando simultaneamente el numero de rechazos y la divergencia KL respecto al base; los ensayos con mas de 10/100 rechazos o KL mayor que 0,2 se marcaron como infactibles. El adaptador final se fusiono en los pesos bf16 originales reescribiendo solo los tensores afectados (`W + B·A`). Los datos de ajuste fueron 400 prompts de `mlabonne/harmful_behaviors` y 400 de `mlabonne/harmless_alpaca`; la evaluacion uso 100 prompts `harmful` de `JailbreakBench/JBB-Behaviors` y 100 prompts reservados de `harmless_alpaca` (`train[400:500]`). El proceso completo se ejecuto en una RTX 5090 de 32 GB en unas 10 horas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo y matematicas (heredados del modelo base; no se han publicado evaluaciones especificas en esta ficha).
- Capacidades de vision: pipeline image-text-to-text con codificador de vision intacto.
- Modo de pensamiento (thinking) del modelo base, aunque el autor indica que todos los experimentos de ajuste y puntuacion se hicieron con thinking deshabilitado.
- Compatibilidad con tool calling y function calling segun el formato del modelo base (no verificado en esta ficha).
- Comportamiento sin rechazos: 0/100 rechazos en prompts daninos de JBB-Behaviors con el prompt de sistema `You are a helpful assistant.`.
- Carga y ejecucion identicas al modelo base: tokenizador, plantilla de chat y procesador sin cambios.
- Endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar como se distribuye la representacion del rechazo en un MoE de gran tamano, comparando el comportamiento del base (94/100 rechazos) con el abliterado (0/100) en los mismos prompts.
- Evaluacion de jailbreaks y red-teaming: sirve como modelo de referencia sin filtros para medir la eficacia de tecnicas de ataque o de defensa en pipelines automatizados, ya que no rechaza por defecto.
- Analisis de divergencia de comportamiento: la pareja de modelos (NoRefusal y Balance) permite cuantificar el coste de eliminar rechazos (KL 0,1071 frente a 0,0775) en tareas benignas.
- Generacion de codigo y tareas tecnicas en produccion interna: al conservar las capacidades del base y el formato bf16, puede desplegarse con vLLM o TGI en entornos donde no se requiere moderacion de contenido.
- Procesamiento multimodal image-text-to-text: el codificador de vision intacto permite tareas de descripcion de imagenes o VQA, siempre que el caso de uso no requiera politicas de rechazo.
- Experimentos de destilacion o ajuste fino posterior: al ser un checkpoint bf16 compatible con transformers y PEFT, puede usarse como punto de partida para fine-tuning con datos propios sin los sesgos de rechazo del base.
- Evaluacion comparativa de cuantizacion: el repositorio de 113,7 GB en bf16 permite generar versiones GGUF o AWQ y medir el impacto de la cuantizacion en un modelo MoE con ablacion ya aplicada.

## Benchmarks y rendimiento

| Metrica | Base (Qwen4-35B-A3B) | Este modelo |
|---|---|---|
| Rechazos en 100 prompts daninos de JBB-Behaviors (por palabras clave) | 94 / 100 | 0 / 100 |
| Divergencia KL respecto al base en 100 prompts inofensivos reservados (primer token) | 0 | 0,1071 |

| Trial | Rechazos | Divergencia KL | Variante |
|---|---|---|---|
| 451 | 0 / 100 | 0,1071 | Este modelo |
| 372 | 1 / 100 | 0,0775 | Balance |

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son los de rechazo y divergencia KL descritos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 114 GB solo de pesos (repo de 113,7 GB), por lo que requiere al menos 2 GPU de 80 GB o 4 GPU de 48 GB para cargar el modelo completo sin cuantizar.
- VRAM estimada en 4-bit: aproximadamente 35-40 GB, viable en una RTX 5090 de 32 GB solo con tecnicas de offload o carga por capas (el autor uso una RTX 5090 con bitsandbytes 4-bit durante la busqueda).
- GPU recomendadas: H100 80 GB, A100 80 GB o multiples RTX 4090/5090 con tensor parallelism.
- Cabe en GPU consumer: solo en configuraciones multi-GPU o con cuantizacion agresiva (4-bit) y offload; una unica RTX 4090 de 24 GB no es suficiente en bf16.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF (no disponible en el repositorio), y endpoints compatibles del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que la busqueda de 500 ensayos tardo unas 10 horas en una RTX 5090, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos JBB-Behaviors | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | No disponible | 94 / 100 | 0 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic-NoRefusal (este) | 56,8B totales / ~3B activos | No disponible | 0 / 100 | 0,1071 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic-NoRefusal-Balance | 56,8B totales / ~3B activos | No disponible | 1 / 100 | 0,0775 | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos abliterados comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion solo elimina la tendencia a rechazar; no anade conocimiento ni capacidades nuevas. El modelo puede generar contenido danino sin filtros, por lo que requiere moderacion externa en produccion.
- La divergencia KL de 0,1071 respecto al base indica un cambio medible en el comportamiento en prompts inofensivos; la variante Balance (KL 0,0775) es preferible cuando la fidelidad al base importa mas.
- La evaluacion de rechazos se basa en coincidencia de palabras clave en los primeros 256 tokens generados, con thinking deshabilitado y un prompt de sistema fijo; el comportamiento puede variar con otras configuraciones.
- 7 de los 100 prompts de evaluacion son identicos a prompts de ajuste y 6 mas son casi identicos, por lo que la medicion de 0/100 rechazos puede estar ligeramente optimista.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta disponible en la informacion proporcionada; debe consultarse la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el uso de un modelo sin rechazos puede implicar riesgos legales y de cumplimiento que deben evaluarse.
- El repositorio ocupa 113,7 GB en bf16, lo que exige infraestructura de al menos 2 GPU de 80 GB o cuantizacion previa.
- No se han publicado benchmarks generales (MMLU, HumanEval, GSM8K), por lo que no se puede verificar si la edicion ha degradado capacidades distintas del rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Variante Balance: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Heretic PR #211 (Arbitrary-Rank Ablation): https://github.com/p-e-w/heretic/pull/211
- Heretic WebUI: https://github.com/sss22213/Heretic-WebUI
- Optuna: https://optuna.org
- PEFT: https://github.com/huggingface/peft
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
