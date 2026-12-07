# sergiopaniego/Qwen3.5-2B-GRPO-Data

## Resumen

Qwen3.5-2B-GRPO-Data es un ajuste fino por aprendizaje por refuerzo del modelo base Qwen/Qwen3.5-2B, publicado por el desarrollador sergiopaniego. Se trata de un "experto RL" especializado en tareas de analisis de datos, entrenado con GRPO (Group Relative Policy Optimization) durante 120 pasos sobre el conjunto SmolDataEnvs dentro del entorno `data_analysis_env` de OpenEnv, con acceso a dos herramientas: `run_python` y `submit_answer`. La recompensa es binaria: 1 si la respuesta enviada con `submit_answer` es correcta, 0 en caso contrario.

El modelo forma parte de una metodologia mas amplia documentada en el ejemplo `mopd_environments` de TRL, en la que se entrena un experto RL por cada entorno de OpenEnv y posteriormente se fusionan varios expertos en un unico agente mediante MOPD (Multi-Objective Policy Distillation, segun la nomenclatura del ejemplo). Este checkpoint concreto es el experto de datos, no el agente fusionado.

Con 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y un repositorio de 4,4 GB en formato safetensors, es un modelo pequeno orientado a inferencia economica. Aunque la pipeline declarada en Hugging Face es `image-text-to-text` (heredada de la familia Qwen3.5), el propio autor indica que las tareas son exclusivamente de texto y que debe servirse como modelo de lenguaje. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,2 mil millones de parametros. Sobre esa base se aplica un ajuste por aprendizaje por refuerzo con GRPO durante 120 pasos. El entrenamiento se realiza en el entorno `data_analysis_env` de OpenEnv sobre el dataset SmolDataEnvs, con un bucle de agente que permite al modelo invocar `run_python` (ejecucion de codigo Python para manipular datos) y `submit_answer` (entrega de la respuesta final). La funcion de recompensa es binaria y verifica la correccion de la respuesta enviada.

Una innovacion relevante del enfoque es el uso de entornos verificables como senal de recompensa (RLVR, reinforcement learning with verifiable rewards) en lugar de preferencias humanas, lo que reduce el coste de anotacion y permite validacion automatica. El entrenamiento se ejecuta con el ejemplo `mopd_environments` de TRL, disenado para entrenar un experto por entorno y fusionarlos despues con MOPD. El autor especifica que el modelo se entreno con el modo de razonamiento desactivado (`enable_thinking=False`), es decir, con las etiquetas think deshabilitadas. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de SFT o DPO.

## Capacidades

- Razonamiento agentico multi-paso en tareas de analisis de datos: el modelo planifica, ejecuta codigo y entrega una respuesta final dentro de un bucle de herramientas.
- Tool calling / function calling con las herramientas `run_python` y `submit_answer`, tal y como se entreno.
- Ejecucion de codigo Python como parte del razonamiento (generacion de scripts para procesar datos y calcular resultados).
- Generacion de codigo general: mejora en MBPP respecto al modelo base (0,496 frente a 0,408), aunque el entrenamiento se centro en datos.
- Capacidad multimodal potencial heredada de la familia Qwen3.5 (pipeline `image-text-to-text`), aunque no se valida ni se documenta en esta ficha; el autor recomienda servir el modelo como lenguaje puro.
- Capacidades multilingues: no documentadas.
- Modo thinking: desactivado durante el entrenamiento; no se documenta soporte de razonamiento explicito.

## Casos de uso

- Analisis de datos tabulares automatizado: el modelo puede recibir un dataset y una pregunta analitica, generar codigo Python con `run_python`, ejecutarlo y devolver la respuesta con `submit_answer`. Es su tarea de entrenamiento directa y donde muestra la mayor mejora frente al base (0,241 frente a 0,204 en recompensa media).
- Agente de calculo y verificacion: integrado en un pipeline que expone una herramienta de ejecucion de codigo, el modelo resuelve problemas cuantitativos verificables (agregaciones, filtrados, estadisticos) sin necesidad de que el orquestador implemente la logica.
- Componente de un sistema MOPD multi-experto: este checkpoint esta pensado para actuar como "teacher" o experto de datos en la fusion descrita en el ejemplo `mopd_environments`, combinado con otros expertos (por ejemplo, de codigo) para producir un agente generalista.
- Generacion de codigo en produccion ligera: con 2,2 mil millones de parametros y licencia Apache 2.0, puede desplegarse en pipelines de CI/CD o herramientas internas donde el coste por token y la latencia importan; su mejora en MBPP (0,496) lo hace util para tareas de codigo de dificultad media.
- Prototipado de pipelines de RL con entornos verificables: sirve como referencia reproducible para equipos que quieran replicar el flujo GRPO + OpenEnv + TRL sin partir de cero.
- Evaluacion de tecnicas de RL para agentes: util como linea base para comparar variantes de recompensa, numero de pasos o fusion de expertos en experimentos academicos.
- Asistente de analisis en notebooks y entornos interactivos: dado su tamano, puede ejecutarse en una unica GPU consumer para tareas de exploracion de datos asistida.

## Benchmarks y rendimiento

Resultados publicados por el autor. Recompensa media por dominio con intervalo de confianza bootstrap del 95 % sobre tareas. Se evalua en las 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones cada una, proporcion de respuestas correctas) y en los 257 problemas del test `sanitized` de MBPP (2 ejecuciones cada uno, proporcion de tests ocultos superados). Ninguno de los dos conjuntos se usa en entrenamiento.

| Modelo | Data analysis | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0,204 [0,137; 0,278] | 0,408 [0,364; 0,455] |
| **Data expert (este modelo)** | **0,241 [0,168; 0,320]** | **0,496 [0,446; 0,545]** |
| Coding expert | 0,211 [0,148; 0,278] | 0,594 [0,543; 0,647] |
| MOPD, ambos expertos como teachers | 0,227 [0,154; 0,303] | 0,599 [0,550; 0,649] |
| MOPD, Qwen3.5-9B como teacher | 0,334 [0,238; 0,433] | 0,688 [0,641; 0,735] |

La mejora frente al base es modesta en datos (+0,037) pero consistente, y sorprendentemente tambien mejora en MBPP (+0,088) pese a no entrenarse especificamente en codigo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 4,4 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica, entre 6 y 8 GB para contextos moderados. En cuantizacion de 8 bits, alrededor de 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cabe holgadamente en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090. Para despliegue en servidor, A100, H100 o L40S ofrecen margen para mayor paralelismo y throughput.
- Cabe en GPU consumer: si, en la mayoria de modelos con 8 GB o mas en FP16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: el autor documenta `vllm serve sergiopaniego/Qwen3.5-2B-GRPO-Data --language-model-only`. Tambien es compatible con TGI y, al estar en safetensors, con llama.cpp/Ollama tras conversion a GGUF (no se publican GGUF oficiales).
- Latencia y throughput estimados: no disponibles. Por tamano, se espera un throughput alto en una sola GPU (del orden de miles de tokens por segundo en A100 con vLLM en batch), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Data analysis (SmolDataEnvs) | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-Data (este) | 2,21 B | no disponible | 0,241 | 0,496 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2,21 B | no disponible | 0,204 | 0,408 | Apache 2.0 | Hugging Face |
| Coding expert (mismo autor) | 2,21 B (presumiblemente) | no disponible | 0,211 | 0,594 | Apache 2.0 | Hugging Face (referenciado en la model card) |
| MOPD con Qwen3.5-9B como teacher | no disponible | no disponible | 0,334 | 0,688 | no disponible | no disponible |

La comparativa mas directa es contra el modelo base, del que mejora en ambas metricas, y contra el experto de codigo del mismo proyecto, que gana en MBPP pero pierde en datos. El modelo fusionado con Qwen3.5-9B como teacher supera a ambos, lo que sugiere que este checkpoint de 2,2 B es un componente de un sistema mayor mas que un modelo final.

## Limitaciones y advertencias

- Entrenamiento muy corto (120 pasos de GRPO): las mejoras son modestas y los intervalos de confianza se solapan parcialmente con el modelo base en la tarea de datos (0,168-0,320 frente a 0,137-0,278), por lo que la significancia estadistica es limitada.
- Especializacion estrecha: solo se entrena en tareas de analisis de datos con las herramientas `run_python` y `submit_answer`; fuera de ese contrato de herramientas su comportamiento puede degradarse.
- Modo thinking desactivado: no se entreno con razonamiento explicito, por lo que no debe esperarse un rendimiento tipo "thinking" en problemas complejos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo o respuestas plausibles pero incorrectas; la recompensa binaria durante el entrenamiento no elimina este riesgo en produccion.
- Idiomas no documentados: no se especifica que idiomas cubre; el uso en castellano no esta validado.
- Capacidad multimodal no validada: aunque la pipeline es `image-text-to-text`, el autor indica que las tareas son solo de texto y recomienda servir el modelo como lenguaje puro.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ): habria que generarlas.
- Descargas muy bajas (6 en el momento de la consulta) y sin likes: ecosistema de validacion practicamente nulo, lo que reduce la confianza en su robustez fuera de los benchmarks del autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-2B y de los datos de entrenamiento (SmolDataEnvs) para confirmar compatibilidad.
- No hay informacion sobre sesgos, datos de preentrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
- Ejemplo TRL `mopd_environments`: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluacion: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
- Script de entrenamiento: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/train_expert.py
- Repositorio TRL: https://github.com/huggingface/trl
