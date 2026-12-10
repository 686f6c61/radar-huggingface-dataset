# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-GGUF es un conjunto de cuantizaciones GGUF del modelo base Qwen/Qwen3-4B-Thinking-2507, publicado por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) entrenado especificamente para razonamiento con modo thinking, es decir, generacion de cadenas de razonamiento internas antes de producir la respuesta final. Esta version cuantizada resuelve el problema de desplegar un modelo de razonamiento en hardware con memoria limitada, ofreciendo desde variantes de 1,055 GB (IQ1_S) hasta 4,28 GB (Q8_0).

La relevancia de esta publicacion radica en que todas las cuantizaciones han sido calibradas con imatrix (importance matrix) y evaluadas contra la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que permite elegir el nivel de compresion con datos objetivos de degradacion. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

El repositorio ocupa 37,0 GB e incluye la escalera completa de cuantizaciones estandar (Q2_K a Q8_0) mas una serie de cuantizaciones IQ propias de Xylolabs (IQ1_S a IQ4_NL), algunas marcadas como pendientes de validacion. El modelo esta etiquetado como compatible con endpoints y orientado a generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ2_XXS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ1_S, IQ1_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 4B parametros perteneciente a la familia Qwen3 en su variante Thinking, version 2507. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original Qwen/Qwen3-4B-Thinking-2507, que no se incluye en la informacion proporcionada. La variante Thinking implica que el modelo genera etiquetas think internas con su cadena de razonamiento antes de emitir la respuesta final.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs aplica calibracion con imatrix (importance matrix) para preservar los pesos mas relevantes durante la compresion, y valida cada nivel midiendo divergencia KL y acuerdo top-1 contra una referencia BF16 en GGUF sobre WikiText-2 y prosa reservada. Las cuantizaciones IQ de Xylolabs por debajo de 4,5 bits por peso estan marcadas como pendientes de validacion y orientadas a entornos con memoria muy limitada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito en modo thinking: el modelo produce cadenas de razonamiento internas (etiquetas think) antes de la respuesta final.
- Razonamiento matematico y logico derivado del entrenamiento del modelo base Qwen3.
- Generacion de codigo, heredada de las capacidades del modelo base Qwen3.
- Compatibilidad con llama.cpp y con endpoints compatibles (segun las etiquetas del repositorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (el pipeline declarado es text-generation).

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con la cuantizacion Q4_K_M (2,50 GB) el modelo cabe holgadamente en una RTX 4090 o 3090 de 24 GB y deja espacio para 32K de contexto, lo que permite ejecutar razonamiento local sin depender de la nube.
- Razonamiento asistido en portatiles y equipos con poca VRAM: las variantes IQ2_XXS (1,247 GB) o IQ1_S (1,055 GB) permiten cargar el modelo en GPUs integradas o sistemas con menos de 4 GB de memoria, a costa de una mayor degradacion (la model card advierte que estan por debajo de 4,5 bits por peso).
- Prototipado rapido de aplicaciones de razonamiento: mediante el comando `llama-cli -hf Xylolabs/Qwen3-4B-Thinking-2507-GGUF:Q4_K_M` se puede lanzar una sesion interactiva en segundos, util para validar prompts de cadena de pensamiento antes de invertir en infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL y acuerdo top-1 publicados permiten a un equipo de investigacion seleccionar el nivel de compresion que mantiene una calidad aceptable para su tarea concreta, por ejemplo Q5_K_M (95,20% top-1 en WikiText-2) como punto de equilibrio.
- Educacion e investigacion sobre cuantizacion: el repositorio sirve como caso de estudio de calibracion imatrix y evaluacion KL, con graficas de precision incluidas.
- Servicio de generacion de texto en CPU: al ser GGUF compatible con llama.cpp, puede desplegarse en servidores sin GPU usando la variante Q4_K_S (2,38 GB) para tareas de baja concurrencia.
- Asistente de razonamiento embebido en aplicaciones de escritorio: la licencia Apache 2.0 y el tamano reducido de las cuantizaciones IQ permiten integrar el modelo en herramientas distribuidas sin restricciones de licencia comercial.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es la evaluacion de fidelidad de cada cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,309184 | 76,69% | 0,376487 | 74,98% |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38% | 0,111466 | 86,72% |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54% | 0,036137 | 91,71% |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89% | 0,035464 | 91,90% |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47% | 0,031708 | 92,19% |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20% | 0,012350 | 95,46% |
| Q6_K | 3,31 GB | 0,004391 | 96,83% | 0,005375 | 96,82% |
| Q8_0 | 4,28 GB | 0,001171 | 98,28% | 0,001327 | 98,22% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible. Las cuantizaciones IQ de Xylolabs (IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ1_S, IQ1_M) figuran como pendientes de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,1 GB (IQ1_S) hasta 4,3 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que para 32K de contexto requiere espacio adicional.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-3 GB de VRAM para las cuantizaciones Q4 en adelante; incluso las IQ1/IQ2 caben en equipos muy limitados.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por la etiqueta endpoints_compatible, servidores compatibles con la API de endpoints; Ollama y vLLM no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-GGUF | 4,02B | 32K | GGUF | Apache 2.0 | Cuantizaciones imatrix con evaluacion KL publicada |
| Qwen/Qwen3-4B-Thinking-2507 (modelo base) | 4,02B | no disponible | safetensors | Apache 2.0 | Referencia BF16 sin cuantizar |
| Otras cuantizaciones GGUF del mismo modelo base | 4,02B | 32K | GGUF | Apache 2.0 | Sin datos de evaluacion KL en la informacion disponible |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_XXS, IQ2_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ1_S, IQ1_M) degradan la calidad de forma notable: Q2_K baja al 76,69% de acuerdo top-1 en WikiText-2 frente al 98,28% de Q8_0.
- Las cuantizaciones IQ propias de Xylolabs estan marcadas como "pending", es decir, sin evaluacion KL publicada; su calidad no esta validada en la model card.
- El modo thinking genera cadenas de razonamiento largas, lo que incrementa el consumo de tokens y la latencia frente a un modelo sin razonamiento explicito.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B; no se documentan mitigaciones especificas en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Thinking-2507 en su propia model card.
- El contexto de 32K se cita en la tabla de hardware; no se confirma si es el maximo nativo del modelo base.
- Para produccion, la eleccion de cuantizacion debe basarse en la tolerancia a la degradacion de la tarea concreta, no solo en el tamano del fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no se incluye enlace en la model card; el comando de ejecucion usa `llama-cli -hf`.
