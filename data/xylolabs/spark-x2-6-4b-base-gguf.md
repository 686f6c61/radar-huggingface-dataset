# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen

Spark-X2.6-4B-Base-GGUF es la version cuantizada en formato GGUF del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su uso con llama.cpp. Se trata de una escalera de cuantizaciones calibradas con imatrix que abarca desde Q2_K (1,79 GB) hasta Q8_0 (4,38 GB), pensada para desplegar un modelo de 4.112.079.360 parametros en hardware de consumo y estaciones de trabajo sin GPU de datacenter.

El modelo subyacente es un transformer denso de aproximadamente 4B parametros, orientado a generacion de texto conversacional. La contribucion principal de este repositorio no es el modelo en si, sino el trabajo de cuantizacion: Xylolabs publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite elegir el nivel de compresion con datos objetivos de perdida de fidelidad.

Es relevante ahora porque ofrece un rango de cuantizaciones con evaluacion de calidad transparente y una tabla de asignacion de hardware que cubre desde una RTX 3090 hasta una Mac Studio M5 Max, con soporte de contexto de 32K en todos los casos listados. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base en la informacion proporcionada: no se especifica si emplea atencion estandar o variantes como GQA, ni el tipo de normalizacion, activacion o tokenizador. El recuento de parametros (4.112.079.360) corresponde a un modelo denso de la clase 4B, sin indicios de mezcla de expertos.

Respecto al entrenamiento, la model card del repositorio GGUF no documenta el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o SFT. La innovacion tecnica documentada se limita al proceso de cuantizacion: calibracion con imatrix (importance matrix) y evaluacion de fidelidad mediante divergencia KL y acuerdo top-1 contra una referencia BF16 en WikiText-2 y en un conjunto de prosa reservada. Para los detalles de entrenamiento habria que consultar la model card del modelo base.

## Capacidades

- Generacion de texto autoregresiva y conversacional, segun el tag `conversational` y la pipeline `text-generation`.
- Modelo base (no instruct), por lo que no incorpora por si mismo un formato de chat ni alineamiento instruccional; requiere prompting few-shot o fine-tuning posterior para tareas de instrucciones.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidad multilingue: no documentada en la informacion disponible.
- Soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Contexto de trabajo de hasta 32K tokens segun la tabla de hardware del autor.

## Casos de uso

- Prototipado local de generacion de texto: con la cuantizacion Q4_K_M (2,60 GB) el modelo cabe en GPUs de consumo de 8-12 GB, lo que permite iterar en un portatil con GPU discreta sin depender de la nube.
- Continuacion y redaccion asistida sobre documentos largos: los 32K tokens de contexto permiten procesar articulos, informes o transcripciones completas en una sola pasada, usando Q5_K_M o Q6_K para preservar fidelidad.
- Fine-tuning ligero como modelo base: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para SFT o LoRA en dominios verticales (legal, sanitario, tecnico) sin restricciones de uso comercial.
- Despliegue en estaciones de trabajo Apple Silicon: la tabla del autor indica que una Mac Studio M5 Max con 128 GB ejecuta Q8_0 con 32K de contexto, lo que habilita entornos de desarrollo sin GPU NVIDIA.
- Generacion de datos sinteticos y aumento de dataset: la cuantizacion Q8_0 (98,44% de acuerdo top-1 en WikiText-2) es suficientemente fiel para generar corpus de entrenamiento a gran escala con coste de inferencia bajo.
- Servicio de inferencia de bajo coste en CPU: con Q3_K_M (2,17 GB) o IQ4_XS (2,38 GB) el modelo puede servirse en llama.cpp sobre CPU con memoria RAM modesta, adecuado para tareas de baja concurrencia o entornos embebidos.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten usar este repositorio como referencia metodologica para medir el impacto de la compresion en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | top-1 WikiText-2 | KL prosa reservada | top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 0,342462 | 73,60% | 0,327963 | 72,89% |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20% | 0,073539 | 86,87% |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56% | 0,031179 | 91,35% |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67% | 0,031269 | 91,32% |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21% | 0,026768 | 92,02% |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84% | 0,007802 | 95,36% |
| Q6_K | 3,38 GB | 0,005166 | 96,63% | 0,002594 | 97,25% |
| Q8_0 | 4,38 GB | 0,001883 | 98,44% | 0,000674 | 98,93% |

El salto de calidad mas pronunciado se produce entre Q2_K y Q3_K_M (KL de 0,342 a 0,087), y el segundo entre Q4_K_M y Q5_K_M (KL de 0,032 a 0,011). Q2_K presenta una perdida de fidelidad notable (27% de desacuerdo top-1) y no es recomendable para tareas sensibles.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas la cache KV. Para 32K de contexto hay que anadir varios GB adicionales de cache, por lo que Q8_0 con 32K no cabe en GPUs de 8-12 GB.
- Asignacion recomendada por el autor (todas con Q8_0 y 32K de contexto): RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: Q4_K_M (2,60 GB) y Q5_K_M (2,98 GB) son viables en GPUs de 8-12 GB con contextos moderados; Q8_0 (4,38 GB) cabe en 8 GB solo con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio. El tag `endpoints_compatible` sugiere compatibilidad con APIs de tipo OpenAI a traves de llama-server.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base ni de informacion sobre modelos comparables en la documentacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Cualitativamente, se situa en la categoria de modelos densos de ~4B parametros con licencia permisiva y cuantizaciones GGUF, un segmento con alternativas habituales como Qwen2.5-3B/7B, Llama 3.2 3B o Phi-3.5-mini, pero no se aportan datos que permitan contrastar rendimiento, contexto o calidad frente a ellos.

| Aspecto | Spark-X2.6-4B-Base-GGUF | Alternativas de la categoria |
|---|---|---|
| Parametros | 4,11B densos | ~3-4B densos (no verificado) |
| Contexto | 32K | variable segun modelo |
| Licencia | Apache 2.0 | variable |
| Formato | GGUF (Q2_K a Q8_0) | GGUF habitualmente disponible |
| Benchmarks de tareas | no disponibles | no disponibles en esta ficha |

## Limitaciones y advertencias

- Es un modelo base, no instruct: no responde de forma fiable a instrucciones directas ni mantiene formatos de chat sin ajuste previo o prompting adecuado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion publicada de factualidad ni de tasas de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible; al no conocerse la composicion del dataset de entrenamiento, no se puede evaluar el sesgo.
- Idiomas soportados no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del dominante en el entrenamiento.
- Q2_K presenta una fidelidad baja (73,60% de acuerdo top-1 en WikiText-2); desaconsejado para produccion.
- El contexto de 32K figura en la tabla de hardware, pero no se confirma en la model card como longitud de contexto nativa del modelo base; conviene verificarlo antes de disenar pipelines que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar los terminos del modelo base XHToken/Spark-X2.6-4B-Base, ya que este repositorio solo cubre la cuantizacion.
- No hay garantias de soporte ni mantenimiento por parte del autor; el repositorio registra 0 likes y una unica actualizacion documentada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio del autor (assets y herramienta de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
