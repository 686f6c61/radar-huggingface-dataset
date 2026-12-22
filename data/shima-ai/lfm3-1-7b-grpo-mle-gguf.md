# shima-ai/LFM3-1.7B-GRPO-MLE-GGUF

## Resumen

LFM3-1.7B-GRPO-MLE-GGUF es una cuantizacion GGUF del modelo shima-ai/LFM3-1.7B-GRPO-MLE, un ajuste fino mediante GRPO (aprendizaje por refuerzo con recompensa verificable) del modelo LiquidAI/LFM3-1.7B. Lo desarrolla el usuario shima-ai y esta disenado especificamente como un ejecutor de codigo y tareas de machine learning que funciona unicamente en CPU, sin consumo de VRAM, pensado para operar en paralelo a un planificador de mayor capacidad y a un entrenamiento que ocupa la GPU.

El modelo resuelve un problema concreto: aplicar ediciones sobre ficheros de codigo en tareas de ingenieria de Kaggle/ML siguiendo un plan y corregir tracebacks, devolviendo ediciones en JSON estricto con los campos `old_string` y `new_string`. Su relevancia actual radica en que demuestra que un modelo de 1.7B parametros, ajustado con RL verificable sobre un dataset pequeno (154 tareas), puede superar ampliamente al modelo base en una tarea acotada y ejecutarse en un portatil con 3.56 GiB de RAM a 256K de contexto.

La arquitectura subyacente es la del modelo base LiquidAI/LFM3-1.7B (no se detalla en la informacion disponible). El repositorio incluye un GGUF `Q4_K_M` de 1.10 GiB listo para usar con llama.cpp y el adaptador LoRA fusionado para reexportar a otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.7B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo con `-c 262144`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` incluido; el adaptador LoRA permite exportar a `Q8_0` o MLX |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | GGUF (`LFM3-1.7B-Executor-Q4_K_M.gguf`), safetensors y adaptador LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y se ajusta con GRPO nativo en BF16 usando `GRPOTrainer` de TRL. La configuracion de entrenamiento incluye `G=8` rollouts por prompt, `grad_accum=4`, 76 pasos de optimizador, `beta=0.04` y una tasa de aprendizaje de `2e-5` con decaimiento coseno. Se aplica un adaptador LoRA con `r=16` y `alpha=32` sobre las 142 capas lineales del modelo de lenguaje (`q/k/v/o_proj`, `in/out_proj`, `w1/w2/w3`).

El dataset de entrenamiento consta de 154 tareas de seguimiento de planes y correccion de tracebacks en contexto Kaggle/ML, verificadas de forma procedural y completamente disjuntas de las 20 tareas de evaluacion retenidas. La recompensa verificable se compone de seis terminos: `+0.15` por esquema JSON valido, `+0.10` por formato estricto sin texto fuera del JSON, `+0.25` por coincidencia literal de `old_string` en el fichero fuente, `+0.15` por AST de Python valido tras el parche, `+1.00` por tests unitarios en subproceso sandbox con codigo de salida 0 y `+0.15` por concision (solo si los tests pasan). El rango total de recompensa es de `0.0` a `1.80`.

## Capacidades

- Generacion de ediciones de codigo en JSON estricto con los campos `old_string` y `new_string`.
- Seguimiento de planes de ingenieria de ML (Kaggle) y correccion de tracebacks de Python.
- Ejecucion de tareas de codigo con verificacion mediante tests unitarios en sandbox.
- Soporte de tool calling y uso como agente ejecutor dentro de un flujo planificador-ejecutor.
- Modo de razonamiento controlable mediante etiquetas think, desactivable en llama.cpp con `--reasoning off`.
- Contexto largo de hasta 262.144 tokens con cuantizacion de cache KV `q8_0`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Ejecucion de ediciones de codigo en CPU mientras la GPU entrena: el modelo aplica parches JSON sobre ficheros fuente sin consumir VRAM, lo que permite dedicar toda la GPU a entrenar modelos de ML en Kaggle o en local.
- Agente ejecutor en pipelines planificador-ejecutor: un modelo frontera genera el plan y este modelo de 1.7B lo traduce en ediciones concretas verificables, reduciendo el coste de inferencia del planificador.
- Correccion automatica de tracebacks en notebooks de Kaggle: el modelo recibe el traceback y el codigo fuente y devuelve una edicion JSON que corrige el error, con verificacion posterior mediante tests.
- Integracion en CI/CD para parcheo de codigo Python: el formato JSON estricto y la validacion de AST permiten automatizar la aplicacion de parches y su verificacion antes de fusionar.
- Despliegue en portatiles y equipos sin GPU: con 1.10 GiB de modelo y 3.56 GiB de RAM a contexto completo, es viable en un Ryzen 5 7500F o similar con `llama-server` en modo CPU-only.
- Servidor local compatible con la API de OpenAI: el tag `endpoints_compatible` y `llama-server` permiten exponer el modelo en `127.0.0.1:8081` para herramientas que consuman la API de chat completions.
- Generacion de codigo asistida en entornos con restricciones de memoria: el modelo cabe en cuantizacion `Q4_K_M` en cualquier equipo con 4 GiB de RAM libre.

## Benchmarks y rendimiento

Evaluacion sobre 20 tareas retenidas de edicion plan-a-codigo y correccion de tracebacks en Kaggle/ML, con ejecucion en sandbox y `enable_thinking=False`:

| Modelo | Edit-Apply @1 | Pass@1 | Pass@8 | Tokens medios @1 |
|---|---:|---:|---:|---:|
| LiquidAI/LFM3-1.7B (BF16) | 9/20 (45%) | 8/20 (40%) | 10/20 (50%) | 310 |
| LFM3-1.7B-GRPO-MLE (BF16) | 18/20 (90%) | 14/20 (70%) | 17/20 (85%) | 183 (-41%) |
| LFM3-1.7B-GRPO-MLE (`Q4_K_M`) | 17/20 (85%) | 12/20 (60%) | no disponible | 194 |

Rendimiento en CPU-only con `llama.cpp` (`-ngl 0 -t 4 -tb 6 -c 262144 -ctk q8_0 -ctv q8_0`) en un AMD Ryzen 5 7500F (6C/12T, DDR5 dual channel):

| Metrica | Valor |
|---|---|
| Tamano del modelo (`Q4_K_M`) | 1.10 GiB |
| RAM total (RSS) a 256K de contexto | 3.56 GiB (0 MiB de VRAM) |
| Prompt corto (~260 tokens) | 319.2 pp / 45.2 tg |
| Prompt medio (~2.7K tokens) | 272.3 pp / 40.1 tg |

## Requisitos de hardware

- VRAM estimada: 0 MiB en modo CPU-only; en GPU, el GGUF `Q4_K_M` ocupa 1.10 GiB de pesos mas la cache KV.
- RAM estimada: 3.56 GiB (RSS) a contexto completo de 262.144 tokens con cache KV `q8_0`.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 4090, RTX 3090, etc.) puede alojar el GGUF con holgura si se desea acelerar la inferencia.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GiB de VRAM para el modelo completo en `Q4_K_M`.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput medidos en Ryzen 5 7500F: 45.2 tokens/s de generacion con prompt corto y 40.1 tokens/s con prompt medio; 319.2 y 272.3 tokens/s de procesamiento de prompt respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en la tarea |
|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (BF16) | 1.7B | no disponible | LFM Open License v1.0 | 45% Edit-Apply @1, 40% Pass@1 |
| shima-ai/LFM3-1.7B-GRPO-MLE (BF16) | 1.7B | no disponible | LFM Open License v1.0 | 90% Edit-Apply @1, 70% Pass@1 |
| shima-ai/LFM3-1.7B-GRPO-MLE-GGUF (`Q4_K_M`) | 1.7B | 262.144 tokens | LFM Open License v1.0 | 85% Edit-Apply @1, 60% Pass@1 |

No se dispone de datos de otros modelos de la misma categoria (ejecutores de codigo de ~1.7B) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en tareas de edicion JSON y correccion de tracebacks en contexto Kaggle/ML; su rendimiento en tareas generales de generacion de texto no esta documentado y puede degradarse respecto al modelo base.
- El ajuste se realizo sobre solo 154 tareas de entrenamiento; la generalizacion a dominios fuera de Kaggle/ML (por ejemplo, edicion de codigo en otros frameworks o lenguajes) no esta verificada.
- La licencia LFM Open License v1.0 es de tipo "other" y no es una licencia permisiva estandar; es necesario revisar sus terminos antes de uso comercial.
- El modelo base hereda los sesgos y riesgos de alucinacion de LiquidAI/LFM3-1.7B, no documentados en la informacion disponible.
- La cuantizacion `Q4_K_M` reduce el rendimiento en Pass@1 de 70% a 60% respecto a BF16 en la suite de evaluacion; para tareas criticas puede ser preferible usar el BF16 con el adaptador LoRA fusionado.
- El recuento de parametros (1.7B) proviene del nombre del modelo y no ha sido verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Los idiomas soportados no estan documentados; la salida esperada es JSON estricto en ingles tecnico, por lo que el uso en otros idiomas no esta garantizado.
- El modo de razonamiento debe desactivarse (`--reasoning off`) para obtener el formato JSON estricto esperado en los benchmarks; con razonamiento activado el comportamiento no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/shima-ai/LFM3-1.7B-GRPO-MLE-GGUF
- Modelo base del ajuste: https://huggingface.co/shima-ai/LFM3-1.7B-GRPO-MLE
- Modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
