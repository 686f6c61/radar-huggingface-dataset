# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Xylolabs/granite-3.0-8b-base-GGUF es una familia de cuantizaciones GGUF del modelo base ibm-granite/granite-3.0-8b-base, publicada por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una distribucion optimizada del modelo de IBM en formato GGUF, calibrada con imatrix y evaluada frente a la referencia BF16, con el objetivo de reducir los requisitos de memoria sin degradar en exceso la calidad de la distribucion de tokens.

El modelo subyacente es un transformer decoder-only de 8.170.835.968 parametros (aproximadamente 8,2 mil millones) desarrollado por IBM dentro de la familia Granite 3.0. Esta pensado para generacion de texto, razonamiento y tareas de lenguaje general, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. El contexto nativo documentado en la model card de esta cuantizacion es de 32K tokens.

La relevancia de esta publicacion radica en la escalera de cuantizaciones disponible: desde Q2_K hasta Q8_0, ademas de variantes IQ propias de Xylolabs (IQ1_S hasta IQ4_NL), con tamanos que van de 1,8 GB a 8,68 GB. Esto permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta aceleradores de datacenter, manteniendo en los niveles altos (Q6_K, Q8_0) una concordancia top-1 superior al 97 % con la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0 de IBM) |
| Parametros totales | 8.170.835.968 (aprox. 8,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; variantes Xylolabs IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base ibm-granite/granite-3.0-8b-base es un transformer decoder-only de aproximadamente 8,2 mil millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base de IBM, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion: se han generado los ficheros GGUF con calibracion imatrix y se ha evaluado la fidelidad de cada nivel mediante divergencia KL y concordancia top-1 frente a la referencia BF16, sobre WikiText-2 y un corpus de prosa reservado. Los resultados muestran una degradacion controlada: Q4_K_M alcanza un 93,75 % de concordancia top-1 en WikiText-2 (KL 0,0202), mientras que Q8_0 llega al 98,47 % (KL 0,0008). Las variantes por debajo de 4,5 bits por peso estan marcadas como pendientes de evaluacion y orientadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto autoregresiva en el modelo base; esta publicacion es una cuantizacion del checkpoint base, no del instruct.
- Razonamiento y conocimiento general heredados del modelo Granite 3.0 de IBM.
- Generacion de codigo y matematicas como capacidades del modelo base (sin datos de benchmark especificos en la informacion disponible).
- No incluye modo thinking ni etiquetas think: es un modelo base, no un modelo instruct o razonador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el checkpoint base.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de texto en local con llama.cpp: usar `llama-cli -hf Xylolabs/granite-3.0-8b-base-GGUF:Q4_K_M` permite arrancar el modelo en una maquina de consumo con unos 5 GB de pesos, adecuado para prototipado rapido y pruebas offline.
- Fine-tuning ligero sobre una base cuantizada para tareas de dominio: al ser un modelo base, sirve como punto de partida para ajuste supervisado o para evaluar la viabilidad de un dominio antes de invertir en el modelo completo en BF16.
- Despliegue en GPUs de 24 GB con contexto completo: la model card indica que Q8_0 (8,68 GB) cabe en una RTX 4090 o 3090 con contexto de 32K, lo que permite ejecutar el modelo a maxima fidelidad en hardware de consumo alto.
- Servicio de inferencia en entornos con memoria muy restringida: las variantes IQ1_S (1,84 GB) e IQ2_XXS (2,27 GB) permiten ejecutar el modelo en equipos con menos de 4 GB de VRAM, a costa de una fidelidad menor.
- Evaluacion comparativa de cuantizaciones: los datos de KL y concordancia top-1 publicados permiten elegir el nivel de cuantizacion en funcion del presupuesto de memoria y de la tolerancia a la degradacion, sin necesidad de re-evaluar.
- Generacion de texto por lotes en CPU: al ser GGUF compatible con llama.cpp, puede ejecutarse en servidores sin GPU para tareas de generacion no interactivas donde la latencia no es critica.
- Base para pipelines de investigacion en procesamiento de lenguaje natural: al estar bajo Apache 2.0 y en formato GGUF, es facil de integrar en experimentos que requieran un modelo de ~8B reproducible y de bajo coste.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,199882 | 81,28 % | 0,305275 | 73,47 % |
| Q3_K_M | 4,00 GB | 0,068131 | 89,06 % | 0,082745 | 86,28 % |
| IQ4_XS | 4,43 GB | 0,027567 | 92,85 % | 0,027803 | 91,28 % |
| Q4_K_S | 4,69 GB | 0,024077 | 93,07 % | 0,024957 | 91,75 % |
| Q4_K_M | 4,94 GB | 0,020249 | 93,75 % | 0,019896 | 92,84 % |
| Q5_K_M | 5,80 GB | 0,007192 | 95,97 % | 0,007352 | 95,29 % |
| Q6_K | 6,71 GB | 0,002709 | 97,46 % | 0,002960 | 97,02 % |
| Q8_0 | 8,68 GB | 0,000816 | 98,47 % | 0,001057 | 98,07 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,8 GB (IQ1_S) y 8,68 GB (Q8_0) solo para los pesos; hay que anadir el espacio para la cache KV segun la longitud de contexto.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB); Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: si, desde modelos con 4-6 GB de VRAM usando IQ2/IQ3, hasta 24 GB para Q8_0 con contexto completo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier runtime compatible con GGUF como Ollama o LM Studio; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-GGUF | 8,2 B | 32K | Apache 2.0 | GGUF | Cuantizacion imatrix con evaluacion KL publicada |
| ibm-granite/granite-3.0-8b-base | 8,2 B | 32K | Apache 2.0 | safetensors | Modelo base original en BF16 |
| Otras cuantizaciones GGUF de Granite 3.0 8B | 8,2 B | 32K | Apache 2.0 | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de otros fabricantes; la comparacion se limita al modelo base y a la propia familia de cuantizaciones.

## Limitaciones y advertencias

- Es un modelo base, no un modelo instruct: no sigue instrucciones de forma fiable sin ajuste previo o ingenieria de prompts especifica.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion de factualidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue sin verificacion.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3, IQ2, IQ1) estan marcadas como pendientes de evaluacion y orientadas a entornos con memoria limitada; su fidelidad puede degradarse de forma notable (Q2_K baja al 81,28 % de concordancia top-1 en WikiText-2).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original de IBM por si hubiera terminos adicionales.
- El repositorio ocupa 71,6 GB, por lo que la descarga completa requiere espacio en disco considerable; se recomienda descargar solo el fichero GGUF necesario.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
