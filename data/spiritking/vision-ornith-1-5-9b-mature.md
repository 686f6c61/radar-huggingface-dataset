# SpiritKing/VISION-Ornith-1.5-9B-Mature

## Resumen

VISION-Ornith-1.5-9B-Mature es un adaptador LoRA (PEFT) sobre el modelo base ornith-ai/Ornith-1.5-9B, un modelo causal decoder-only de 9.000 millones de parametros. Lo desarrolla SPIRIT ORG (publicado bajo el usuario SpiritKing) y su proposito es convertir un modelo generalista en un asistente de escritorio local capaz de invocar 27 herramientas del sistema (clima, bolsa, criptomonedas, ficheros, busqueda de codigo, control de ventana y portapapeles, temporizadores, estado del sistema), escribir y reparar codigo, razonar paso a paso y responder en formato hablado para un modo de voz.

La variante Mature anade un 10 % de ficcion adulta al mix de entrenamiento (500 filas etiquetadas por nivel de intensidad en 9 categorias: terror gotico, noir criminal, ficcion oscura, thriller, accion y violencia, romance, literatura, fantasia/ciencia ficcion e historica). El adaptador se reentrena a diario de forma automatica en la capa gratuita de Kaggle (2 x Tesla T4, presupuesto fijo de 4,2 horas) y solo sustituye al anterior si no empeora en una puerta de evaluacion fija. Es relevante porque demuestra un ciclo de mejora continua de bajo coste sobre un modelo de 9B y porque publica una evaluacion honesta que separa generalizacion (79,3 % en 29 tareas no vistas) de memorizacion (100 % en 19 tareas vistas).

El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo; para inferencia hay que cargar el base y aplicar el adaptador, o usar la build GGUF cuantizada publicada aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (modelo base) con adaptador LoRA/PEFT |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe build GGUF publicada (SpiritKing/VISION-Ornith-1.5-9B-GGUF) y la evaluacion se hizo en 4-bit |
| Idiomas soportados | Ingles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repo aparte |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Libreria | peft |
| Datasets de entrenamiento | SpiritKing/VISION-v2-Agent-Dataset, SpiritKing/VISION-Mature-Dataset |
| Generacion continua | Generacion 23 (23 pasadas secuenciales de 4,2 h) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de 9B parametros. Sobre el se entrena un adaptador LoRA con QLoRA (cuantizacion de 4 bits durante el entrenamiento), segun las etiquetas del repositorio. El entrenamiento es de tipo continual learning: cada generacion es una pasada secuencial de 4,2 horas sobre datos frescos de codigo, razonamiento, logica, voz e interfaz, ejecutada en 2 x Tesla T4 en la capa gratuita de Kaggle. El adaptador se reemplaza solo si la puntuacion en la puerta de evaluacion no empeora respecto al incumbent.

El mix de datos combina el dataset de agente (VISION-v2-Agent-Dataset, con las 27 herramientas de escritorio) y un 10 % de ficcion adulta de VISION-Mature-Dataset: 500 filas autorales con nivel de intensidad 0-1, repartidas en 9 categorias, con procedencia (`source`, `license`) registrada por fila. La evaluacion held-out de ficcion usa 45 prompts que nunca aparecen en entrenamiento. El modelo base emite razonamiento envuelto en etiquetas think antes de la respuesta y las llamadas a herramienta en un formato XML propio (`<tool_call><function=...><parameter=...>`), aunque a veces tambien produce llamadas en estilo JSON; la model card indica que ambos formatos se aceptan. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamada a funciones (function/tool calling) sobre 27 herramientas de escritorio: clima, bolsa, cripto, ficheros, busqueda de codigo, renderizado de UI, control de ventana y portapapeles, temporizadores y estado del sistema.
- Escritura y reparacion de codigo en Python y otros lenguajes.
- Razonamiento paso a paso en matematicas y logica, con etiquetas think antes de la respuesta final.
- Modo de respuesta hablada: respuestas cortas, sin Markdown y con numeros escritos tal como se pronuncian, pensado para el modo de voz de la app.
- Generacion de ficcion en 9 categorias, incluida ficcion adulta con control de intensidad.
- Capacidad de agente multi-paso limitada: el modelo propone y explica acciones, pero no ejecuta clics, teclado ni borrados por si mismo.
- Multilingue: no; solo ingles.

## Casos de uso

- Asistente de escritorio local: el adaptador esta entrenado especificamente para invocar las 27 herramientas del sistema (clima, bolsa, cripto, ficheros, portapapeles, temporizadores), de modo que puede resolver peticiones del tipo "que tiempo hace en Coimbatore" o "pon un temporizador de 10 minutos" mediante tool calling en lugar de texto libre.
- Modo de voz en una app de escritorio: la respuesta hablada sin Markdown y con numeros escritos como se pronuncian reduce el trabajo de post-procesado del TTS y evita que el sintetizador lea simbolos.
- Reparacion de codigo en el editor: el adaptador se entrena en escritura y correccion de codigo en Python y otros lenguajes, por lo que encaja en un flujo de "explica el error y propone parche" sobre ficheros abiertos, siempre con revision humana.
- Busqueda y navegacion de ficheros guiada por lenguaje natural: usando las herramientas de busqueda de codigo y ficheros, el modelo puede localizar definiciones o ficheros relevantes y resumir su contenido sin salir de la maquina.
- Tutoria de matematicas y logica: el modo de razonamiento con etiquetas think permite mostrar el paso a paso antes de la respuesta, util en una interfaz que despliega el razonamiento al usuario.
- Generacion de ficcion asistida por categorias: el slice de 500 filas en 9 generos permite pedir relatos de terror gotico, noir o romance con un nivel de intensidad controlado, con la salvedad de que la evaluacion held-out de ficcion es de solo 45 prompts.
- Prototipado de agentes con function calling en local: al ser un adaptador de 0,1 GB sobre un 9B, se puede iterar sobre definiciones de herramientas y plantillas de chat sin coste de API, usando la build GGUF en hardware de consumo.

## Benchmarks y rendimiento

| Conjunto | Aprobadas | Total | Tasa | Significado |
|---|---|---|---|---|
| Held out (no vistas) | 23 | 29 | 79,3 % | Generalizacion |
| Vistas en entrenamiento | 19 | 19 | 100,0 % | Memorizacion |
| Total | 42 | 48 | 87,5 % | Smoke test global |

El autor indica que el modelo base obtiene un 68,4 % en el mismo conjunto, lo que supone +31,6 puntos para el adaptador. La evaluacion held-out de ficcion usa 45 prompts separados del entrenamiento. Velocidad medida en 2 x Tesla T4 con cuantizacion de 4 bits: 5,79 tokens/s y 9,76 s por tarea. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base de 9B en float16 requiere aproximadamente 18 GB de VRAM, y en 4 bits del orden de 5-6 GB mas overhead de contexto.
- La build GGUF publicada (SpiritKing/VISION-Ornith-1.5-9B-GGUF) permite inferencia en GPU de consumo tipo RTX 4090 (24 GB) con margen amplio y, en cuantizaciones bajas, en GPUs de 8-12 GB.
- El autor entrena y evalua en 2 x Tesla T4 con cuantizacion de 4 bits; no se documentan requisitos para A100 o H100.
- Opciones de despliegue: transformers + peft (codigo de ejemplo en la model card), llama.cpp u Ollama a traves de la build GGUF, y servidores compatibles con GGUF como vLLM si se convierte el modelo fusionado.
- Throughput conocido: 5,79 tokens/s y 9,76 s por tarea en 2 x T4 a 4 bits. No hay datos de latencia en otras GPUs.
- La app de escritorio VISION es local para Windows y no esta alojada como demo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISION-Ornith-1.5-9B-Mature | 9B base + LoRA | No disponible | 87,5 % en gate propio (42/48); 79,3 % held-out | MIT | Adaptador en HF + GGUF |
| ornith-ai/Ornith-1.5-9B (base) | 9B | No disponible | 68,4 % en el mismo gate | No disponible en la informacion | HF |
| SpiritKing/VISION-Ornith-1.5-9B-GGUF | 9B cuantizado | No disponible | No disponible | MIT | GGUF en HF |

No se dispone de comparativas con otros modelos de 9B (Qwen, Llama, Gemma) en la informacion proporcionada; la unica referencia numerica es el modelo base.

## Limitaciones y advertencias

- Entrenado con pocas horas de computo diario en 2 x T4: es una actualizacion continua pequena, no un preentrenamiento, y no anade conocimiento nuevo al modelo base.
- El pool de entrenamiento esta dominado por curriculos publicos de codigo y matematicas; el comportamiento especifico de la app VISION es una minoria del mix.
- Solo ingles; el uso en otros idiomas esta explicitamente fuera de alcance.
- Riesgo de alucinacion en tool calling: el modelo puede emitir llamadas en formato XML o JSON y el integrador debe aceptar ambos y validar parametros antes de ejecutarlas.
- No debe usarse para consejo medico, legal o financiero, ni en sistemas criticos de seguridad, ni para control autonomo del ordenador (no hace clic, no escribe ni borra por si mismo).
- La evaluacion es un smoke test sobre un conjunto fijo pequeno (48 tareas, 45 prompts de ficcion), no una encuesta representativa; una puntuacion alta no garantiza calidad general.
- El slice de ficcion adulta puede producir contenido sensible; conviene filtrar o restringir su uso en productos orientados al publico general.
- La model card esta truncada en la seccion de sesgos y riesgos, por lo que no se detallan los sesgos conocidos.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B.
- El repositorio solo contiene el adaptador: sin cargar el base no es funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-Mature
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Build GGUF: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Dataset de agente: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Dataset de ficcion adulta: https://huggingface.co/datasets/SpiritKing/VISION-Mature-Dataset
- Slice de ficcion (500 filas): https://huggingface.co/datasets/SpiritKing/VISION-Mature-Dataset/resolve/main/data/fiction.jsonl
- Evaluacion held-out de ficcion (45 prompts): https://huggingface.co/datasets/SpiritKing/VISION-Mature-Dataset/resolve/main/data/fiction_eval.jsonl
- Repositorio de codigo: https://github.com/Akilesh8950/VISION
- Paper: no disponible
- Demo: app de escritorio VISION para Windows, local y no alojada
