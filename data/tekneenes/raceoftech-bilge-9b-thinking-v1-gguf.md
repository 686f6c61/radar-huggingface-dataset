# tekneenes/RaceOfTech-Bilge-9B-Thinking-v1-GGUF

## Resumen
RaceOfTech-Bilge-9B-Thinking-v1-GGUF es la version cuantizada en formato GGUF del modelo de razonamiento RaceOfTech-Bilge-9B-Thinking-v1, desarrollado por el usuario tekneenes en el marco del proyecto Bilge (iniciativa turca vinculada a bilge.gov.tr). El modelo esta orientado a tareas de razonamiento y generacion de texto en turco e ingles, con un modo de razonamiento explicito mediante etiquetas think antes de emitir la respuesta final.

Con 9.031.693.312 parametros en pesos completos (aproximadamente 9B), el modelo se distribuye en cuantizaciones Q5_K_M y Q8_0 con las capas de embedding y salida preservadas en Q8_0 para mantener calidad en turco. El repositorio ocupa 16,4 GB e incluye un Modelfile listo para Ollama. Es relevante porque ofrece una alternativa open source especializada en turco con modo razonamiento, pensada para ejecucion local en llama.cpp, Ollama y LM Studio.

La informacion disponible no detalla la arquitectura interna ni la longitud de contexto, por lo que esos datos figuran como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q5_K_M y Q8_0 (embedding y salida en Q8_0) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiqueta other) |
| Formato de pesos | GGUF (con archivo Modelfile para Ollama) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible: no se especifica si es un transformer denso, MoE u otra variante. Los metadatos del Hub indican 9.031.693.312 parametros en pesos completos, coherente con un modelo de aproximadamente 9B.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card si menciona que el modelo emplea un modo de razonamiento con etiquetas think: genera trazas de pensamiento antes de la respuesta final, con una tasa del 89,3% de cierre correcto de esas etiquetas en GSM8K-TR segun los datos del autor. La version GGUF conserva las capas token_embedding y output en Q8_0 para preservar la calidad del turco.

## Capacidades
- Generacion de texto conversacional en turco e ingles.
- Razonamiento con modo explicito de pensamiento (etiquetas think) previo a la respuesta.
- Resolucion de problemas matematicos y de razonamiento de sentido comun (evaluado en GSM8K-TR, ARC-Challenge-TR, PIQA-TR y Hellaswag-TR).
- Ejecucion local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso
- Razonamiento matematico en turco: el modelo puede resolver problemas de aritmetica de varios pasos mostrando su cadena de pensamiento antes de la respuesta, con un rendimiento reportado del 73,54% en GSM8K-TR.
- Asistente conversacional local en turco: se puede desplegar con Ollama usando el Modelfile incluido para atencion al cliente o asistencia en el puesto de trabajo sin enviar datos a la nube.
- Educacion y tutoria: el modo de razonamiento con etiquetas think permite mostrar el proceso de resolucion a estudiantes, util para explicar problemas paso a paso.
- Generacion de texto en entornos sin conexion: las cuantizaciones Q5_K_M y Q8_0 permiten ejecutar el modelo en portatiles con GPU de consumo o solo CPU mediante llama.cpp.
- Procesamiento de documentos y preguntas de sentido comun en turco: los resultados en PIQA-TR (73,12%) y ARC-Challenge-TR (74,57%) lo hacen adecuado para tareas de comprension y respuesta sobre conocimiento general.
- Evaluacion comparativa de modelos turcos: el conjunto de resultados BILGEM-AI publicado por el autor sirve como referencia para benchmarking de modelos de 9B en turco.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card (BILGEM-AI, BF16, 5.883 preguntas):

| Test (BILGEM-AI) | Preguntas | Thinking-v1 (ON) | Bilge-9B-base |
|---|---:|---:|---:|
| ARC-Challenge-TR | 1.172 | 74,57% | 54,35% |
| GSM8K-TR | 1.319 | 73,54% (cierre de etiqueta think: 89,3%) | 51,48% |
| PIQA-TR | 1.838 | 73,12% | 72,91% |
| Hellaswag-TR | 1.554 | 56,44% | 58,40% |
| Media macro | 5.883 | 69,42% | 59,29% |

Nota: estos datos corresponden a la version BF16 del modelo base; no se han publicado resultados especificos para las cuantizaciones GGUF.

## Requisitos de hardware
- VRAM estimada: para el archivo Q5_K_M, aproximadamente 6-7 GB en inferencia; para Q8_0, aproximadamente 9-10 GB (estimaciones a partir del tamano del modelo; el autor no publica cifras).
- GPU recomendadas: RTX 3090, RTX 4090, A10G, A100 o H100; tambien funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q5_K_M (por ejemplo RTX 4060 Ti 16 GB, RTX 3070 con offloading parcial) y en tarjetas con 12 GB o mas para Q8_0.
- Opciones de despliegue: Ollama (con el Modelfile incluido, ajustes repeat_penalty 1.0, temperature 0.6, num_predict 2048), llama.cpp, LM Studio. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda max_tokens >= 2048 para el modo razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma principal | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Thinking-v1-GGUF | 9B | Turco / Ingles | BILGEM-AI media macro 69,42% | bilge-community-1.0 | GGUF en Hugging Face, Ollama |
| Bilge-9B-base | 9B (no disponible el detalle) | Turco / Ingles | BILGEM-AI media macro 59,29% | bilge-community-1.0 | Version base del mismo proyecto |
| Otros modelos abiertos de 9B | no disponible | Ingles principalmente | no disponible | variable | no disponible |

No se dispone de datos comparables de otros modelos turcos de 9B en la informacion proporcionada.

## Limitaciones y advertencias
- La licencia bilge-community-1.0 (etiqueta other) impone condiciones propias; revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de conocimiento fuera del dominio evaluado.
- El soporte linguistico se limita a turco e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no esta publicada; no se garantiza el manejo de contextos largos.
- En inferencia con llama.cpp o LM Studio es critico mantener repeat_penalty = 1.0 y max_tokens >= 2048; valores distintos pueden degradar el modo razonamiento.
- En Hellaswag-TR la version Thinking-v1 empeora ligeramente respecto a la base (56,44% frente a 58,40%), segun los datos del autor.
- Los benchmarks publicados son del autor y no han sido verificados de forma independiente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1-GGUF
- Modelo base: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1
- Licencia Bilge: https://bilge.gov.tr/license
- Archivo LICENSE: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1-GGUF/blob/main/LICENSE
- Banner: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1-GGUF/resolve/main/banner.jpg
