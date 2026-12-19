# strangelab/byline-9b-humanizer-GGUF

## Resumen

byline-9b-humanizer-GGUF es la version cuantizada en formato GGUF del modelo byline-9b-humanizer, desarrollado por Strange Lab (strangelab) y publicado en Hugging Face. Se trata de un modelo de 8.953.803.264 parametros (aproximadamente 9B) orientado a la reescritura de texto y a la "humanizacion" de borradores generados por IA, con enfasis declarado en la preservacion de hechos, cifras y cadenas literales durante la reescritura. Los tags del repositorio apuntan a una base Qwen 3.5 de 9B (qwen3.5-9b) y a un linaje de modelos de escritura denominado cadence-9b / smaug-humanizer.

El modelo resuelve un problema concreto: reescribir notas, borradores o texto generado por IA para que suenen naturales (variacion de cadencia, prosa fluida, ausencia de "slop") sin perder la informacion factual del original. La model card incide especialmente en la conservacion de cadenas obligatorias y de cifras en textos largos, un punto debil tipico de los modelos de reescritura.

La relevancia practica de esta publicacion es que ofrece pesos cuantizados listos para ejecucion local en Ollama, llama.cpp y LM Studio, con dos variantes documentadas (Q4_K_M de 5,68 GB y Q8_0 de 9,53 GB) y mediciones de velocidad y de fidelidad de contenido realizadas por el autor sobre Apple M4. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base declarada Qwen 3.5 9B; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original: los tags del repositorio identifican la base como Qwen 3.5 9B y el pipeline como text-generation, pero no se publican en la model card el numero de capas, el tipo de atencion, la longitud de contexto nativa ni el esquema de entrenamiento (tokens de preentrenamiento, composicion del dataset, uso de SFT, RLHF o DPO). Tampoco se documenta si el ajuste se realizo por fine-tuning completo o mediante adaptadores.

Lo que si se documenta es el proposito del ajuste: el modelo esta especializado en reescritura de prosa y en conversion de notas a parrafos (notes-to-prose), con un objetivo explicito de preservacion de hechos (fact-preservation) y de "cadencia" natural. La model card menciona un modo de razonamiento controlable mediante la etiqueta think (se ejecuta con `--think=false` en Ollama), lo que sugiere que el modelo base incorpora un mecanismo de thinking que puede desactivarse para reducir latencia en tareas de reescritura. No hay informacion disponible sobre tecnicas de decodificacion especulativa, atencion lineal u otras innovaciones en el modelo original; las mediciones de velocidad comparan configuraciones de inferencia (default, prompt lookup y DFlash Q4) en llama.cpp, no cambios en la arquitectura.

## Capacidades

- Reescritura de texto: transforma borradores, notas o texto generado por IA en prosa mas natural, con control de estilo y cadencia.
- Humanizacion / anti-slop: orientado a eliminar patrones reconocibles de texto generado por IA.
- Notes-to-prose: convierte listas de puntos en parrafos cohesionados.
- Preservacion de hechos: mantiene cadenas literales obligatorias y cifras del texto fuente (35/35 cadenas y 19/20 salidas sin cifras perdidas en Q4_K_M segun el autor).
- Escritura tecnica y asistencia de redaccion (tags technical-writing, writing-assistant).
- Conversacional: el tag conversational indica soporte de interaccion en formato dialogo.
- Modo thinking controlable: puede ejecutarse con la etiqueta think desactivada (`--think=false`) para respuestas mas rapidas.
- Generacion de texto en ingles unicamente (idioma declarado: en).
- No se documentan capacidades de vision, audio, tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Reescritura local de borradores generados por IA: el modelo se ejecuta en Ollama o llama.cpp sobre hardware de consumo y reescribe un texto para reducir marcas de estilo "IA" sin salir de la maquina, lo que resulta adecuado para contenido sensible que no debe enviarse a APIs externas.
- Conversion de notas a prosa en documentacion tecnica: a partir de una lista de puntos, el modelo produce parrafos con cadencia natural; la preservacion de cadenas literales (35/35 en las pruebas del autor) lo hace util para documentacion con identificadores, nombres de funciones o comandos que no deben alterarse.
- Asistencia de redaccion en editores tipo Writing Tools: la model card documenta su uso como proveedor de reescritura en Writing Tools 6.1 sobre Ollama, con 12/12 llamadas de preset devolviendo texto en menos de 25 segundos y una mediana de 4,0 segundos por llamada en un M4.
- Reescritura de informes con cifras: en textos con datos numericos, el Q4_K_M conservo todas las cifras fuente en 19 de 20 salidas, lo que lo hace apto para borradores de informes donde la perdida de un numero es critica (siempre con revision humana).
- Redaccion de correos y comunicaciones internas: el modelo convierte notas breves en mensajes con tono natural en ingles, aprovechando su especializacion en prosa y su bajo coste de ejecucion local.
- Generacion de variantes de estilo para pruebas A/B de contenido: al ser un modelo de style-transfer, permite producir varias versiones de un mismo texto con distinta cadencia para evaluar cual funciona mejor.
- Prototipado de pipelines de reescritura en llama.cpp: las mediciones del autor con prompt lookup y DFlash Q4 (13,22 s frente a 26,77 s en default para seis textos cortos) permiten estimar el coste de integrar el modelo en un flujo de reescritura por lotes.

## Benchmarks y rendimiento

Los datos siguientes son mediciones declaradas por el autor del modelo (campo `verified: false` en el model-index). No son benchmarks academicos estandar.

| Prueba (Strange Lab) | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano de pesos (GB) | 5,68 | 9,53 |
| Cadenas obligatorias preservadas en seis textos largos | 35/35 | 35/35 |
| Salidas sin cifras fuente perdidas (sobre 20) | 19/20 | 18/20 |

Prueba de Writing Tools 6.1 Rewrite (Ollama 0.40.22, Q4, Apple M4, seis entradas cortas dos veces):

| Metrica | Valor |
|---|---|
| Llamadas de preset con texto en menos de 25 s | 12/12 |
| Mediana de tiempo por llamada de preset (incluye primeras cargas) | 4,0 s |
| Llamadas default completadas antes del primer timeout | 0/1 (se detuvo tras el primer timeout) |

Prueba de velocidad de reescritura (Apple M4, Byline Q4, llama.cpp b13269, servidor caliente):

| Configuracion | Seis textos cortos (s) | Mismos seis en orden inverso (s) | Tres extractos largos (s) | Coincidencias con default (sobre 15) |
|---|---|---|---|---|
| Default | 26,77 | 28,25 | 32,40 | referencia |
| Prompt lookup | 17,13 | 18,07 | 18,46 | 14/15 |
| DFlash Q4 | 13,22 | 12,43 | 12,72 | 14/15 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB para Q4_K_M y 9,5 GB para Q8_0 solo en pesos; hay que sumar el espacio de la cache KV, que depende del contexto y no esta documentado.
- GPU recomendadas: no se especifican en la model card; por tamano, Q4_K_M cabe en GPUs consumer de 8 GB o mas y Q8_0 en GPUs de 12 GB o mas. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en tarjetas de 8 GB (Q4_K_M) y 12 GB (Q8_0), segun el tamano de pesos declarado.
- Opciones de despliegue: Ollama (`ollama run --think=false`), llama.cpp (probado con build b13269), LM Studio (incluye instrucciones para Apple Silicon) y Unsloth Studio.
- Latencia y throughput estimados: en Apple M4 con Q4 y llama.cpp, la reescritura de seis textos cortos tardo 26,77 s en configuracion default, 17,13 s con prompt lookup y 13,22 s con DFlash Q4; en Writing Tools 6.1 sobre Ollama la mediana por llamada de preset fue de 4,0 s. No hay datos de throughput en tokens por segundo ni mediciones en GPU dedicada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas de la categoria de modelos de reescritura de 7-9B en GGUF.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byline-9b-humanizer-GGUF | 8,95B | no disponible | Reescritura y humanizacion con preservacion de hechos | Apache 2.0 | GGUF en Hugging Face (Ollama, llama.cpp, LM Studio) |
| Modelos de reescritura de la familia Qwen 3.5 9B | aproximadamente 9B | no disponible | Generacion general y escritura | segun variante | GGUF en Hugging Face |
| Modelos humanizer de 7-8B en GGUF | 7-8B | no disponible | Reescritura de estilo | variable | GGUF en Hugging Face |

No hay benchmarks comunes publicados que permitan comparar el rendimiento de byline-9b-humanizer frente a estas alternativas.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: la longitud de contexto no esta documentada, por lo que no se puede garantizar el comportamiento en textos muy largos.
- Datos de benchmarks no verificados: todas las metricas del model-index figuran con `verified: false`; son mediciones del autor sobre un conjunto propio de 20 prompts, no evaluaciones independientes.
- La prueba de fidelidad numerica del autor advierte explicitamente que la presencia de numeros no prueba que se conserven su significado ni su contexto; la perdida de una cifra ocurrio en 1 de 20 salidas en Q4_K_M y en 2 de 20 en Q8_0.
- En la prueba de Writing Tools, la configuracion default no completo ninguna llamada antes del primer timeout, lo que indica que los tiempos pueden degradarse con configuraciones no optimizadas o cargas en frio.
- Riesgo de alucinacion en reescritura: aunque el modelo esta orientado a preservar hechos, no hay evaluacion independiente de fidelidad semantica; en produccion se recomienda revision humana o comprobacion automatica de cifras y cadenas criticas.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en detalle, por lo que conviene revisar la procedencia antes de usos regulados.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no es adecuado para tareas que requieran esas capacidades.
- El tag de modelo base apunta a Qwen 3.5 9B y a un linaje cadence-9b / smaug-humanizer; la model card no detalla el proceso de ajuste ni las condiciones de entrenamiento.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Modelo base: https://huggingface.co/strangelab/byline-9b-humanizer
- Descarga directa Q4_K_M: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/resolve/main/byline-9b-Q4_K_M.gguf?download=true
- Model card (fuente de mediciones): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/8eba27b0466ef7c68688acc71e1bef2d18405d51/README.md
- Datos de Writing Tools: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/writing-tools.json
- Datos de velocidad de reescritura: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/rewrite-speed.json
