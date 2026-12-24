# Sprout-AI/Sprout-1-350M-Chat

## Resumen

Sprout 1 350M Chat es un asistente conversacional en ingles desarrollado por Sprout-AI, disenado especificamente para Macs con Apple Silicon. El modelo no es un entrenamiento desde cero: se construye sobre el checkpoint cuantizado LFM2.5-350M-OptiQ-4bit (pesos mixtos de 4 y 8 bits) de la familia Liquid Foundation Models, al que se anaden 12 adaptadores LoRA entrenados y un cargador MLX personalizado. Se publica como vista previa de investigacion con fecha de 18 de diciembre de 2026.

Su relevancia practica reside en el despliegue: cabe en un MacBook Air M1 con 8 GB de memoria, requiere unos 360 MiB de pesos para el modelo base y el codificador de memoria, y permite ejecutar chat local en Terminal o empaquetarlo como aplicacion nativa de macOS 14 o superior. Incluye busqueda web con enlaces a fuentes, recuperacion de conversaciones guardadas y modo de respuesta a preguntas de opcion multiple.

El modelo esta orientado exclusivamente al ingles y distribuye codigo propio (cargador, chat de Terminal y fuente de la app) junto con los adaptadores, por lo que no es directamente compatible con cargadores genericos de Transformers o PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre LFM2.5-350M OptiQ (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 350M en el modelo base; parametros del adaptador no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos mixtos de 4 y 8 bits (OptiQ 4-bit) |
| Idiomas soportados | Ingles |
| Licencia | lfm1.0 (Other, con enlace a https://www.liquid.ai/lfm-license) |
| Formato de pesos | MLX (adaptadores LoRA + cargador personalizado; no compatible con cargadores genericos) |

## Arquitectura y entrenamiento

Sprout 1 350M Chat es un paquete de adaptadores LoRA entrenados sobre el modelo cuantizado mlx-community/LFM2.5-350M-OptiQ-4bit, con un cargador MLX propio y un codificador de memoria para recuperar conversaciones guardadas. El lanzamiento incluye 12 adaptadores LoRA entrenados; la model card no detalla la arquitectura interna del modelo base ni la composicion de los datos de entrenamiento.

En los experimentos de opcion multiple se filtran del conjunto de entrenamiento las preguntas que coinciden con los tests y la seleccion del checkpoint se hace sobre datos de validacion separados. La model card advierte que siguen siendo posibles parafraseos y exposicion previa durante el preentrenamiento. El metodo de puntuacion por aumento de log-verosimilitud sigue la aproximacion del articulo de GPT-3 (arxiv:2005.14165). No se indica si hubo RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato de chat.
- Respuesta a preguntas de opcion multiple mediante adaptador especifico.
- Busqueda web con enlaces a fuentes (integra)
- Escritura y vision de repositorios asociada al proyecto.
- Recuperacion de conversaciones guardadas mediante un codificador de memoria y almacenamiento SQLite.
- Modo privado para ch Development -- ning comb 先用
- Razonamiento multi-paso limit:adm -- यहand ranges of.
- Soporte de codigo y matematicas: sologener sales
-limited; la model card advierte que puede producir errores factuales, aritmeticos y codigo defectuoso.
- Capacidades multilingues: solo ingles explicitamente declarado.
- Tool calling o function calling: no disponible en la informacion proporcionada.
- Modo thinking: no se menciona.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- **Chat local en Mac sin conexion**: ejecutar el asistente en Terminal o como app nativa en macOS 14+ sobre Apple Silicon, con la busqueda web desactivable mediante `/web off`; adecuado porque el consumo es de aproximadamente 360 MiB para el modelo base y el codificador de memoria.
- **Prototipado de asistentes conversacionales en ingles**: usar los 12 adaptadores LoRA como base experimentable para tareas de dialogo, dado que el paquete incluye el cargador MLX y el codigo del chat.
- **Busqueda web asistida con trazabilidad**: consultar fuentes externas y devolver enlaces, util para investigacion ligera en escritorio con privacidad local.
- **Evaluacion reproducible de opcion multiple**: reproducir los tests ARC-Easy, OpenBookQA, ARC-Challenge y MMLU sobre el modelo y comparar con las cifras publicadas y el CSV agregado.
- **Continuidad de conversaciones**: reutilizar hilos guardados mediante el codificador de memoria y `memory.sqlite3`, util para sesiones de trabajo persistentes en local.
- **Base para investigacion educativa sobre LoRA en MLX**: estudiar el ciclo de entrenamiento, carga y despliegue de adaptadores LoRA sobre un modelo base cuantizado de 350M en Apple Silicon.

## Benchmarks y rendimiento

| Test | Resultado Sprout 1 | Nota |
|---|---:|---|
| ARC-Easy (test completo, scoring de app) | 71,25% (1.693 / 2.376) | Cuatro ordenes de opciones, media |
| ARC-Easy (test completo, normalizado) | 52,02% (1.236 / 2.376) | Sin formato de chat ni rotacion |
| OpenBookQA (test completo) | 45,8% (229 / 500) | |
| ARC-Challenge (muestra) | 42,0% (84 / 200) | Muestra fijada con semilla 350 |
| MMLU (muestra) | 41,1% (117 / 285) | 5 preguntas de cada uno de 57 temas |

Comparativa sobre las mismas 1.185 preguntas:

| Test (items) | Base | Build anterior | Sprout 1 |
|---|---:|---:|---:|
| ARC-Easy (200) | 61,5% | 53,0% | 71,5% |
| OpenBookQA (500) | 41,4% | 34,6% | 45,8% |
| ARC-Challenge (200) | 42,0% | 36,5% | 42,0% |
| MMLU (285) | 42,1% | 42,8% | 41,1% |
| Todos (1.185) | 45,1% | 40,0% | 48,4% |

Sprout 1 obtuvo 573 aciertos frente a 474 del build anterior; usando solo el primer orden de respuestas se obtiene 45,7% (542 aciertos). En una comprobacion con 100 preguntas de OpenBookQA, el modelo eligio el mismo texto tras la rotacion en todas, pero solo 43 eran correctas. La model card no publica benchmarks de codigo o matematicas (HumanEval, GSM8K, etc.).

## Requisitos de hardware

- **VRAM / memoria**: unos 360 MiB para el modelo base y el codificador de memoria, mas dependencias de Python; pico de proceso registrado de 459 MiB durante ARC-Easy completo y pico de asignaciones activas de 952 MiB en MLX.
- **Equipo probado**: MacBook Air con M1 y 8 GB de memoria.
- **GPU recomendadas**: Apple Silicon (M1 o superior con macOS 14+ para la app); no hay datos para GPUs NVIDIA.
- **Consumer GPU**: cabe en Macs de 8 GB; compatibilidad con GPU NVIDIA o AMD no disponible.
- **Despliegue**: libreria MLX con cargador personalizado; no compatible con Transformers ni PEFT genericos. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

Dado que es un adaptador LoRA sobre LFM2.5-350M-OptiQ-4bit, la referencia mas directa es el modelo base sin adaptadores; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Accuracy en muestra (1.185 items) | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|
| Sprout 1 350M Chat | 350M base + LoRA | No disponible | 48,4% | lfm1.0 | Hugging Face + codigo local MLX |
| LFM2.5-350M-OptiQ-4bit (base) | 350M | No disponible | 45,1% | lfm1.0 | Hugging Face |
| Build anterior de Sprout | No disponible | No disponible | 40,0% | No disponible | No distribuido publicamente segun la info disponible |
| Alternativas de 350M equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks publicados son de opcion multiple; no miden conversacion, memoria, calidad de codigo ni razonamiento general.
- La model card advierte que el modelo puede producir hechos incorrectos, aritmetica fallida y codigo defectuoso.
- El idioma soportado es unicamente ingles; el rendimiento en castellano no esta documentado.
- La licencia es lfm1.0 (Other) con enlace a https://www.liquid.ai/lfm-license; no se detallan restricciones de uso comercial en la informacion disponible y hay que revisar el texto antes de producir.
- Los adaptadores requieren el cargador personalizado y los pesos base por separado; no funcionan con cargadores genericos de Transformers o PEFT.
- La consistencia tras rotacion de opciones no garantiza precision: 100/100 respuestas coherentes solo dieron 43 aciertos.
- Los chats normales se guardan sin cifrar en `~/Library/Application Support/Sprout-1-350M-Chat/memory.sqlite3`; para conversaciones temporales debe usarse el modo privado.
- El pico de memoria real varia con la tarea y la longitud de la conversacion.
- El paquete se describe como vista previa de investigacion; el chat web alojado no estaba operativo en la fecha de publicacion.
- La app de macOS se firma y compila localmente: no es un instalador notarizado independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sprout-AI/Sprout-1-350M-Chat
- Modelo base: https://huggingface.co/mlx-community/LFM2.5-350M-OptiQ-4bit
- Web del proyecto: https://sprout-ai.jacobsouthworth2.workers.dev/
- Notas de la version: https://sprout-ai.jacobsouthworth2.workers.dev/blog/introducing-sprout-1
- Benchmarks interactivos: https://sprout-ai.jacobsouthworth2.workers.dev/blog/introducing-sprout-1#benchmarks
- Estudio de orden de respuestas: https://sprout-ai.jacobsouthworth2.workers.dev/blog/answer-order
- Resultados agregados en CSV: https://huggingface.co/Sprout-AI/Sprout-1-350M-Chat/resolve/main/docs/sprout-1-results.csv?download=true
- Licencia LFM: https://www.liquid.ai/lfm-license
- Paper de GPT-3 (metodo de scoring): https://arxiv.org/pdf/2005.14165
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset OpenBookQA: https://huggingface.co/datasets/allenai/openbookqa
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Resultados de busqueda web no relacionados con este modelo (descartados): usesprout.com, sproutsocial.com, sproutworld.com y la wiki de Dandy's World, que corresponden a productos distintos denominados Sprout.
