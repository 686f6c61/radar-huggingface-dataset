# strangelab/byline-9b-humanizer-GGUF

## Resumen

Byline-9B-humanizer-GGUF es la distribucion cuantizada en formato GGUF del modelo Byline-9B-humanizer, desarrollado por Strange Lab (strangelab). Se trata de un modelo de generacion de texto de aproximadamente 9.000 millones de parametros (8.953.803.264 segun los metadatos del Hub) especializado en reescritura de prosa y humanizacion de textos generados por IA, con enfasis en la preservacion de hechos, cifras y cadenas literales del texto original.

El modelo esta pensado para ejecutarse en local con llama.cpp, Ollama o LM Studio, y se distribuye en dos cuantizaciones principales: Q4_K_M (5,68 GB) y Q8_0 (9,53 GB). Su propuesta tecnica gira alrededor de la fidelidad: en las mediciones declaradas por el autor, ambas cuantizaciones conservan las 35 cadenas obligatorias en seis documentos largos, y entre 18 y 20 de 20 salidas no pierden cifras del texto fuente.

Su relevancia actual radica en que cubre una necesidad creciente entre desarrolladores e investigadores: disponer de un modelo local, con licencia Apache-2.0, capaz de reescribir borradores con estilo natural sin degradar la informacion factual. Los tags de la model card lo vinculan a la familia Qwen 3.5 9B, aunque la arquitectura exacta no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tags de la model card la asocian a Qwen 3.5 9B; arquitectura exacta no detallada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,68 GB) y Q8_0 (9,53 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base Byline-9B-humanizer. Los metadatos y los tags de la model card lo asocian a la familia Qwen 3.5 de 9.000 millones de parametros (tags `qwen3.5`, `qwen3.5-9b`, `cadence-9b`, `smaug-humanizer`), y el conjunto de pesos completo registrado en el Hub es de 8.953.803.264 parametros. Este repositorio concreto es una cuantizacion GGUF de dicho modelo base (`base_model: strangelab/byline-9b-humanizer`, relacion `quantized`).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento. La model card si describe el proposito del ajuste: reescritura de prosa con preservacion de hechos ("fact-preservation"), cadencia natural ("cadence"), conversion de notas en parrafos ("notes-to-prose") y eliminacion de rasgos de texto generado por IA ("anti-slop"). Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y reescritura de prosa en ingles.
- Humanizacion de borradores generados por IA ("ai-humanizer", "anti-slop").
- Transferencia de estilo ("style-transfer") y ajuste de cadencia.
- Conversion de notas o vinetas en parrafos redactados ("notes-to-prose").
- Preservacion de cadenas literales y de cifras del texto fuente durante la reescritura.
- Redaccion tecnica ("technical-writing") y asistencia de escritura conversacional.
- Uso como asistente de escritura local mediante Ollama, llama.cpp y LM Studio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Reescritura local de borradores generados por IA: el modelo puede procesar un texto producido por otro sistema y devolver una version con cadencia mas natural, con la ventaja de que las mediciones del autor muestran preservacion de 35/35 cadenas obligatorias en seis documentos largos.
- Redaccion tecnica a partir de notas: convertir listas de vinetas o apuntes en parrafos coherentes para documentacion, informes o notas de version, aprovechando la orientacion "notes-to-prose" del ajuste.
- Preservacion de cifras en textos con datos: en informes con cifras, el modelo mantiene los numeros del original en 19 de 20 salidas con Q4_K_M y en 18 de 20 con Q8_0, lo que lo hace util para reescribir borradores con datos sin recalcular ni omitir valores.
- Asistente de escritura integrado en el escritorio: mediante Writing Tools 6.1 con Ollama 0.40.22 sobre Apple M4 y cuantizacion Q4, el autor reporta 12 de 12 llamadas de preset devolviendo texto en menos de 25 segundos, con una mediana de 4,0 segundos por llamada incluyendo primeras cargas.
- Edicion de prosa en flujos con servidor caliente: en el benchmark de velocidad de reescritura sobre Apple M4 con llama.cpp b13269, el modo DFlash Q4 completo seis textos cortos en 13,22 segundos y tres extractos largos en 12,72 segundos, adecuado para herramientas de edicion con respuesta casi interactiva.
- Generacion de texto en entornos sin GPU dedicada: con 5,68 GB en Q4_K_M, el modelo puede ejecutarse en equipos Apple Silicon (M4 en las pruebas del autor) o en GPU de consumo, sin depender de API externas.
- Procesamiento por lotes de reescritura con llama.cpp: la integracion nativa con llama.cpp y el formato GGUF permiten automatizar la reescritura de colecciones de textos en pipelines locales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Prueba | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano de pesos | 5,68 GB | 9,53 GB |
| Cadenas obligatorias preservadas en seis textos largos | 35/35 | 35/35 |
| Salidas sin cifras fuente ausentes (de 20) | 19/20 | 18/20 |

Conjunto: 20 prompts de escritura, incluidos seis documentos largos. El autor advierte que la presencia de numeros no comprueba su significado.

Prueba de Writing Tools 6.1 Rewrite con proveedor Ollama 0.40.22, cuantizacion Q4 sobre Apple M4, seis entradas cortas repetidas dos veces:

| Metrica | Valor |
|---|---|
| Llamadas de preset con texto en menos de 25 s | 12/12 |
| Mediana de tiempo por llamada (incluye primeras cargas) | 4,0 s |
| Llamadas por defecto con texto en menos de 25 s | 0/1 (se detuvo tras el primer timeout) |

Prueba de velocidad de reescritura en Apple M4, Byline Q4, llama.cpp b13269, servidor caliente:

| Modo | Seis textos cortos (s) | Seis textos inversos (s) | Tres extractos largos (s) | Coincidencias de texto frente a modo por defecto |
|---|---|---|---|---|
| Por defecto | 26,77 | 28,25 | 32,40 | — |
| Prompt lookup | 17,13 | 18,07 | 18,46 | 14/15 |
| DFlash Q4 | 13,22 | 12,43 | 12,72 | 14/15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,68 GB de pesos en Q4_K_M y 9,53 GB en Q8_0, mas la memoria adicional para contexto y estados de atencion (no cuantificada en la informacion disponible).
- GPU de consumo: Q4_K_M cabe con holgura en GPU de 8 GB o superiores; Q8_0 requiere alrededor de 10-12 GB, por lo que encaja en GPU de 12 GB o mas.
- Pruebas del autor: ejecutado en Apple M4 con cuantizacion Q4 mediante Ollama 0.40.22 y llama.cpp b13269.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio (mencionados en la model card); la libreria declarada es gguf.
- Latencia y throughput estimados segun el autor: mediana de 4,0 s por llamada de preset en Writing Tools con Q4 en M4 (incluyendo primeras cargas); 12,43-13,22 s totales para seis textos cortos con DFlash Q4 en servidor caliente.
- No se proporcionan requisitos para GPU de datacenter (A100, H100) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byline-9b-humanizer-GGUF | 8.953.803.264 | No disponible | 35/35 cadenas preservadas (Q4 y Q8); 19/20 y 18/20 cifras completas | Apache-2.0 | Hugging Face (GGUF) |
| byline-9b-humanizer (modelo base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Alternativas de reescritura local del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (humanizacion de texto en local) con parametros, contexto o resultados medibles.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language` de la model card; no hay evidencia de calidad en otros idiomas.
- Los benchmarks son mediciones propias del autor y estan marcadas como no verificadas (`verified: false`); no hay evaluaciones independientes publicadas.
- El autor advierte explicitamente que "la presencia de numeros no comprueba su significado": preservar cifras no garantiza correccion factual, y 1 de 20 salidas con Q4 y 2 de 20 con Q8 perdieron numeros del texto fuente.
- En la prueba de Writing Tools, el preset por defecto no devolvio texto en menos de 25 segundos (0/1), por lo que el modo por defecto puede no ser adecuado para flujos interactivos con timeouts estrictos.
- No hay datos publicados de sesgos, de riesgo de alucinacion medido con benchmarks estandar, ni de longitud maxima de contexto.
- La cuantizacion Q8_0 no supera a Q4_K_M en preservacion de cifras en las pruebas del autor (18/20 frente a 19/20), por lo que elegir Q8 no garantiza mayor fidelidad numerica en todos los casos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `strangelab/byline-9b-humanizer` antes de desplegar en produccion.
- Los tiempos de respuesta reportados corresponden a Apple M4 con Q4 y servidor caliente; en hardware distinto la latencia puede variar de forma significativa.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Descarga directa Q4_K_M: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/resolve/main/byline-9b-Q4_K_M.gguf
- Resultados de Writing Tools: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/writing-tools.json
- Resultados de velocidad de reescritura: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/rewrite-speed.json
- Modelo base: https://huggingface.co/strangelab/byline-9b-humanizer
