# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · Research GGUF es un conjunto de 11 archivos cuantizados en formato GGUF derivados del modelo de investigación tablinum/Moon-Beam-2-8B-A1B-Research, un modelo de lenguaje de arquitectura MoE (mixture of experts) de aproximadamente 7.893 millones de parámetros totales, de los cuales alrededor de 1.000 millones están activos por token. Lo publica el usuario tablinum bajo licencia MIT y está orientado exclusivamente a texto en inglés.

Se trata de la primera fase de experimentación de Moon-Beam 2: un adaptador pequeño que permite a Moon-Beam 1 ejecutar sus capas intermedias dos veces (looping de capas). Los archivos GGUF resultantes ocupan entre 2,07 GB y 8,41 GB y mantienen una ventana de contexto de 131.072 tokens. Su propósito principal es reproducir las mediciones del autor y explorar hasta qué punto se puede comprimir el modelo.

Es relevante ahora porque el autor ha publicado también una versión final (Moon-Beam-2-8B-A1B-GGUF) con una ventana de 3,1 millones de tokens y un sistema de "session ledger" para recuperar conversaciones largas, por lo que estos archivos de investigación funcionan como referencia técnica de cuantización (incluyendo el método propio Lite-Beam v2 con cuantizaciones IQ1/IQ2 extremas de 2,07 GB). El repositorio acumula 62.793 descargas y 4 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capas intermedias en bucle (looped layers); el modelo base Moon-Beam 1 ejecuta las capas centrales dos veces mediante un adaptador |
| Parametros totales | 7.893.392.800 (~7,89B) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, MXFP4_MOE, IQ3_XXS, LB2-IQ2_M, LB2-IQ2_XXS, LB2.1-IQ2_XXS, LB2-IQ1_M, LB2.1-IQ1_S-Ultra |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (11 archivos, 2,07 a 8,41 GB) |

## Arquitectura y entrenamiento

El modelo parte de Moon-Beam 1 y aplica un adaptador (publicado en tablinum/Moon-Beam-2-8B-A1B-Research) que permite que las capas intermedias del transformer se ejecuten dos veces. Los archivos de este repositorio contienen los pesos adaptados en formato GGUF, por lo que cada capa se consume una sola vez en la inferencia. La arquitectura es MoE, con ~7,89B parámetros totales y ~1B activos por token, ventana de 131.072 tokens y soporte de modo de razonamiento con etiquetas think.

El proceso de entrenamiento detallado (número de tokens, composición del dataset, si hubo RLHF o DPO) no está disponible en la información proporcionada. La innovación técnica destacable de esta publicación está en el lado de la cuantización: el método Lite-Beam v2 asigna más bits a la primera y última capa y a las capas en bucle (cuyos errores cuentan doble al ejecutarse dos veces); la variante LB2.1 añade una matriz de importancia (importance matrix) construida con trazas de razonamiento y pasajes de librería. Según el autor, a igual tamaño, Lite-Beam v2 está aproximadamente a la altura de archivos estándar con matriz de importancia.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation).
- Modo de razonamiento con etiquetas think activado; el autor recomienda dejar al menos 32K tokens de salida para problemas difíciles.
- Muestreo recomendado: temperatura 1,0, top-p 0,95 y top-k 20. Se advierte explícitamente de no usar decodificación greedy ni temperatura baja, por riesgo de bucles de repetición en razonamientos largos.
- Capacidades observadas en la evaluación: chat, código y matemáticas (los tres conjuntos usados para comparar los GGUF con los pesos BF16).
- Recall de contexto: en pruebas con 50 preguntas de EngramBench, los archivos (al menos los de cuantización estándar) alcanzan entre el 80 % y el 84 % de acierto con la "librería abierta", y entre el 2 % y el 8 % con la librería cerrada.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de cuantizaciones extremas: los archivos de 2,07 GB a 3,70 GB (LB2.1-IQ1_S-Ultra, LB2-IQ1_M, LB2/LB2.1-IQ2_XXS, LB2-IQ2_M, IQ3_XXS) permiten medir la degradación (KL divergence y coincidencia de siguiente token frente a BF16) en entornos con muy poca memoria.
- Reproducción de medidas del autor: los 11 archivos vienen acompañados de KL divergence y porcentaje de coincidencia de próximo token sobre 16 fragmentos de 2.048 tokens, lo que facilita replicar los experimentos en chat, código, matemáticas y WikiText.
- Chat de contexto largo en inglés en equipos modestos: con 131.072 tokens de ventana y cuantizaciones Q4_K_M (4,96 GB) o IQ4_XS (4,85 GB), se pueden mantener conversaciones extensas en una única GPU de consumo.
- Razonamiento con modo think en problemas de código o matemáticas: el autor indica usar temperatura 1,0 y hasta 32K tokens de salida para tareas difíciles, escenario típico de generación asistida de código y resolución de problemas.
- Investigación sobre recuperación en contexto (retrieval/recall): el benchmark EngramBench con librería abierta y cerrada está pensado para evaluar cuánto contexto recuerda el modelo; útil para experimentos de memoria y recuperación.
- Despliegue con llama.cpp y llama-server: el README ofrece un comando exacto (`llama-server -m ... -c 131072 -ngl 99 -fa on --temp 1.0 --top-p 0.95 --top-k 20`) que permite levantar un endpoint compatible con la API de OpenAI en local para pruebas de integración.
- Validación de cuantización para despliegues edge: el rango de 2 a 8 GB de los archivos permite probar distintos puntos de la curva tamaño/calidad antes de elegir un archivo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas internas de fidelidad de cuantización frente a los pesos BF16 de investigación, medidas sobre 16 fragmentos de 2.048 tokens:

| Archivo | Tamano (GB) | KL (chat, codigo, mate) | Mismo token (chat, codigo, mate) | KL WikiText | Mismo token WikiText |
|---|---:|---:|---:|---:|---:|
| RP-Q8_0 | 8,41 | 0,0008 | 99,19 % | 0,0018 | 98,00 % |
| RP-Q6_K | 7,23 | 0,0012 | 98,98 % | 0,0028 | 97,55 % |
| RP-Q4_K_M | 4,96 | 0,0064 | 97,47 % | 0,0158 | 94,47 % |
| RP-IQ4_XS | 4,85 | 0,0060 | 97,62 % | 0,0163 | 94,15 % |
| RP-MXFP4_MOE | 4,38 | 0,0207 | 95,46 % | 0,0487 | 90,10 % |
| RP-IQ3_XXS | 3,70 | 0,0272 | 94,97 % | 0,0741 | 88,20 % |
| RP-LB2-IQ2_M | 3,23 | 0,0497 | 93,69 % | 0,1249 | 85,17 % |
| RP-LB2-IQ2_XXS | 2,84 | 0,0839 | 91,18 % | 0,2073 | 80,77 % |
| RP-LB2.1-IQ2_XXS | 2,84 | 0,0857 | 91,59 % | 0,2074 | 80,79 % |
| RP-LB2-IQ1_M | 2,37 | 0,1666 | 87,74 % | 0,3724 | 73,98 % |
| RP-LB2.1-IQ1_S-Ultra | 2,07 | 0,2855 | 83,57 % | 0,5825 | 68,03 % |

Tests de recall con la receta Lite-Beam v2 aplicada a los pesos de Moon-Beam 1 (24 a 50 preguntas por test, que el autor pide leer como dirección, no como puntuación): Q4_K_M (4,94 GB) 8 % y 82 % (librería cerrada y abierta); IQ2_M (3,23 GB) 6 % y 84 %; IQ2_XXS (2,84 GB) 6 % y 82 %; IQ1_M (2,37 GB) 2 % y 80 %; IQ1_S (2,07 GB) 2 % y 44 %.

## Requisitos de hardware

- VRAM estimada: los archivos ocupan de 2,07 GB a 8,41 GB; sumando KV cache para 131.072 tokens y capa de contexto, la VRAM necesaria será superior al tamaño del archivo, aunque el valor exacto no está disponible.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo en el README con `-c 131072 -ngl 99 -fa on`); los archivos son GGUF y la etiqueta endpoints_compatible sugiere compatibilidad con endpoints.
- Cabida en GPU de consumo: no se indica la arquitectura de GPU soportada en la información disponible. Por tamaño de archivo, los formatos Q4_K_M (4,96 GB) e IQ4_XS (4,85 GB) caben en GPUs de consumo con 8 GB o más de VRAM, y los formatos IQ2/IQ1 (2,07-3,23 GB) en GPUs con 4-6 GB.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento y licencia) con los que construir una tabla fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 2 8B-A1B Research GGUF (este) | ~7,89B totales / ~1B activos MoE | 131.072 tokens | MIT | GGUF en HF, llama.cpp |
| Moon-Beam 2 8B-A1B GGUF (versión final) | ~7,89B (según datos del modelo base) | 3,1M tokens con session ledger | MIT (según repo) | GGUF en HF |
| Moon-Beam 2 Checkpoint 1 | no disponible | no disponible | no disponible | GGUF en HF |
| Moon-Beam 1 | no disponible | no disponible | no disponible | base del adaptador |

## Limitaciones y advertencias

- Modelo en fase de investigación: el autor recomienda usar la versión final (Moon-Beam-2-8B-A1B-GGUF) para uso real; estos archivos sirven para reproducir mediciones.
- Ventana de contexto efectiva limitada frente a la versión final: 131.072 tokens frente a 3,1 millones con session ledger.
- Solo inglés: no se documenta soporte multilingüe.
- Riesgo de bucles de repetición: el autor advierte de no usar decodificación greedy ni temperatura baja en razonamientos largos; usar temperatura 1,0, top-p 0,95, top-k 20.
- Las cuantizaciones más extremas (LB2-IQ1_M e LB2.1-IQ1_S-Ultra) degradan notablemente la fidelidad: coincidencia de próximo token del 87,74 % y 83,57 % en chat/código/matemáticas y del 73,98 % y 68,03 % en WikiText, con recall EngramBench de 44 % para IQ1_S frente al 80-84 % de formatos mayores.
- Los datos de recall de la receta Lite-Beam v2 se obtuvieron sobre Moon-Beam 1 y con 24-50 preguntas; el autor los presenta como dirección, no como puntuación.
- Riesgo de alucinación: no se documenta explícitamente en la información disponible.
- Licencia MIT: permitida para uso comercial según la licencia, aunque el estado de "research preview" debe tenerse en cuenta en producción.
- El repo ocupa 46,9 GB en total (11 archivos GGUF más assets); conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio HF (este modelo): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview
- Descarga de archivos: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research/tree/main
- Modelo base (adaptador de investigación): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Versión final: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
