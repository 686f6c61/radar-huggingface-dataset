# paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA

## Resumen

`paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA` es un adaptador LoRA de transferencia de estilo entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B`, destinado a generar pasajes de ficción en prosa de H. P. Lovecraft. Lo publica el usuario de Hugging Face paulmonday bajo licencia Apache 2.0 y con un tamaño de repositorio de 2,3 GB, coherente con un adaptador de rango alto sobre un modelo de mezcla de expertos.

El adaptador no está pensado para usarse de forma aislada: es la segunda etapa de un proceso de tres (esquema detallado → borrador → refinado). Según la model card, el adaptador tiene buen oído para la prosa pero mal criterio para la trama, de modo que pierde la coherencia sobre quién sabe qué; por eso un modelo general más fuerte planifica antes y edita después. En las historias de prueba del autor, el 87 % de las palabras del texto final procedían de los borradores del adaptador (medido como tramos compartidos de cuatro palabras).

Es relevante ahora porque documenta un caso poco habitual de LoRA sobre un modelo de mezcla de expertos con adaptadores que cubren expertos compartidos y la capa de salida, con instrucciones concretas de despliegue en vLLM nightly, lo que conviene a quienes experimentan con pipelines creativos híbridos (modelo grande + adaptador especializado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base Qwen4-35B-A3B (mezcla de expertos, segun el nombre del modelo base) |
| Parametros totales | 35B en el modelo base (no disponible el numero de parametros trainables del adaptador) |
| Parametros activos | A3B, es decir, 3B activos en el modelo base (segun la nomenclatura del ID; no disponible detalle oficial) |
| Longitud de contexto | 8192 tokens en la configuracion de despliegue probada por el autor (--max-model-len 8192) |
| Tipos de cuantizacion | No disponible; el autor indica que las versiones cuantizadas no han sido probadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y 3B activos segun su nomenclatura. El adaptador cubre tambien los expertos compartidos y la capa de salida, por lo que el despliegue requiere `--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras` y `--enable-lora-embedding-modules` en vLLM. El autor indica que el modelo base mantiene una tabla de n-gramas de unos 41 GB, que puede quedar en RAM ordinaria mediante la opcion `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`.

Los datos de entrenamiento consisten en 1.152 pasajes extraidos de 61 relatos de H. P. Lovecraft procedentes de Project Gutenberg, Project Gutenberg Australia y Wikisource. Un LLM genero un breve esquema (brief) para cada pasaje y el adaptador aprendio a redactar el pasaje a partir de ese esquema. Tambien se entreno para expandir un borrador plano corto y para reescribir una version moderna en prosa plana; la model card queda interrumpida en ese punto, por lo que no consta si hubo etapas adicionales (por ejemplo, RLHF o DPO), ni su duracion, hiperparametros o hardware de entrenamiento. No se indica el numero de tokens de entrenamiento mas alla de los 1.152 pasajes.

## Capacidades

- Generacion de texto narrativo en ingles con estilo de prosa de Lovecraft, en pasajes de 250 a 450 palabras por borrador.
- Escritura a partir de un esquema estructurado de cinco etiquetas obligatorias y en orden: `Setting`, `Characters`, `Narration`, `Context` y `Events` (con cinco a siete eventos concretos).
- Expansion de un borrador plano corto en prosa estilizada (tarea incluida en el entrenamiento).
- Reescritura de una version moderna en estilo Lovecraft (tarea incluida en el entrenamiento).
- Generacion con etiquetas think desactivadas: el script `pipeline.py` envia el texto exacto de prompt usado en el entrenamiento con el modo de razonamiento desactivado.
- No hay soporte de tool calling, agentes, vision, audio ni capacidades multilingues declaradas; el pipeline de tres etapas delega el planificado y el refinado en una API externa compatible con OpenAI.

## Casos de uso

- Generacion de relatos de terror cosmico por etapas: usar un LLM fuerte para producir el esquema de escenas, este adaptador para redactar cada pasaje de 250 a 450 palabras y un LLM fuerte para el refinado final. Es el uso para el que fue entrenado y el que el autor valida con historias de prueba.
- Prototipado de estilos de escritura para ficcion interactiva: el adaptador puede generar pasajes breves con coherencia de tono por escena, mientras el motor de la aplicacion controla la logica narrativa y el estado del mundo.
- Estilo Lovecraft en contenidos de juegos de rol o ficcion colaborativa: expansion de borradores cortos escritos por autores humanos a prosa estilizada, manteniendo el control creativo en el esquema previo.
- Reescritura estilistica de textos existentes: dado un texto moderno, el adaptador fue entrenado para reescribirlo en el estilo del genero, util en tareas de demostracion o comparacion de estilos en publicaciones tecnicas.
- Generacion de atmosferas para locales de terror o narrativas de audio: pasajes de 250 a 450 palabras que encajan con guiones y pueden encadenarse mediante el esquema escena por escena.
- Investigacion sobre transferencia de estilo con LoRA en modelos MoE: el repositorio documenta configuracion de vLLM con adaptadores sobre expertos compartidos y capa de salida, y un pipeline reproducible que sirve como caso de estudio para otros adaptadores especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas del proceso: en sus historias de prueba, el 87 % de las palabras del texto final procedian de los borradores del adaptador (medido como tramos compartidos de cuatro palabras), y en el ejemplo publico del `logbook`, alrededor del 84 %. No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion automatica de estilo.

## Requisitos de hardware

- VRAM estimada en la configuracion probada por el autor: unos 87 GB en una RTX PRO 6000 de 96 GB, con el modelo base Y el adaptador cargados, `--gpu-memory-utilization 0.92`, `--max-model-len 8192` y `--max-num-seqs 32`.
- Parte de la memoria del modelo base (la tabla de n-gramas, unos 41 GB) puede quedar en RAM ordinaria con `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`.
- GPU recomendadas segun la configuracion probada: una tarjeta de 96 GB (RTX PRO 6000). Por la memoria necesaria, tarjetas de 80 GB o menos no estan validadas; el autor afirma explicitamente que las tarjetas mas pequenas y las versiones cuantizadas no han sido probadas.
- No hay garantia de que quepa en GPU de consumo (RTX 4090 de 24 GB o similares); no probado ni documentado.
- Despliegue: vLLM nightly (probado con `0.36.0rc1.dev304+g11fe12931` y transformers 5.27.1). La version estable vLLM 0.35.0 no soporta el modelo base. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica referencia de configuracion es `--max-num-seqs 32`.
- Carga del adaptador: descarga con `hf download paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA --local-dir lovecraft-lora` y carga con `--lora-modules lovecraft=./lovecraft-lora`.
- Temperatura recomendada: 0,7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de estilo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA | 35B totales / 3B activos (base); LoRA de rango 128 | 8192 (config probada) | Sin benchmarks; 87 % de palabras del borrador en pruebas del autor | Apache 2.0 | Publico en HF, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible | Sin datos de estilo Lovecraft | No disponible en la informacion | Publico en HF |
| Otros LoRA de estilo Lovecraft sobre modelos abiertos | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes para comparar con alternativas de la misma categoria; los unicos datos ciertos se refieren al modelo base y al propio adaptador.

## Limitaciones y advertencias

- El adaptador NO debe usarse solo: segun el autor, tiene buena prosa pero mal criterio de trama, pierde la coherencia sobre que personaje sabe que y sus relatos no cuadran. Requiere planificado previo y refinado posterior con un LLM fuerte.
- Formato rigido de prompt: el adaptador solo se entreno con cinco etiquetas (`Setting`, `Characters`, `Narration`, `Context`, `Events`) y en ese orden; un prompt distinto degradara la calidad. Los esquemas detallados funcionan mucho mejor que los escasos.
- Solo ingles: el campo `language` es `en`; no hay cobertura multilingue declarada y el estilo Lovecraft es idiomatico del ingles.
- Los esquemas deben incluir eventos concretos; el adaptador no inventa una trama coherente por si mismo.
- Despliegue fragil: vLLM 0.35.0 no soporta el modelo base; hace falta el build nightly y `--trust-remote-code` (ejecuta codigo Python del repositorio del modelo base), con riesgo de seguridad y de reproducibilidad asociado.
- Memoria elevada: unos 87 GB en la configuracion oficial; sin cuantizaciones probadas, el uso en tarjetas de 24 a 80 GB no esta validado.
- Sin datos de evaluacion automatica de calidad ni de seguridad; el riesgo de alucinacion narrativa (incoherencias, errores factuales sobre personajes) es relevante si no se aplica el refinado de la etapa 3.
- Modelo con 0 descargas y 0 likes en el momento de la extraccion: no hay evidencia externa de uso en produccion ni comunidad que reporte fallos.
- Datos de entrenamiento basados en obras de Lovecraft de dominio publico, pero no se detalla el procedimiento exacto de filtrado ni la composicion por epoca.
- Licencia Apache 2.0 del adaptador: permite uso comercial, pero el modelo base tiene su propia licencia que hay que verificar antes de desplegar; no consta aqui su texto.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo de esquema (etapa 1): https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/prompts/outline.md
- Archivo de refinado (etapa 3): https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/prompts/refine.md
- Script del pipeline: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/pipeline.py
- Ejemplo completo (logbook): https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/tree/main/examples/logbook
- Textos de origen: https://www.gutenberg.org/, https://gutenberg.net.au/ y https://es.wikisource.org/ (sitios mencionados en la model card)
- Indice de ruedas de vLLM nightly: https://wheels.vllm.ai/nightly/cu132
