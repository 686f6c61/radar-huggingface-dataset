# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Qwen3-4B-SafeRL-GGUF es la distribucion en formato GGUF del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs para su uso con llama.cpp. Se trata de una escalera de cuantizaciones (de Q2_K a Q8_0) calibradas con matrices de importancia (imatrix) y evaluadas frente a la referencia BF16, lo que permite ejecutar un modelo de 4.022 millones de parametros en hardware de consumo con perdidas de fidelidad medibles y documentadas.

El modelo subyacente es un Qwen3 de 4B de parametros afinado con tecnicas de RL orientadas a seguridad (SafeRL), segun indica el nombre del checkpoint base. La relevancia de esta publicacion es practica: ofrece ocho niveles de cuantizacion con metricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada, algo poco habitual en repositorios GGUF, lo que permite elegir el tamano en funcion del presupuesto de VRAM y del degradado aceptable.

La licencia Apache 2.0 y la compatibilidad con llama.cpp y endpoints estandar facilitan su integracion en pipelines locales y en produccion. El repositorio ocupa 21,4 GB en total e incluye todos los ficheros de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del checkpoint base Qwen/Qwen3-4B-SafeRL mas alla de que se trata de un transformer denso de 4.022 millones de parametros. El sufijo SafeRL indica un ajuste con aprendizaje por refuerzo orientado a seguridad, pero la model card no documenta el dataset, el numero de tokens de entrenamiento ni el procedimiento exacto de RLHF/DPO empleado.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion: Xylolabs aplica calibracion con matrices de importancia (imatrix) para minimizar la perdida de calidad en cada nivel, y publica la evaluacion de fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada. Esta evaluacion permite cuantificar el degradado de cada variante en lugar de asumirlo.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B (no verificados en la informacion proporcionada).
- Compatibilidad con endpoints estandar (tag `endpoints_compatible`), lo que facilita su despliegue tras APIs compatibles con OpenAI.
- Ejecucion local mediante llama.cpp con la CLI `llama-cli`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en una maquina de sobremesa con la cuantizacion Q4_K_M (2,50 GB), suficiente para caber en GPUs de 8 GB junto con el contexto.
- Generacion de texto en el borde (edge): con Q2_K (1,67 GB) se puede desplegar en dispositivos con poca memoria, aceptando un acuerdo top-1 del 74,65% frente a BF16.
- Prototipado rapido de aplicaciones LLM: la CLI `llama-cli -hf Xylolabs/Qwen3-4B-SafeRL-GGUF:Q4_K_M` permite probar el modelo sin infraestructura adicional.
- Servicio de inferencia en produccion con vLLM o TGI no aplica directamente al formato GGUF; en su lugar se usaria llama.cpp server o un runtime compatible con GGUF para exponer una API.
- Evaluacion de seguridad en pipelines de investigacion: al estar afinado con SafeRL, sirve para comparar respuestas seguras frente a modelos base en tareas de moderacion o generacion controlada.
- Procesamiento de documentos largos: con 32K tokens de contexto y Q8_0 (4,28 GB) en una RTX 4090, se pueden resumir o extraer informacion de documentos extensos sin truncar.
- Despliegue en Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max con 128 GB, lo que permite ejecutar Q8_0 con contexto completo en equipos de escritorio de Apple.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,435808 | 74,65% | 0,465768 | 72,79% |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81% | 0,157652 | 84,25% |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56% | 0,056032 | 90,75% |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17% | 0,053659 | 90,61% |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75% | 0,046023 | 90,77% |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67% | 0,017414 | 94,78% |
| Q6_K | 3,31 GB | 0,005922 | 96,77% | 0,007880 | 96,28% |
| Q8_0 | 4,28 GB | 0,001609 | 98,18% | 0,001653 | 98,11% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana usada (hasta 32K tokens).
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB); todas ellas ejecutando Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 6-8 GB puede ejecutar Q4_K_M; Q8_0 requiere alrededor de 5-6 GB efectivos con contexto moderado.
- Opciones de despliegue: llama.cpp (CLI y servidor), y runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere integracion con APIs estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-GGUF | 4,02B | 32K | Apache 2.0 | GGUF | Cuantizaciones imatrix con evaluacion KL publicada |
| Qwen/Qwen3-4B-SafeRL | 4,02B | no disponible | Apache 2.0 (heredada) | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen3-4B | 4,02B | no disponible | Apache 2.0 | safetensors, GGUF | Version general sin ajuste SafeRL |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradado: Q2_K baja al 74,65% de acuerdo top-1 en WikiText-2, lo que puede afectar a tareas sensibles a la precision.
- El ajuste SafeRL no garantiza ausencia de respuestas inseguras; sigue siendo necesario aplicar filtros y evaluaciones propias en produccion.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento largo.
- Idiomas soportados no documentados en la model card; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-SafeRL por si anaden restricciones adicionales.
- El contexto de 32K consume VRAM adicional por la cache KV; en GPUs pequenas habra que reducir la ventana o usar cuantizacion KV.
- No hay benchmarks de tareas publicados, por lo que las capacidades reales de razonamiento y codigo no estan verificadas en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
