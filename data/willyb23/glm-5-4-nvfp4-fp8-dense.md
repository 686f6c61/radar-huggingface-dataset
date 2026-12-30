# willyb23/GLM-5.4-NVFP4-FP8-Dense

## Resumen

GLM-5.4-NVFP4-FP8-Dense es una cuantizacion mixta del modelo GLM-5.4 de zai-org (Z.ai), publicada por el usuario willyb23 en Hugging Face. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) orientado a generacion de texto, codigo, razonamiento y uso como agente con tool calling, con soporte para los idiomas en y zh.

La relevancia de esta ficha radica en que el autor no se limita a redondear pesos: calibra los 19,200 expertos con texto real que el modelo original envia a cada uno, cuantiza los expertos a 4 bits (NVFP4) y las capas densas a 8 bits (FP8), conservando el 99.99% de los valores liberados originalmente. El resultado son 451 GB de pesos (15 GB menos que la build NVFP4 de RadixArk y 329 GB menos que la publicacion original de Z.ai), con soporte directo en vLLM para GPUs Blackwell como RTX PRO 6000 y DGX Spark.

El modelo base se distribuye con licencia glm-5.4 (categoria "other") y esta pensado para despliegues de inferencia con vLLM, incluyendo vLLM/vLLM-OpenAI, decodificacion especulativa con un drafter DFlash2 y ejecucion via Docker. Las etiquetas del repositorio indican compatibilidad con transformers, vllm, safetensors, modelopt y un formato de pesos de 8 bits (modelopt_mixed).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas densas y capas MoE (modelo base GLM-5.4) |
| Parametros totales | no disponible (el autor menciona "754B" en el titulo; el conteo de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262,144 tokens por peticion (segun la model card); hasta 737,000 tokens en la cache de atencion en conjunto |
| Tipos de cuantizacion | NVFP4 (expertos a 4 bits) + FP8 (capas densas); cuantizacion mixta via NVIDIA ModelOpt (modelopt_mixed) |
| Idiomas soportados | en, zh |
| Licencia | other (licencia "glm-5.4") |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion mixta del modelo GLM-5.4 de zai-org, que es un transformer MoE con capas densas. En esta version, los 19,200 expertos se almacenan a 4 bits en formato NVFP4, calibrados a partir de los pesos originales de Z.ai con las tokenizaciones reales que el modelo envia a cada experto; las capas densas se almacenan a 8 bits (FP8). El autor indica que las capas densas podrian haberse dejado a 16 bits, pero que bajar a 8 implica un 14% de aceleracion y 14 GiB menos de peso, con la misma puntuacion en 200 preguntas de GSM8K.

Las innovaciones tecnicas destacadas incluyen: la calibracion de expertos con textos reales (lo que reduce en un tercio la divergencia KL frente al modelo original, 0.052 nats frente a 0.078 de la build NVFP4 de RadixArk), la preservacion del 99.99% de los valores originales de Z.ai en todo lo que no son expertos (el autor senala que la conversion habitual a 8 bits cambia el 79% de esos valores), y la correccion del mapeo de nombres de capas para que vLLM encuentre a 4 bits los expertos de las ultimas 24 capas (que se duplican por la ejecucion de capas 26 a 53, pasando de 122 GiB a 432 GiB si no se corrige). Se incluye un drafter DFlash2 para decodificacion especulativa, con lo que se consiguen entre 40 y 62 tokens por segundo en un solo agente segun las condiciones de la model card. No se detalla el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO), por lo que esos datos no estan disponibles.

## Capacidades

- Generacion de texto en ingles y chino, con estilo conversacional (`conversational`).
- Razonamiento en modo pensamiento con `reasoning_effort` configurable (la model card reporta tiempos con nivel "high").
- Generacion y edicion de codigo: la model card reporta 159 a 161 tareas resueltas de 164 en HumanEval en cinco ejecuciones.
- Matematicas: 1,281 respuestas correctas de 1,319 preguntas en GSM8K (97.1%).
- Tool calling / function calling: los agentes de codigo pueden fijar dos bugs mediante tool calls y ejecutar tests dentro del bucle de trabajo.
- Uso como agente multi-paso: se reportan hasta 16 agentes de codigo concurrentes con rondas de hasta 64 s.
- Atencion a contexto muy largo: 262,144 tokens por peticion y 737,000 tokens en cache; recuperacion de 86/100 registros identica en prompts de 247,000 tokens.
- Decodificacion especulativa con drafter DFlash2 (reduce el tiempo de generacion).
- Compatibilidad con el stack NVIDIA Blackwell (RTX PRO 6000, DGX Spark / GB10) y con vLLM; el repo incluye un directorio `serve/` con Dockerfile, configuracion y scripts de arranque.

## Casos de uso

- Agente de codigo autonomo en un unico GPU: la model card demuestra un bucle que lee el codigo, corrige dos bugs via tool calls, ejecuta los tests y termina en 17 s (un agente) con un proyecto de 36,000 tokens y `reasoning_effort` alto. Encaja en una RTX PRO 6000 Blackwell o en un DGX Spark por la cuantizacion NVFP4 y la decodificacion especulativa DFlash2.
- Bucle de desarrollo con varios agentes en paralelo: ocho agentes a 16 tokens/s cada uno y dieciseis a 9 tokens/s cada uno, util en herramientas de pair-programming o CI/CD que lancen refactors simultaneos sobre proyectos distintos.
- Recuperacion de informacion en prompts de muy larga longitud: 86/100 registros encontrados en una ventana de 247,000 tokens lo hace apto para analisis de documentacion contractual, logs o bases de codigo grandes en una sola pasada.
- Asistente de matematicas o verificacion numerica: 97.1% en GSM8K (1,281/1,319) permite usar el modelo para problemas de nivel escolar/universitario basico con trazabilidad de razonamiento.
- Atencion al cliente multi-turno en ingles o chino: con 262,144 tokens de contexto por peticion y conversaciones persistentes que se reanudan en 1.8 s tras reiniciar el motor, se puede mantener un historial largo de interacciones.
- Evaluacion y auditoria de codigo en produccion: soporte de tool calling y de razonamiento en modo pensamiento permite integrarlo en pipelines que leen diffs, proponen parches y validan ejecutando la suite de tests.
- Despliegue on-premise en GPUs Blackwell: el repo trae Dockerfile y scripts en `serve/` para levantar vLLM sin parchear la imagen oficial de GLM-5.4, lo que simplifica un entorno aislado en centros de datos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K | 97.1% (1,281 / 1,319) | set completo de 1,319 preguntas |
| HumanEval | 159 a 161 tareas resueltas (de 164) | cinco ejecuciones |
| Recuperacion en prompt largo | 86/100 | prompt de 247,000 tokens |
| Divergencia KL (siguiente token) | 0.052 nats | frente a GLM-5.4 original; build NVFP4 de RadixArk: 0.078 |
| Throughput, 1 agente de codigo | 58 a 62 tokens/s | RTX PRO 6000 Blackwell, proyecto de 36,000 tokens |
| Throughput, 8 agentes | 16 tokens/s cada uno | inicio escalonado cada 25 s |
| Throughput, 16 agentes | 9 tokens/s cada uno | ronda completa en 64 s |
| Throughput agregado, muchas respuestas | 69 / 94 / 130 tokens/s | 4 / 8 / 16 respuestas largas simultaneas |
| Throughput de lectura de prompts | 2,100 tokens/s | 5,900 / 23,800 / 104,000 tokens leidos en 3 / 12 / 50 s |

No se han publicado resultados comparativos directos con otros modelos (MMLU, GPQA, etc.) en la informacion disponible; los datos anteriores son los reportados por el autor de la cuantizacion.

## Requisitos de hardware

- Repo de pesos: 885.4 GB (tamano de descarga del repositorio completo).
- Tamano de los pesos cuantizados segun el autor: 451 GB (frente a 466 GB de la build NVFP4 de RadixArk y 780 GB del GLM-5.4 original).
- VRAM de atencion: el autor reporta 262,144 tokens por peticion y 737,000 tokens en cache de atencion en conjunto, con los expertos de las ultimas 24 capas ocupando 122 GiB tras el arreglo de nombres, en lugar de 432 GiB.
- GPUs objetivo: NVIDIA Blackwell, en concreto RTX PRO 6000 y DGX Spark (GB10). La model card indica que el despliegue se ha medido en diciembre de 2026 con la configuracion de `serve/`.
- Para cuatro DGX Spark en exclusiva, el autor recomienda una build MXFP4 alternativa (willyb23/GLM-5.4-MXFP4-FP8-Dense), no este checkpoint.
- En B200, B300 y GB300: la imagen oficial vLLM/vLLM-OpenAI para GLM-5.4 (a partir de 2026-12-24) detecta la precision de cada modulo sin parchear; la model card aclara que la velocidad en esa configuracion no se ha medido.
- Opciones de despliegue: vLLM (imagen oficial de GLM-5.4 o el directorio `serve/` con Dockerfile y scripts propios), transformers y safetensors. No se mencionan llama.cpp, Ollama, TGI ni otros backends.
- Latencia del primer token: 0.6 s con 1 agente, 0.8 s con 4, 1.1 s con 8 y 1.4 s con 16; en pruebas con la version del 27 de diciembre el autor llego a ver esperas de hasta 23 s en picos de lectura de nuevos proyectos.
- Activar la cache de atencion por peticion y la decodificacion especulativa DFlash2 es lo que lleva al rendimiento reportado; sin ellas el throughput baja (la model card muestra 3.1 tokens/s con atencion exacta frente a 58-62 con la configuracion optimizada).

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| willyb23/GLM-5.4-NVFP4-FP8-Dense (este) | 451 GB | NVFP4 expertos + FP8 densas | 262k peticion / 737k cache | glm-5.4 (other) | 58-62 tok/s en 1 agente; KL 0.052 |
| RadixArk/GLM-5.4-NVFP4 | 466 GB | NVFP4 | no disponible | no disponible | 14% mas lento segun el autor; KL 0.078 |
| willyb23/GLM-5.4-MXFP4-FP8-Dense | no disponible | MXFP4 + FP8 | no disponible | glm-5.4 (other) | Recomendado para 4x DGX Spark; 31-34 tok/s por agente |
| zai-org/GLM-5.4 (original) | 780 GB | 16 bits | no disponible | glm-5.4 | Publicacion oficial de Z.ai; base de referencia |

## Limitaciones y advertencias

- Licencia "other" con nombre "glm-5.4". El repo enlaza a un fichero LICENSE del que no se transcriben condiciones en la model card; para uso comercial hay que revisar la licencia del modelo base antes de desplegar.
- Solo idiomas en y zh segun las etiquetas. El castellano no se menciona; la calidad multilingue fuera de ingles y chino no esta documentada.
- Los 754B atribuidos en el titulo son del autor y no estan verificados; el conteo de parametros activos (expertos por token) no se publica.
- La cuantizacion a 4 bits de los expertos introduce una derivacion medible respecto al original (KL 0.052 nats), pequena pero no nula. Casos extremadamente sensibles a la fidelidad exacta de la distribucion original pueden verse afectados.
- Los expertos de las ultimas 24 capas se almacenan con doble convencion de nombres para que vLLM los encuentre; usar backends distintos de vLLM puede mapear mal esas capas y multiplicar la VRAM (el autor cifra el fallo en 432 GiB frente a 122 GiB).
- El rendimiento reportado depende de la configuracion de `serve/` (CUDA graphs, kernel de atencion, DFlash2, reparto de etapas, RDMA y expertos raros en servidores). Sin esos ajustes, el throughput cae drasticamente (3.1 tok/s con atencion exacta).
- La model card indica que la velocidad en B200/B300/GB300 no se ha medido; no hay garantia de rendimiento en esas GPUs.
- Con 16 agentes concurrentes, el autor reporta picos de espera de hasta 23 s en la version del 27 de diciembre, lo que puede afectar a SLA estrictos.
- Repo de 885.4 GB: la descarga y el espacio en disco son un requisito operativo relevante.
- No se publican datos sobre sesgos, alucinacion u otras limitaciones cualitativas del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/willyb23/GLM-5.4-NVFP4-FP8-Dense
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Build NVFP4 de RadixArk: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Build MXFP4 para DGX Spark: https://huggingface.co/willyb23/GLM-5.4-MXFP4-FP8-Dense
- Receta de vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
