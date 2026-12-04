# Wolkyen/Pluto-Decide-GGUF

## Resumen

Pluto Decide es un modelo de clasificación y toma de decisiones de una sola pasada, desarrollado por Wolkyen y afinado a partir de LiquidAI/LFM3-1.7B. Resuelve el problema de clasificar entradas en un conjunto cerrado de 2 a 5 opciones (o devolver una probabilidad booleana, o una puntuación ordinal) de forma determinista y de baja latencia, leyendo directamente los logits de los códigos de respuesta `A`–`E` en lugar de generar texto libre. Es relevante porque convierte un modelo conversacional de 1,7 mil millones de parámetros en un "decider" compatible con el protocolo `pplx-decider`, apto para enrutamiento, etiquetado y filtrado en pipelines de producción.

La arquitectura subyacente es la de LFM3-1.7B de Liquid AI, un transformer de aproximadamente 1.728.801.600 parámetros. El modelo se distribuye exclusivamente en formato GGUF (cinco cuantizaciones principales más una línea Flash), cuantizado con una matriz de importancia compartida (`Pluto-Decide.imatrix`), y está pensado para ejecutarse en CPU o en GPU de gama de consumo.

El modelo es monolingüe en inglés, se publica bajo licencia LFM 1.0 (etiquetada como "other") y su uso previsto es la inferencia de una sola elección por consulta, no la generación abierta. Su valor práctico está en la velocidad: más de 150 tok/s de generación en una RTX 3060 con la cuantización Q8_0 y hasta 241 tok/s con Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; las pruebas usan `-c 1024` y se documenta KV cache a `-c 512`–`2048` |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS (línea principal); Flash_IQ3_XS, Flash_IQ2_XS, Flash_IQ1_M (línea Flash) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM 1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B, un transformer denso de 1,7 mil millones de parámetros, y se ha afinado (finetune) para una tarea concreta: la lectura de un código de respuesta entre `A` y `E` a partir de un prompt estructurado con los campos `State:`, `Question:` y `Options:`. La innovación principal no está en la arquitectura, sino en el protocolo de inferencia: en lugar de generar texto, se leen los logits del siguiente token correspondientes a los IDs 41–45 (códigos `A`–`E`) y se calibran a temperatura 2,27 para obtener probabilidades, o bien se ejecuta una generación determinista de un solo token (`n_predict: 1`, `temp: 0`).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esa información figura como no disponible. Sí se documenta el proceso de cuantización: las ocho variantes GGUF se generaron con la matriz de importancia compartida `Pluto-Decide.imatrix` (3.641.056 bytes, SHA-256 `e0a75c0e61389c64a803103052b10ad542078f82a6f0bf72263b95e2c3ed49f9`) y llevan embebida una plantilla ChatML con prefijo de asistente no-thinking y un system prompt de decisión embebido.

## Capacidades

- Clasificación de texto en 2 a 5 opciones cerradas mediante el protocolo `choice`.
- Tarea `noul`: devuelve una probabilidad booleana (sí/no) calibrada.
- Tarea `score`: devuelve una puntuación ordinal en 2 a 5 niveles.
- Lectura calibrada de probabilidades a partir de los logits de los códigos `A`–`E` (IDs 41–45) a temperatura 2,27.
- Generación determinista de un solo token (`n_predict: 1`, `temp: 0`) para respuestas reproducibles.
- Compatibilidad con el protocolo `pplx-decider` y prompts estructurados `State:` / `Question:` / `Options:`.
- Soporte de plantilla ChatML embebida con prefijo de asistente no-thinking y system prompt de decisión incluido.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en un pipeline RAG: el modelo decide a qué índice o herramienta enviar una pregunta entre 2 y 5 destinos, con una sola pasada y latencia de milisegundos gracias a la lectura directa de logits.
- Filtrado de contenido y moderación binaria: usando la tarea `noul` se obtiene una probabilidad calibrada de que una entrada sea tóxica o no apta, sin generar texto adicional.
- Etiquetado de temas en ingesta de datos: la tarea `choice` con 4–5 opciones permite clasificar documentos en categorías fijas; en el benchmark de clasificación de temas (dbpedia_14) alcanza el 100 % en todas las cuantizaciones principales.
- Puntuación ordinal de reseñas o tickets: la tarea `score` con 2–5 niveles asigna una severidad o sentimiento de forma determinista, útil para priorización automática de colas de soporte.
- Evaluación de respuestas en pipelines de control de calidad: dado un par pregunta/respuesta, el modelo decide entre opciones como "correcta", "parcial" o "incorrecta" en una sola llamada.
- Clasificación en el borde (edge) o en CPU: con cuantizaciones IQ3_XS (en torno a 1 GB) y Q4_K_M, cabe en equipos sin GPU dedicada y mantiene más de 200 tok/s de generación en una RTX 3060, lo que permite desplegarlo en servicios de bajo coste.
- Decisión booleana en agentes: integrado como paso previo, decide si una consulta requiere escalado a un humano o si puede resolverse automáticamente, con salida de un solo token y sin riesgo de divagación.

## Benchmarks y rendimiento

Evaluación sobre 120 preguntas retenidas (`seed=42`, reparto equilibrado entre `A`–`E`): 3 temas × 4 recuentos de opciones × 10 preguntas por celda, con `llama-server` y lectura de un solo paso.

| Modelo | Global (120) | Sentido común (40) | Ciencia QA (40) | Clasificación de temas (40) | 2 opciones (30) | 3 opciones (30) | 4 opciones (30) | 5 opciones (30) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pluto-Decide-Q8_0 | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,33 % | 90,00 % | 80,00 % | 86,67 % |
| Pluto-Decide-Q4_K_M | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,33 % | 93,33 % | 80,00 % | 83,33 % |
| Pluto-Decide-Q4_0 | 87,50 % | 80,00 % | 82,50 % | 100,00 % | 96,67 % | 90,00 % | 80,00 % | 83,33 % |
| Pluto-Decide-IQ3_M | 87,50 % | 85,00 % | 77,50 % | 100,00 % | 93,33 % | 93,33 % | 86,67 % | 76,67 % |
| Pluto-Decide-IQ3_XS | 89,17 % | 87,50 % | 80,00 % | 100,00 % | 96,67 % | 93,33 % | 86,67 % | 80,00 % |
| Pluto-Decide-Flash_IQ3_XS | 87,50 % | 87,50 % | 75,00 % | 100,00 % | 96,67 % | 93,33 % | 86,67 % | 73,33 % |
| Pluto-Decide-Flash_IQ2_XS | 76,67 % | 67,50 % | 62,50 % | 100,00 % | 83,33 % | 76,67 % | 83,33 % | 63,33 % |
| Pluto-Decide-Flash_IQ1_M | 59,17 % | 55,00 % | 37,50 % | 85,00 % | 66,67 % | 66,67 % | 56,67 % | 46,67 % |

Velocidad medida en una NVIDIA GeForce RTX 3060 (12 GB) con `llama-bench -p 512,128 -n 128,32 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -r 3`:

| Modelo | Prefill `pp512` (tok/s) | Prefill `pp128` (tok/s) | Generación `tg128` (tok/s) | Generación `tg32` (tok/s) |
| --- | --- | --- | --- | --- |
| Pluto-Decide-Q8_0 | 9070,97 | 6589,12 | 153,96 | 151,78 |
| Pluto-Decide-Q4_K_M | 8271,76 | 6113,13 | 222,59 | 218,35 |
| Pluto-Decide-Q4_0 | 8518,36 | 6736,90 | 241,67 | 236,79 |
| Pluto-Decide-IQ3_M | 7959,34 | 6297,06 | 202,70 | 199,58 |
| Pluto-Decide-IQ3_XS | 8093,95 | 6400,67 | 204,35 | 201,12 |
| Pluto-Decide-Flash_IQ3_XS | 8181,23 | 6484,06 | 212,72 | 208,86 |
| Pluto-Decide-Flash_IQ2_XS | 6961,58 | 5489,16 | 200,67 | 197,24 |
| Pluto-Decide-Flash_IQ1_M | 6902,32 | 4000,41 | 237,75 | 232,56 |

## Requisitos de hardware

- VRAM mínima igual al tamaño del archivo cuantizado más 0,4–0,5 GB de KV cache y buffers en tiempo de ejecución con `-c 512`–`2048`.
- Q8_0: 1,85 GB de archivo, aproximadamente 2,3 GB de VRAM/RAM mínimos.
- Q4_K_M: 1,02 GiB de archivo, en torno a 1,5 GB de VRAM/RAM.
- IQ3_XS e IQ3_M: por debajo de 1 GB de archivo, aptos para GPUs de 2 GB o incluso CPU.
- Flash_IQ1_M: la variante más pequeña, pero con una caída de precisión notable (59,17 % global).
- GPU recomendadas: cualquier GPU de consumo con al menos 2–3 GB de VRAM; las pruebas oficiales se hicieron en una RTX 3060 de 12 GB con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0`.
- Cabe en GPU de consumo: sí, desde GTX 1650 o superior con 4 GB; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y `llama-server` (usados en los benchmarks), así como cualquier runtime compatible con GGUF (Ollama, LM Studio).
- Throughput estimado: 153–241 tok/s de generación y 6.900–9.070 tok/s de prefill en RTX 3060, según cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión global (120) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Pluto-Decide (Q8_0) | 1,73 B | no disponible | 87,50 % | LFM 1.0 | GGUF en HF |
| Pluto-Decide-Flash_IQ1_M | 1,73 B | no disponible | 59,17 % | LFM 1.0 | GGUF en HF |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | no disponible | no disponible | LFM 1.0 | safetensors en HF |

No se dispone de datos de benchmarks de clasificación para LFM3-1.7B base en la información proporcionada, por lo que la comparación de rendimiento con el modelo original no es posible. Tampoco se han encontrado en la información disponible otros modelos de clasificación de la misma categoría con los que comparar directamente.

## Limitaciones y advertencias

- Modelo monolingüe en inglés: no se ha entrenado ni evaluado para castellano u otros idiomas.
- Diseñado exclusivamente para clasificación y decisión cerrada (2–5 opciones); no es un modelo de generación abierta ni de conversación general.
- Riesgo de alucinación en la lectura de logits si el prompt no sigue el formato `State:` / `Question:` / `Options:` esperado.
- La precisión cae drásticamente en cuantizaciones muy agresivas: Flash_IQ2_XS baja al 76,67 % y Flash_IQ1_M al 59,17 %, frente al 87,50 % de las cuantizaciones principales.
- El rendimiento en ciencia QA es el punto más débil (77,50–85,00 %), con caídas hasta el 37,50 % en Flash_IQ1_M.
- La licencia LFM 1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en producción.
- La longitud de contexto no está documentada en la model card; las pruebas se limitan a `-c 1024`, por lo que no se recomienda su uso con prompts largos sin validación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La temperatura de calibración (2,27) es específica del modelo; usar otra temperatura altera las probabilidades de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor: https://wolkyen.grok.me
- Licencia: LICENSE (incluida en el repositorio)
- Matriz de importancia: `Pluto-Decide.imatrix` (en el repositorio)
