# shima-ai/LFM3-1.7B-GRPO-MLE-GGUF

## Resumen

LFM3-1.7B-GRPO-MLE-GGUF es un ajuste fino mediante GRPO (reinforcement learning verificable) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario shima-ai. El modelo esta disenado especificamente como un ejecutor de codigo y tareas de machine learning orientado a seguir planes, pensado para funcionar en CPU sin consumo de VRAM (0 MiB), mientras un planificador de mayor capacidad genera el plan y la GPU se dedica al entrenamiento de modelos de Kaggle/ML.

El ajuste se realizo con LoRA (r=16, alpha=32) sobre las 142 capas lineales del modelo base y una receta de GRPO con recompensas verificables basadas en la ejecucion en sandbox de tests unitarios de Python. El resultado es un modelo de 1.7B parametros que produce ediciones JSON exactas (`old_string`/`new_string`) y corrige tracebacks, con una tasa de aplicacion de ediciones del 90% frente al 45% del modelo base en 20 tareas de evaluacion no vistas.

Su relevancia radica en que demuestra que un modelo pequeno ajustado con RL verificable puede superar ampliamente a su version base en una tarea concreta de ingenieria, con un coste de inferencia minimo (1.10 GiB en Q4_K_M y 3.56 GiB de RAM total a 256K de contexto en CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B; detalles de arquitectura no disponibles) |
| Parametros totales | 1.7B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262144 tokens (configuracion de llama-server con `-c 262144`) |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido); LoRA para re-merge a BF16 o exportacion a Q8_0 / MLX |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm-open-license-v1.0`) |
| Formato de pesos | GGUF (`LFM3-1.7B-Executor-Q4_K_M.gguf`, 1.10 GiB) y LoRA (`lora/`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y aplica un ajuste fino con LoRA de rango 16 y alpha 32 sobre las 142 capas lineales del modelo de lenguaje (`q/k/v/o_proj`, `in/out_proj`, `w1/w2/w3`). El entrenamiento se realizo con GRPO nativo en BF16 usando `GRPOTrainer` de TRL, con G=8 rollouts por prompt, `grad_accum=4`, 76 pasos de optimizador, beta=0.04 y learning rate de 2e-5 con scheduler coseno.

El dataset de entrenamiento consistio en 154 tareas de seguimiento de planes y correccion de tracebacks en contexto Kaggle/ML, generadas proceduralmente y verificadas, completamente disjuntas de las 20 tareas de evaluacion held-out. La funcion de recompensa (rango 0.0 a 1.80) combina senales verificables: +0.15 por esquema JSON valido (`old_string` + `new_string`), +0.10 por formato estricto sin texto fuera del JSON, +0.25 por coincidencia literal de `old_string` en el fichero fuente, +0.15 por AST de Python valido tras el parche, +1.00 por tests unitarios en subproceso sandbox con codigo de salida 0, y +0.15 por concision (solo cuando los tests pasan). El modelo se evalua con `enable_thinking=False` y la model card menciona etiquetas think para el modo de razonamiento.

## Capacidades

- Generacion de ediciones de codigo en formato JSON estructurado (`old_string`/`new_string`) para aplicar parches sobre ficheros fuente.
- Correccion de tracebacks y errores en codigo Python.
- Seguimiento de planes generados por un planificador externo (plan-following).
- Ejecucion de tareas de ingenieria ML/Kaggle: manipulacion de pandas, numpy, sklearn y PyTorch.
- Generacion de codigo Python valido a nivel de AST tras la edicion.
- Modo de razonamiento configurable (etiquetas think; la evaluacion usa `enable_thinking=False`).
- Compatible con endpoints y con llama.cpp / llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes multi-paso: el modelo esta disenado como ejecutor dentro de un flujo planificador-ejecutor, no como agente autonomo completo.

## Casos de uso

- Ejecutor de planes en CPU: un planificador de mayor capacidad (por ejemplo, un modelo frontera en GPU) descompone una tarea en pasos y LFM3-1.7B-GRPO-MLE aplica cada edicion JSON sobre el codigo fuente en CPU con 0 MiB de VRAM, liberando la GPU para entrenar modelos de ML.
- Entrenamiento de modelos de Kaggle/ML en paralelo: el modelo ejecuta las ediciones de scripts de pandas/sklearn/PyTorch mientras la GPU entrena, gracias a su perfil de 1.10 GiB en Q4_K_M y 3.56 GiB de RAM a 256K de contexto.
- Correccion automatica de tracebacks en pipelines de datos: el modelo recibe el traceback y el fichero fuente y devuelve un parche JSON con `old_string`/`new_string` que pasa tests unitarios en sandbox.
- Automatizacion de tareas de ingenieria de features: dado un plan de preprocesado, el modelo genera y aplica ediciones concretas sobre scripts de manipulacion de datos.
- Integracion en flujos de CI/CD ligeros: al ser compatible con llama-server y endpoints, puede desplegarse como servicio local en CPU para aplicar parches verificados antes de ejecutar la suite de tests.
- Prototipado de agentes de bajo coste: sirve como componente ejecutor en arquitecturas multi-agente donde el razonamiento pesado se delega a un modelo mayor y la aplicacion de cambios a este modelo pequeno.
- Evaluacion de tecnicas de RL verificable: util como referencia reproducible de GRPO con recompensas basadas en ejecucion de tests para investigadores que quieran replicar la receta.

## Benchmarks y rendimiento

Resultados en 20 tareas held-out de Kaggle/ML (ediciones JSON exactas `old_string`/`new_string` y tests unitarios reales de Python/pandas/numpy/sklearn/PyTorch, `enable_thinking=False`):

| Modelo | Edit-Apply @1 | Pass@1 | Pass@8 | Tokens medios @1 |
|---|---:|---:|---:|---:|
| LiquidAI/LFM3-1.7B stock (BF16) | 9/20 (45%) | 8/20 (40%) | 10/20 (50%) | 310 |
| LFM3-1.7B-GRPO-MLE (BF16) | 18/20 (90%) | 14/20 (70%) | 17/20 (85%) | 183 (-41%) |
| LFM3-1.7B-GRPO-MLE (Q4_K_M) | 17/20 (85%) | 12/20 (60%) | no disponible | 194 |

Rendimiento en CPU (AMD Ryzen 5 7500F, 6C/12T, DDR5 dual-channel, `-ngl 0 -t 4 -tb 6 -c 262144 -ctk q8_0 -ctv q8_0`):

| Metrica | Valor |
|---|---|
| Tamano del modelo (Q4_K_M) | 1.10 GiB |
| RAM total (RSS) a 256K de contexto | 3.56 GiB (0 MiB VRAM) |
| Prompt corto (~260 tokens) | 319.2 pp / 45.2 tg |
| Prompt medio (~2.7K tokens) | 272.3 pp / 40.1 tg |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB en configuracion CPU-only (`-ngl 0`); el modelo Q4_K_M ocupa 1.10 GiB en disco y 3.56 GiB de RAM total a 256K de contexto.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Si se desea aceleracion, cualquier GPU con suficiente VRAM para el GGUF Q4_K_M (aproximadamente 1.1-2 GiB) seria suficiente, aunque la model card no especifica configuraciones GPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU de escritorio; el caso de uso principal es CPU-only.
- Opciones de despliegue: llama.cpp / llama-server (probado), GGUF compatible con llama-cpp; el adaptador LoRA permite re-merge a BF16 o exportacion a Q8_0 y MLX. Compatible con endpoints.
- Latencia y throughput: medidos en Ryzen 5 7500F con `-t 4 -tb 6`: 319.2 pp / 45.2 tg con prompt corto (~260 tokens) y 272.3 pp / 40.1 tg con prompt medio (~2.7K tokens).
- Comando de despliegue recomendado: `CUDA_VISIBLE_DEVICES="" llama-server -m LFM3-1.7B-Executor-Q4_K_M.gguf -ngl 0 -t 4 -tb 6 -c 262144 -ctk q8_0 -ctv q8_0 -fa on --jinja --reasoning off --temp 0.1 --top-k 50 --repeat-penalty 1.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edit-Apply @1 | Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | 45% | 40% | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B-GRPO-MLE (BF16) | 1.7B | 262144 (config. inferencia) | 90% | 70% | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B-GRPO-MLE (Q4_K_M) | 1.7B | 262144 (config. inferencia) | 85% | 60% | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en tareas de edicion JSON y correccion de tracebacks en contexto Kaggle/ML; su rendimiento en tareas generales de generacion de texto o razonamiento abierto no esta documentado.
- El dataset de entrenamiento es pequeno (154 tareas) y generado proceduralmente; puede presentar sobreajuste al formato JSON exacto y a los patrones de esos datos.
- Riesgo de alucinacion en ediciones cuando el `old_string` no aparece literalmente en el fichero fuente; la recompensa de +0.25 por coincidencia literal mitiga pero no elimina este riesgo.
- Idiomas soportados no disponibles en la informacion proporcionada; no se garantiza un comportamiento multilingue.
- La licencia LFM Open License v1.0 es "other" y puede imponer restricciones para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- El recuento de parametros (1.7B) procede del nombre del modelo y esta sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El modelo esta disenado como ejecutor subordinado a un planificador; no debe usarse como agente autonomo sin supervision.
- Los resultados de benchmarks proceden de 20 tareas held-out; el tamano de muestra es pequeno y las cifras pueden no generalizar a otros dominios.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shima-ai/LFM3-1.7B-GRPO-MLE-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
