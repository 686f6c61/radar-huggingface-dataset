# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research

## Resumen

Moon-Beam 2 · 8B-A1B · Research GGUF es un conjunto de 11 ficheros cuantizados en formato GGUF derivados de tablinum/Moon-Beam-2-8B-A1B-Research, que a su vez es un experimento de adaptacion (un adaptador de "lite-beam") sobre el modelo base Moon-Beam 1. El autor, tablinum, lo publica como vista previa de investigacion: sirve para reproducir sus mediciones y evaluar cuanto se puede comprimir el modelo, no como sustitucion del lanzamiento final Moon-Beam-2-8B-A1B-GGUF.

El modelo combina una arquitectura Mixture-of-Experts (MoE) con 8B parametros totales y aproximadamente 1B activos, con ventana de contexto de 131.072 tokens en esta version de investigacion, y un esquema de entrenamiento en el que una parte de las capas intermedias se ejecuta dos veces. La relevancia practica es alta porque el rango de tamano de los ficheros va de 2,07 GB a 8,41 GB, lo que permite ejecutar un MoE de 8B en GPUs de consumo y hasta en hardware con memoria muy limitada, con cuantizaciones Agnosticas denominadas Lite-Beam v2 / LB2 orientadas a capas criticas.

Los ficheros funcionan en llama.cpp sin parches y estan etiquetados con licencia MIT y soporte solo para ingles en esta model card. Se recomienda muestreo con temperatura 1.0, top-p 0.95 y top-k 20, y advertencias explicitas contra decodificacion greedy o temperaturas bajas por riesgo de bucles de repeticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer con capas intermedias ejecutadas dos veces ("lite-beam"); arquitectura del modelo base no detallada |
| Parametros totales | 7.893.392.800 (~8B) |
| Parametros activos | ~1B (segun el nombre 8B-A1B y la descripcion del autor) |
| Longitud de contexto | 131.072 tokens en esta version de investigacion |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, MXFP4_MOE, IQ3_XXS, LB2-IQ2_M, LB2-IQ2_XXS, LB2.1-IQ2_XXS, LB2-IQ1_M, LB2.1-IQ1_S-Ultra |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (11 ficheros, de 2,07 GB a 8,41 GB; repositorio de 46,9 GB) |

## Arquitectura y entrenamiento

La version de investigacion de Moon-Beam 2 entrena un adaptador pequeno sobre Moon-Beam 1 para que el modelo pueda ejecutar sus capas intermedias dos veces, de manera que el estado se recalcula a traves de un bloque central y se evita aumentar parametros lineales. El modelo es MoE: los parametros totales son 7,89B y los activos en cada token aproximadamente 1B, lo que reduce el coste computacional frente a un denso de 8B.

Los ficheros GGUF cuantizan los pesos adaptados del experimento, no el modelo base sin ajustar. En esta version de investigacion cada capa ejecuta una sola vez; las versiones con loop (ejecucion doble de capas intermedias) pertenecen a la linea Lite-Beam, cuyas bandejas LB2 priorizan los primeros y ultimos capas y las capas en bucle. No se detalla el regimen de entrenamiento (numero de tokens, mix del dataset) ni si hubo RLHF/DPO mas alla de lo indicado en la model card; esa informacion no esta disponible. Las cuantizaciones LB2/LB2.1 se generaron con un matriz de importancia basada en trazas de razonamiento y pasajes de biblioteca, lo cual es coherente con la evaluacion posterior sobre EngramBench (recuperacion de biblioteca).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activado ("thinking on"), pensado para problemas complejos con hasta 32.000 tokens de salida.
- Razonamiento en tareas de chat, codigo y matematicas, medido en la tabla de divergencia KL y coincidencia de siguiente token del autor.
- Uso como modelo conversacional (etiqueta "conversational" y pipeline text-generation).
- Compatibilidad con endpoints de inferencia y con llama.cpp estándar (llama-server, con -fa on y -ngl 99).
- Soporte para contexto largo de 131.072 tokens en esta version, aunque el autor remite al lanzamiento final (3,1M de tokens de ventana) para uso real en conversaciones largas.
- Capa de "biblioteca cerrada/abierta" (EngramBench) para tareas de recuperación de pasajes, según la evaluación del autor.
- No se indica capacidad de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Servidores de chat local en GPU de consumo: los ficheros de 2,84 GB a 4,96 GB (IQ2_XXS, Q4_K_M, IQ4_XS) caben en tarjetas de 8 a 12 GB y permiten servir un MoE de 8B con contexto util para conversaciones de ingenieria.
- Reproduccion de mediciones del autor: el conjunto de 11 ficheros esta publicado precisamente para repetir los datos de KL y coincidencia de siguiente token frente a los pesos BF16.
- Evaluacion de compresion extrema: los ficheros LB2.1-IQ1_S-Ultra (2,07 GB) y LB2-IQ1_M (2,37 GB) sirven para probar el limite inferior de calidad aceptable antes de desplegar un modelo en Raspberry Pi, portatiles sin GPU o edge.
- Asistentes de codigo y mates con decodificacion de 32K tokens de salida: para problemas que requieren cadenas de razonamiento largas, con temperatura 1.0, top-p 0.95 y top-k 20 para evitar bucles.
- Aplicaciones de busqueda y respuesta con biblioteca: el autor evalua con EngramBench (biblioteca abierta/cerrada), por lo que el modelo puede usarse como cabecera generativa de un sistema RAG donde el contexto de biblioteca se inyecta en la ventana.
- Experimentacion de agentes multi-paso en ingles: con el modelo de investigacion, se puede integrar en pipelines locales de llama.cpp para iteraciones rapidas sin coste de API.
- Benchmark interno de tareas de chat y generacion en ingles en entornos sin conectividad, dado que todo el stack (GGUF + llama.cpp) es offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor proporciona metricas de fidelidad de cuantizacion (divergencia KL y porcentaje de coincidencia del siguiente token frente a los pesos BF16 de investigacion), evaluadas sobre 16 fragmentos de 2.048 tokens:

| Fichero | Tamano (GB) | KL chat/codigo/mates | Mismo token chat/codigo/mates | KL WikiText | Mismo token WikiText |
|---|---:|---:|---:|---:|---:|
| RP-Q8_0 | 8,41 | 0,0008 | 99,19% | 0,0018 | 98,00% |
| RP-Q6_K | 7,23 | 0,0012 | 98,98% | 0,0028 | 97,55% |
| RP-Q4_K_M | 4,96 | 0,0064 | 97,47% | 0,0158 | 94,47% |
| RP-IQ4_XS | 4,85 | 0,0060 | 97,62% | 0,0163 | 94,15% |
| RP-MXFP4_MOE | 4,38 | 0,0207 | 95,46% | 0,0487 | 90,10% |
| RP-IQ3_XXS | 3,70 | 0,0272 | 94,97% | 0,0741 | 88,20% |
| LB2-IQ2_M | 3,23 | 0,0497 | 93,69% | 0,1249 | 85,17% |
| LB2-IQ2_XXS | 2,84 | 0,0839 | 91,18% | 0,2073 | 80,77% |
| LB2.1-IQ2_XXS | 2,84 | 0,0857 | 91,59% | 0,2074 | 80,79% |
| LB2-IQ1_M | 2,37 | 0,1666 | 87,74% | 0,3724 | 73,98% |
| LB2.1-IQ1_S-Ultra | 2,07 | 0,2855 | 83,57% | 0,5825 | 68,03% |

Adicionalmente, el autor publica resultados orientativos en EngramBench (24 a 50 preguntas por test) sobre pesos de Moon-Beam 1 con la receta Lite-Beam v2: Q4_K_M (4,94 GB) 8% y 82% (biblioteca cerrada/abierta), IQ2_M (3,23 GB) 6% y 84%, IQ2_XXS (2,84 GB) 6% y 82%, IQ1_M (2,37 GB) 2% y 80% e IQ1_S (2,07 GB) 2% y 44%. El propio autor pide leer estos datos "como direccion, no como puntuacion".

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,5 GB (IQ1_S-Ultra, 2,07 GB de pesos) y ~9-10 GB (Q8_0, 8,41 GB de pesos) mas overhead de contexto KV cache; con ventana de 131.072 tokens el KV cache puede dominar el consumo, por lo que en GPU de 12 GB conviene reducir el contexto o usar cache cuantizado en llama.cpp.
- GPU recomendadas: A100/H100 para Q8_0 con contexto completo; RTX 4090/3090 para Q6_K y Q4_K_M con contexto medio; RTX 4060 Ti 16 GB o 4070 Super para Q4_K_M; GPUs de 8 GB para MXFP4_MOE o IQ3_XXS.
- Cabe en GPU de consumo: si, desde 4-6 GB para IQ2_M/IQ2_XXS/IQ1_M/IQ1_S-Ultra; en 8 GB caben IQ3_XXS y MXFP4_MOE; en 12 GB, Q4_K_M/IQ4_XS.
- Opciones de despliegue: llama.cpp (llama-server, con -fa on y -ngl 99), extensions tipo Ollama/llama-cpp-python que acepten GGUF; el autor no menciona vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; el modelo activa ~1B parametros, por lo que el rendimiento depende mas del ancho de banda de memoria que del total de parametros, pero no se publican cifras.
- Recomendaciones del autor: temperatura 1.0, top-p 0.95, top-k 20, thinking on, y al menos 32K tokens de salida permitidos; evitar decodificacion greedy y temperaturas bajas.

## Comparativa con modelos similares

No hay datos de benchmarks publicados de referencia directa en la informacion disponible. Las alternativas mas cercanas por categoria (MoE de ~8B con ~1B activos o modelos de 8B cuantizables en GGUF para llama.cpp) son las siguientes, pero no se dispone de resultados comparativos cotejados:

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad en GGUF |
|---|---|---|---|---|
| Moon-Beam-2-8B-A1B (research, este) | ~7,89B / ~1B | 131.072 | MIT | Si, 11 ficheros |
| Moon-Beam-2-8B-A1B (lanzamiento final) | ~7,89B / ~1B (estimado) | 3,1M | MIT (del repositorio base) | Si, en tablinum/Moon-Beam-2-8B-A1B-GGUF |
| Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1 | no disponible | no disponible | no disponible | Si (checkpoint 1) |
| Otros MoE ~8B/A1B y 8B densos cuantizados en GGUF | no disponible | no disponible | varias | si, tipicamente |

Los datos de terceros no se han podido verificar en la informacion proporcionada, por lo que la comparativa se limita a los propios artefactos de tablinum.

## Limitaciones y advertencias

- Es una version exclusivamente de investigacion: el propio autor indica que para uso real debe emplearse el lanzamiento final Moon-Beam-2-8B-A1B-GGUF (ventana de 3,1M tokens con session ledger), y que estos ficheros sirven para reproducir mediciones y probar minimos de tamano.
- Solo ingles acreditado en el campo language de la model card; no se garantiza comportamiento en otros idiomas.
- Riesgo de bucles de repeticion en razonamiento largo si se usa decodificacion greedy o temperatura baja: el autor exige temperatura 1.0, top-p 0.95 y top-k 20.
- En cuantizaciones por debajo de ~4 GB la fidelidad cae: IQ1_S-Ultra presenta KL de 0,5825 en WikiText y 68,03% de coincidencia de siguiente token; IQ1_M y IQ2_XXS quedan en 73,98%-80,77% en WikiText.
- Las cifras de EngramBench son sobre pesos de Moon-Beam 1, no sobre esta adaptacion, y con 24-50 preguntas por test: el propio autor pide no tomarlas como puntuacion.
- El contexto efectivo con KV cache en GPU de consumo puede ser mucho menor que los 131.072 tokens nominales por limites de memoria, y el modelo no implementa en esta version el session ledger del lanzamiento final.
- Licencia MIT permite uso comercial, pero no se documentan terminos adicionales ni una declaracion de responsabilidad del autor; falta informacion de sesgos, datos de entrenamiento y evaluaciones de seguridad.
- No se documentan capacidades de tool calling, function calling, vision ni audio; cualquier uso en agentes debe validarse empiricamente.
- El repositorio ocupa 46,9 GB porque contiene 11 cuantizaciones; no es necesario descargarlo entero para desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Modelo base (adaptador research): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Lanzamiento final GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Descarga de los 11 ficheros: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research/tree/main
