# Rayyer220/hedgeschool-gpu-shopper

## Resumen

Hedgeschool graduate: Vast GPU shopper es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Rayyer220 bajo el marco de trabajo Hedgeschool. El modelo resuelve un problema muy concreto: dada una descripcion de las necesidades de un trabajo de entrenamiento (memoria minima de GPU, precio maximo por hora y fiabilidad minima) y una lista de ofertas reales del mercado de Vast.ai, el modelo devuelve el identificador de la oferta mas barata que cumple todos los requisitos, o bien el literal NONE si ninguna los satisface. Se trata, por tanto, de un modelo especializado en seleccion de instancias GPU, no de un asistente generalista.

El interes del modelo reside en su proceso de entrenamiento y en la mejora medida: parte de un Qwen3.5-0.8B que, tal cual se publica, acierta solo un 5,5% en un examen sellado de 200 items; tras un SFT con LoRA (800 pasos) y un refinamiento con GRPO (100 pasos) sobre una RTX 3090 interrumpible alquilada en Vast.ai, el graduado alcanza un 85% en ese mismo examen. El autor lo presenta como una demostracion de que un modelo de menos de mil millones de parametros, entrenado en una GPU de consumo alquilada, puede superar a un modelo mucho mayor (Qwen3.8-27B, 99,5%) en una tarea estrecha y bien definida.

La relevancia practica es acotada pero clara: sirve como componente de enrutamiento o presupuestacion dentro de pipelines que orquestan trabajos de entrenamiento en mercados de GPU spot. El repositorio incluye tanto el adaptador LoRA en safetensors como una cuantizacion GGUF Q4_K_M ejecutable en llama.cpp y en navegador mediante wllama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) con adaptador LoRA |
| Parametros totales | 752.393.024 (pesos safetensors del repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (incluida en el repo); el resto de cuantizaciones no disponible |
| Idiomas soportados | no disponible (la tarea es en ingles y la salida es un id o NONE) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (graduate-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 750 millones de parametros. El entrenamiento se realizo en dos fases dentro de la ejecucion `20261129-161933-43f2` del framework Hedgeschool: primero un SFT con LoRA de 800 pasos y despues un refinamiento con GRPO (Group Relative Policy Optimization) de 100 pasos. Todo el entrenamiento se ejecuto en una unica RTX 3090 interrumpible alquilada en Vast.ai, lo que da una idea del coste computacional: una GPU de consumo de 24 GB de VRAM.

La innovacion metodologica no esta en la arquitectura sino en el protocolo de evaluacion: el autor congelo el sha256 del adaptador LoRA en el registro de la ejecucion antes de someterlo a un examen sellado de 200 items que el modelo nunca habia visto, y permite reproducir toda la leccion con verificacion de la cadena de hashes en el navegador. El resultado medido es un salto del 5,5% (modelo base) al 85% (graduado), pasando por un 19,5% con tres ejemplos resueltos en el prompt. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros del GRPO.

## Capacidades

- Seleccion de ofertas GPU: dado un conjunto de requisitos (memoria minima, precio maximo por hora, fiabilidad minima) y una lista de ofertas de Vast.ai, devuelve el id de la oferta optima o NONE.
- Razonamiento restringido a una tarea: compara y filtra candidatos segun multiples restricciones simultaneas.
- Salida estructurada y verificable: la respuesta es un identificador o el literal NONE, facil de parsear en un pipeline.
- Ejecucion local y en navegador: la cuantizacion GGUF Q4_K_M funciona en llama.cpp y en wllama.
- Compatibilidad con endpoints: el repositorio esta etiquetado como endpoints_compatible.
- No se ha documentado soporte de tool calling, capacidades de agente multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Orquestacion de trabajos de entrenamiento en mercados spot: un pipeline que necesite lanzar un fine-tuning consulta al modelo con las ofertas disponibles de Vast.ai y obtiene directamente el id de la instancia mas barata que cumple los requisitos, reduciendo el coste por hora sin intervencion manual.
- Enrutamiento de presupuesto en plataformas de MLOps: integrado como paso previo a un scheduler, el modelo filtra ofertas que no alcanzan la memoria o la fiabilidad exigidas y evita que el scheduler tenga que implementar esa logica.
- Automatizacion de seleccion de hardware en notebooks y scripts: sustituye reglas heurísticas escritas a mano por una decision aprendida sobre ofertas reales, con una tasa de acierto medida del 85% en el examen del autor.
- Demostracion de ajuste fino de bajo coste: sirve como caso de estudio reproducible de SFT + GRPO sobre una GPU de consumo alquilada, util para equipos que quieran replicar el flujo con Hedgeschool.
- Filtrado previo en asistentes de compra de computo: un chatbot que recomiende instancias GPU puede delegar la seleccion final en este modelo y limitarse a presentar la oferta elegida al usuario.
- Evaluacion de robustez de modelos pequenos: al incluir un examen sellado y una cadena de hashes verificable, el modelo y su registro sirven como referencia para comparar metodos de entrenamiento en tareas de decision estructurada.
- Ejecucion en el navegador para demos: la version GGUF Q4_K_M permite probar el modelo en una pagina web con wllama sin infraestructura de servidor.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor corresponden al examen sellado de 200 items descrito en la model card.

| Modelo | Puntuacion en el examen sellado |
|---|---|
| Qwen3.5-0.8B, tal como se publica | 5,5% |
| Qwen3.5-0.8B con 3 ejemplos resueltos | 19,5% |
| Qwen3.8-27B | 99,5% |
| Este graduado (LoRA + GRPO) | 85% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene unos 752 millones de parametros; en Q4_K_M ocupa del orden de 0,5 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para la version cuantizada; una RTX 3060 o superior es mas que suficiente. Para el adaptador en precision completa (fp16) bastan unos 2 GB.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas las integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, wllama (navegador), y servidores compatibles con endpoints segun la etiqueta del repositorio; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Examen del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este graduado | 752 M | no disponible | 85% | apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | 5,5% | apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | 99,5% | no disponible | Hugging Face |

La comparacion solo es valida para la tarea especifica de seleccion de ofertas de Vast.ai definida por el autor; no se dispone de datos que permitan comparar estos modelos en tareas generales.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica tarea y no debe usarse como asistente general, generador de codigo ni chatbot.
- Riesgo de alucinacion: puede devolver un id que no exista en la lista de ofertas o ignorar alguna restriccion; conviene validar la salida contra el conjunto de ofertas antes de actuar.
- Dependencia del formato: el rendimiento del 85% se midio con un formato de entrada concreto; cambios en el esquema de las ofertas o en el orden de los campos pueden degradar los resultados.
- Contexto limitado: no se ha documentado la longitud de contexto, por lo que listas de ofertas muy largas podrian truncarse.
- Idioma: no se han documentado los idiomas soportados; la tarea y el examen estan en ingles.
- Sesgos: no hay informacion sobre sesgos; el entrenamiento se realizo sobre un dataset propio no publicado.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Procedencia: el modelo lo publica un usuario individual (Rayyer220) y no ha recibido likes ni validacion de la comunidad; el examen es disenado por el propio autor, no un benchmark independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rayyer220/hedgeschool-gpu-shopper
- Repositorio de Hedgeschool: https://github.com/RaYYeR220/hedgeschool
- Replay de la leccion con verificacion de hashes: https://hedgeschool.vercel.app/lessons/20261129-161933-43f2
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
