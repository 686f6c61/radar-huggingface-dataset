# shima-ai/LFM3-1.7B-GRPO-MLE

## Resumen

LFM3-1.7B-GRPO-MLE es un ajuste fino mediante GRPO (aprendizaje por refuerzo con recompensas verificables) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario shima-ai en Hugging Face. Su proposito es actuar como un "ejecutor" de codigo y de tareas de machine learning capaz de seguir planes generados por un modelo planificador de mayor tamano, aplicando ediciones JSON (`old_string`/`new_string`) sobre ficheros fuente y corrigiendo errores de traza. Esta disenado para ejecutarse en CPU sin VRAM, mientras el planificador y el entrenamiento de modelos ocupan la GPU.

El modelo conserva la arquitectura y el tamano del LFM3-1.7B original (1.728.801.536 parametros), con una ventana de contexto de 262.144 tokens segun la configuracion de ejemplo de la model card. La relevancia practica reside en su especializacion: frente al modelo base, que resuelve 8 de 20 tareas de edicion de codigo en Pass@1, este ajuste alcanza 14 de 20 y reduce el numero medio de tokens generados en un 41 %, lo que lo hace adecuado para bucles de agente economicos en entornos de Kaggle o pipelines de ML.

La distribucion incluye pesos en BF16 (safetensors), un GGUF cuantizado Q4_K_M de 1,10 GiB y un adaptador LoRA con rango 16. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de LiquidAI; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de despliegue con `-c 262144`) |
| Tipos de cuantizacion | BF16, Q4_K_M (GGUF); exportable a Q8_0 y MLX segun la model card |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M), adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1.728.801.536 parametros. Sobre el se aplico un ajuste fino con GRPO nativo en BF16 usando `GRPOTrainer` de TRL, con 8 rollouts por prompt (`G=8`), acumulacion de gradiente de 4, 76 pasos de optimizador, coeficiente de penalizacion KL `beta=0.04` y tasa de aprendizaje de 2e-5 con decaimiento coseno. El adaptador LoRA tiene rango 16 y alpha 32, aplicado sobre las 142 capas lineales del modelo de lenguaje (`q/k/v/o_proj`, `in/out_proj`, `w1/w2/w3`).

El conjunto de entrenamiento consta de 154 tareas de seguimiento de planes y correccion de trazas en contextos de Kaggle y ML, generadas de forma procedural y verificadas, completamente disjuntas de las 20 tareas de evaluacion reservadas. La recompensa verificable oscila entre 0,0 y 1,80 y combina: +0,15 por un esquema JSON de edicion valido, +0,10 por formato estricto sin texto fuera del JSON, +0,25 por coincidencia literal de `old_string` en el fichero fuente, +0,15 por un AST de Python valido tras el parche, +1,00 si las pruebas unitarias en subproceso aislado terminan con codigo 0 y +0,15 por concision (solo cuando las pruebas pasan).

## Capacidades

- Generacion de texto orientada a ediciones de codigo en formato JSON con campos `old_string` y `new_string`.
- Seguimiento de planes generados por un modelo planificador externo, actuando como executor.
- Correccion de trazas de error (traceback-fix) en codigo Python.
- Generacion de parches verificables sobre ficheros fuente, con salida estricta sin texto adicional cuando se activa el formato requerido.
- Capacidad de razonamiento desactivable: la model card menciona etiquetas think y recomienda `enable_thinking=False` en la evaluacion; en `llama-server` se usa `--reasoning off`.
- Soporte de ejecucion en CPU sin VRAM, con contexto completo de 262.144 tokens en 3,56 GiB de RAM RSS.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles como capacidad documentada; la interaccion se articula mediante ediciones JSON y planes externos.

## Casos de uso

- Ejecucion de planes de agente en entornos sin GPU: un planificador de mayor tamano genera los pasos y este modelo aplica las ediciones sobre el codigo mientras la GPU se dedica al entrenamiento, con 0 MiB de VRAM y 3,56 GiB de RAM a contexto completo.
- Correccion automatica de errores en cuadernos de Kaggle: el modelo recibe la traza de error y el fichero fuente, y devuelve un parche JSON `old_string`/`new_string` que se aplica y se valida con pruebas unitarias en un subproceso aislado.
- Integracion en pipelines de CI/CD para parcheo de codigo Python: la salida JSON estricta y la validacion de AST permiten aplicar cambios de forma automatizada y rechazar parches que no compilan.
- Asistente de refactorizacion acotada en entornos de ML: con 90 % de Edit-Apply @1 en tareas reservadas de edicion sobre pandas, numpy, scikit-learn y PyTorch, es adecuado para cambios verificables y repetitivos en scripts de entrenamiento.
- Servidor local de bajo coste con `llama-server`: despliegue en CPU con 319,2 tokens/s de prefill y 45,2 tokens/s de generacion en prompt corto, util para equipos sin GPU dedicada.
- Evaluacion y experimentacion con RL verificable: el repositorio incluye el adaptador LoRA y la receta de recompensas, lo que permite reproducir el ajuste o adaptarlo a otros dominios con recompensas ejecutables.
- Generacion de parches en entornos con memoria limitada: el GGUF Q4_K_M de 1,10 GiB mantiene 85 % de Edit-Apply @1 y 60 % de Pass@1, con 194 tokens medios por tarea, adecuado para maquinas modestas.

## Benchmarks y rendimiento

Evaluacion sobre 20 tareas reservadas de Kaggle/ML ejecutadas en sandbox (ediciones JSON exactas y pruebas unitarias reales de Python, pandas, numpy, scikit-learn y PyTorch, con `enable_thinking=False`):

| Modelo | Edit-Apply @1 | Pass@1 | Pass@8 | Tokens medios @1 |
|---|---:|---:|---:|---:|
| LiquidAI/LFM3-1.7B (BF16) | 9/20 (45 %) | 8/20 (40 %) | 10/20 (50 %) | 310 |
| LFM3-1.7B-GRPO-MLE (BF16) | 18/20 (90 %) | 14/20 (70 %) | 17/20 (85 %) | 183 (-41 %) |
| LFM3-1.7B-GRPO-MLE (Q4_K_M) | 17/20 (85 %) | 12/20 (60 %) | no disponible | 194 |

Rendimiento en CPU con `llama.cpp` (AMD Ryzen 5 7500F, 6C/12T, DDR5 dual-channel, `-ngl 0 -t 4 -tb 6 -c 262144 -ctk q8_0 -ctv q8_0`):

| Metrica | Valor |
|---|---|
| Tamano del modelo (Q4_K_M) | 1,10 GiB |
| RAM total (RSS) a 256K de contexto | 3,56 GiB (0 MiB VRAM) |
| Prompt corto (~260 tokens) | 319,2 pp / 45,2 tg |
| Prompt medio (~2,7K tokens) | 272,3 pp / 40,1 tg |

## Requisitos de hardware

- VRAM estimada: 0 MiB en inferencia CPU con el GGUF Q4_K_M; en BF16 el repositorio ocupa 3,5 GB, por lo que se requiere aproximadamente esa cifra de memoria si se carga en GPU.
- GPU recomendadas: no se especifican en la informacion proporcionada; el modelo esta disenado explicitamente para ejecucion en CPU.
- Compatibilidad con GPU de consumo: el GGUF Q4_K_M de 1,10 GiB cabe en cualquier GPU de consumo con al menos 2 GB de VRAM, aunque el caso de uso principal es CPU.
- Opciones de despliegue: `llama-server` y `llama.cpp` (con `-ngl 0` para CPU, contexto de 262.144, cache KV `q8_0` y `--jinja --reasoning off`), `transformers` con safetensors BF16, y exportacion a Q8_0 o MLX a partir del adaptador LoRA incluido.
- Latencia y throughput estimados: 319,2 tokens/s de prefill y 45,2 tokens/s de generacion con prompt corto en Ryzen 5 7500F; 272,3 pp y 40,1 tg con prompt medio de ~2,7K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edit-Apply @1 | Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-GRPO-MLE (BF16) | 1.728.801.536 | 262.144 | 90 % | 70 % | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (BF16) | 1.728.801.536 | no disponible | 45 % | 40 % | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B-GRPO-MLE (Q4_K_M) | 1.728.801.536 | 262.144 | 85 % | 60 % | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo esta entrenado para emitir JSON estricto y parches verificables, pero no se han medido tasas de alucinacion fuera del dominio de edicion de codigo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el entrenamiento se centra en tareas de codigo y ML en Python, por lo que el rendimiento fuera de ese dominio no esta caracterizado.
- Restricciones de licencia: la LFM Open License v1.0 es una licencia "other" que debe revisarse antes de uso comercial; los terminos concretos no se detallan en la informacion proporcionada.
- El modelo esta especializado en seguir planes y aplicar ediciones; no es un planificador general ni un asistente conversacional, y su evaluacion se limita a 20 tareas reservadas.
- El rendimiento en Q4_K_M cae respecto a BF16 (85 % frente a 90 % en Edit-Apply @1 y 60 % frente a 70 % en Pass@1), por lo que conviene validar la cuantizacion en el caso de uso concreto.
- La model card recomienda desactivar el razonamiento (`enable_thinking=False`, `--reasoning off`) para las tareas evaluadas; activarlo puede alterar el formato de salida JSON.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/LFM3-1.7B-GRPO-MLE
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- GGUF y LoRA: https://huggingface.co/shima-ai/LFM3-1.7B-GRPO-MLE-GGUF
