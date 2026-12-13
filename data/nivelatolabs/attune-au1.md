# nivelatolabs/Attune-Au1

## Resumen

Attune-Au1 es un modelo experimental publicado por nivelatolabs que parte de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. Sobre esa base, el autor ha incorporado un complemento entrenado que modifica dos comportamientos: el modelo ajusta dinamicamente el esfuerzo de razonamiento segun la dificultad de la pregunta (piensa mas en tareas complejas y menos en las sencillas) y ademas genera una estimacion del tiempo que una persona tardaria en resolver la tarea, pudiendo cerrar su propia respuesta cuando considera que ha terminado.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors y GGUF, e incluye una tabla de memoria adicional (engram) que eleva el total a unos 56.800 millones de parametros. La model card es deliberadamente informal y no aporta la mayoria de especificaciones habituales (contexto, composicion del dataset, proceso de entrenamiento detallado), por lo que muchos datos tecnicos quedan como no disponibles.

Su relevancia es principalmente exploratoria: propone tecnicas de razonamiento latente (etiquetas de tipo coconut y engram) y computo adaptativo sobre una base MoE ya existente, con mediciones preliminares en estimacion temporal y puzles de razonamiento. No obstante, la ausencia de benchmarks estandar y de documentacion tecnica completa limita su uso en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con complemento de razonamiento latente y tabla de memoria (engram) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (estilo MoE de la base, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (base), GGUF (version incluida en el repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B-FP8, una arquitectura de mezcla de expertos con aproximadamente 35B de parametros activos. Sobre esa base, nivelatolabs anade un complemento entrenado ("add-on") que introduce dos capacidades: computo adaptativo (el modelo decide cuanto razonar en funcion de la dificultad) y estimacion de tiempo de tarea con terminacion autonoma de la respuesta. Ademas se incorpora una tabla de memoria adicional (engram), que explica la diferencia entre los 35B de la base y los cerca de 57B totales del modelo publicado.

La model card menciona tecnicas de razonamiento latente (etiquetas de tipo coconut) y un parche de aproximadamente 44 MB que permite recordar hechos posteriores al corte de conocimiento de la base. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta la innovacion de decodificacion especulativa ni detalles de atencion. El autor remite a un fork de llama.cpp (rama attune-au1) para la ejecucion, lo que sugiere modificaciones en el runtime para soportar el complemento.

## Capacidades

- Generacion de texto y razonamiento adaptativo: ajusta la profundidad de razonamiento segun la dificultad de la consulta.
- Razonamiento latente: segun la model card, obtiene 63,7 % de acierto en puzles de razonamiento sin cadena de pensamiento escrita, frente al 53,3 % de la base.
- Estimacion de tiempo de tarea: genera una estimacion del tiempo que tardaria una persona en completar la tarea, con formato correcto en las 16 descripciones de prueba y error inferior al 20 %.
- Terminacion autonoma: puede cerrar su propia respuesta cuando considera que ha finalizado.
- Memoria extendida: un parche de unos 44 MB le permite recordar hechos posteriores al corte de la base.
- Capacidad multimodal: los tags incluyen image-text-to-text, aunque la model card no detalla el alcance de la vision.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Estimacion de esfuerzo en gestion de proyectos: el modelo puede recibir la descripcion de una tarea y devolver una estimacion de tiempo humano con formato consistente, util para priorizar backlog o planificar sprints.
- Asistente de triaje con razonamiento variable: en atencion al cliente, responde rapido a consultas simples y dedica mas computo a casos complejos, reduciendo coste en consultas faciles.
- Razonamiento sin cadena de pensamiento visible: en entornos donde no se quiere exponer el razonamiento interno, el modelo mantiene un rendimiento superior a la base en puzles segun las mediciones del autor.
- Actualizacion de conocimiento sin reentrenar: el parche de memoria permite incorporar hechos recientes de forma ligera, adecuado para prototipos que necesitan informacion posterior al corte de la base.
- Generacion de respuestas autocontenidas: la terminacion autonoma facilita pipelines que no requieren postprocesado para cortar la salida.
- Investigacion en computo adaptativo: sirve como banco de pruebas para estudiar tecnicas de razonamiento latente y engram sobre una base MoE.
- Prototipado multimodal: al declarar image-text-to-text, puede emplearse en experimentos de descripcion de imagenes, aunque la documentacion no detalla su alcance.

## Benchmarks y rendimiento

| Prueba | Attune-Au1 | Base (Qwen4-35B-A3B) |
|---|---|---|
| Estimacion de tiempo (16 tareas, formato correcto) | 100 % | 12,5 % |
| Estimacion de tiempo (error <= 20 %) | 100 % | no disponible |
| Puzles de razonamiento (modelo pequeno de prueba, sin razonamiento escrito) | 63,7 % | 53,3 % |

El autor indica explicitamente que no ha ejecutado los benchmarks habituales (MMLU, HumanEval, GSM8K, etc.), por lo que no hay resultados estandar publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 56.800 millones de parametros, en FP8 se requieren aproximadamente 57 GB solo para pesos; en cuantizaciones GGUF de 4 bits, alrededor de 30-35 GB.
- GPU recomendadas: A100 80 GB o H100 para FP8 sin cuantizar; en consumer, una RTX 4090 (24 GB) no cabe en FP8 y requeriria cuantizacion GGUF agresiva con offloading a CPU.
- Cabe en consumer GPU: solo con cuantizacion GGUF de baja precision y offloading parcial; no de forma holgada.
- Opciones de despliegue: llama.cpp mediante el fork del autor (rama attune-au1); transformers segun la libreria declarada. vLLM, TGI y Ollama no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Attune-Au1 | 56,8B totales (35B activos) | no disponible | apache-2.0 | Complemento de razonamiento adaptativo y estimacion temporal |
| Qwen4-35B-A3B (base) | 35B (MoE) | no disponible | no disponible | Base sin complemento; referencia directa del autor |
| Alternativas MoE de ~30-40B activos | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla de la propia base.

## Limitaciones y advertencias

- Modelo experimental: el autor no ha ejecutado benchmarks estandar, por lo que el rendimiento general no esta validado.
- Documentacion incompleta: faltan datos de contexto, dataset de entrenamiento, proceso de alineacion y composicion del complemento.
- Solo ingles: los metadatos declaran unicamente el idioma en.
- Riesgo de alucinacion: no evaluado; el parche de memoria de 44 MB puede introducir hechos incorrectos sin validacion.
- Estimacion de tiempo: medida sobre solo 16 tareas, muestra demasiado pequena para generalizar.
- Razonamiento latente: los resultados de puzles provienen de un modelo pequeno de prueba, no del modelo completo.
- Dependencia de un fork de llama.cpp: el despliegue estandar puede no funcionar sin adaptaciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Terminacion autonoma: puede cortar respuestas antes de tiempo en casos ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/nivelatolabs/Attune-Au1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF de la base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork de llama.cpp: https://github.com/legobele/llama.cpp/tree/attune-au1
- Documentacion tecnica: https://huggingface.co/nivelatolabs/Attune-Au1/blob/main/TECHNICAL.md
