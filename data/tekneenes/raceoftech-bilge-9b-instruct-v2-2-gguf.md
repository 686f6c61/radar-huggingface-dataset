# tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF

## Resumen

RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF es la version cuantizada en formato GGUF del modelo de instrucciones tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2, un ajuste fino bilingue turco-ingles sobre la base BILGEM-AI/Bilge-9B-base desarrollada por TUBITAK BILGEM. El modelo resuelve la necesidad de un asistente conversacional de calidad en turco con buen rendimiento tambien en ingles, algo poco comun en el ecosistema open weight, donde la mayoria de modelos de 9B estan dominados por ingles y chino.

Con 9.031.693.312 parametros (aproximadamente 9B), arquitectura basada en Qwen3 (segun los tags del repositorio) y cuantizaciones calibradas con matriz de importancia bilingue (imatrix), esta version GGUF esta pensada para ejecucion local en Ollama, llama.cpp y LM Studio. La cuantizacion Q4_K_M ocupa 5,6 GB y alcanza unos 42,5 tokens por segundo en una NVIDIA L4, lo que la hace viable en GPU de consumo de 8 GB o superiores.

El modelo es relevante ahora porque combina un ajuste fino especifico para turco (dataset MarulAI/Marul-SFT-TR) con cuantizaciones cuidadas (preservacion de embeddings y cabeza de salida en Q8_0), y porque incluye guia de hardware, Modelfile listo para Ollama y una matriz de importancia publicada, facilitando su despliegue en produccion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (segun tags del repositorio; detalles de capas no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (calibradas con imatrix, con embedding y output head en Q8_0) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (heredada de BILGEM-AI/Bilge-9B-base) |
| Formato de pesos | GGUF (modelo base en BF16 disponible por separado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de instrucciones sobre BILGEM-AI/Bilge-9B-base, una base de 9B parametros de TUBITAK BILGEM. Los tags del repositorio indican que la arquitectura subyacente es Qwen3, aunque la model card no detalla numero de capas, dimension de atencion ni mecanismos especificos. El ajuste fino se realizo sobre el dataset MarulAI/Marul-SFT-TR, orientado a instrucciones y conversacion en turco, con soporte bilingue turco-ingles. No se indica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion esta en la cuantizacion: se genero una matriz de importancia bilingue (imatrix.dat, 11 MB, 252 tensores) que cubre turco e ingles, y se preservaron los embeddings de tokens y la cabeza de salida en precision Q8_0 dentro de los ficheros GGUF. Esto reduce la degradacion tipica de las cuantizaciones de 4 y 5 bits en un idioma morfologicamente rico como el turco. El repositorio incluye tambien un Modelfile para Ollama con plantilla ChatML y repeat_penalty 1.0, y una guia de parametros de muestreo (temperatura 0,6, top-p 0,9).

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento aritmetico y resolucion de problemas matematicos (el ejemplo de la model card es un problema de porcentajes encadenados en turco).
- Comprension lectora y respuesta a preguntas factuales (evaluado en ARC-Challenge, HellaSwag y Global-MMLU-TR).
- Instrucciones y seguimiento de system prompts, con recomendacion explicita de usar un system prompt conciso para evitar fabricacion de datos en preguntas trampa.
- Capacidad de razonamiento de varios pasos implicita en el ajuste de instrucciones, aunque no se documenta soporte explicito de modo thinking ni etiquetas think.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades de agente: no documentadas explicitamente.

## Casos de uso

- Atencion al cliente en turco: el modelo puede mantener conversaciones multi-turno con plantilla ChatML y un system prompt de comportamiento, aprovechando su ajuste especifico en turco para gestionar consultas de usuarios turcohablantes con calidad superior a modelos genericos de 9B.
- Generacion y resolucion de problemas matematicos basicos en turco: util para herramientas educativas o asistentes de calculo donde el enunciado llega en turco y se requiere razonamiento aritmetico paso a paso, como el ejemplo de descuentos y recargos de la model card.
- Asistente local de escritorio o chatbot personal: con Q4_K_M (5,6 GB) se ejecuta en GPU de consumo de 8 GB o en CPU con RAM suficiente via llama.cpp u Ollama, sin depender de la nube y con datos que no salen del equipo.
- Traduccion y reescritura turco-ingles en pipelines de contenido: el modelo es bilingue y puede usarse para normalizar, resumir o reformular textos entre ambos idiomas en flujos editoriales o de soporte.
- Integracion en aplicaciones con LM Studio u Ollama para prototipado rapido: el Modelfile incluido y las instrucciones de configuracion (ChatML, repeat_penalty 1.0, temperatura 0,6) permiten desplegar un endpoint local compatible con la API de Ollama en minutos.
- Evaluacion comparativa de cuantizaciones en turco: investigadores pueden usar los ficheros Q4_K_M, Q5_K_M y Q8_0 junto con imatrix.dat para medir el impacto de la cuantizacion en tareas turcas (GSM8K-TR, TQuad2), un caso de uso que el propio autor anticipa como trabajo pendiente.
- Filtrado y clasificacion de texto en turco: como modelo de instrucciones puede recibir prompts de clasificacion o extraccion de entidades en turco, aunque sin garantias de formato estricto al no documentarse tool calling.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo BF16 base (RaceOfTech-Bilge-9B-Instruct-v2.2), no a los ficheros GGUF, que solo se verificaron con pruebas de humo en llama-cli. La evaluacion usa lm-evaluation-harness en modo FULL (sin limite de tokens).

| Benchmark | RaceOfTech-Bilge-9B-Instruct-v2.2 (BF16) | AlperKTS/KTS-Bilge-9B-Sohbet |
|---|---|---|
| ARC-Challenge | 50,26% | no disponible |
| GSM8K | 58,38% | no disponible |
| HellaSwag | 68,56% | no disponible |
| Global-MMLU-TR | 51,65% | no disponible |
| Media 4 tareas | 57,21% | 56,32% |

El autor indica 4 victorias de 4 y una mejora de +0,90 puntos porcentuales frente a AlperKTS/KTS-Bilge-9B-Sohbet. Los benchmarks especificos en turco (GSM8K-TR, TQuad2) y las evaluaciones por cuantizacion GGUF estan pendientes en el momento de la publicacion. El rendimiento de inferencia declarado es de aproximadamente 42,5 tokens por segundo en una NVIDIA L4 con Q4_K_M.

## Requisitos de hardware

- VRAM/RAM recomendada segun fichero: Q4_K_M (5,6 GB) con 8 GB o mas; Q5_K_M (6,4 GB) con 8-10 GB o mas; Q8_0 (9,0 GB) con 12 GB o mas.
- GPU recomendadas: NVIDIA L4 verificada (42,5 tok/s con Q4_K_M); cualquier GPU con 8 GB o mas de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090) deberia poder ejecutar Q4_K_M y Q5_K_M; A100 y H100 son sobredimensionadas para este tamano pero validas para servir en lote.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: Ollama (comando directo o Modelfile incluido), llama.cpp (llama-cli con -ngl 99), LM Studio (plantilla ChatML, repeat_penalty 1.0, temperatura 0,6, top-p 0,9). vLLM y TGI no estan documentados para esta publicacion GGUF.
- Latencia y throughput: aproximadamente 42,5 tokens por segundo en NVIDIA L4 con Q4_K_M; no se han publicado cifras para otras GPU ni para Q5_K_M o Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF | ~9B (9.031.693.312) | no disponible | Media 57,21% en 4 tareas (BF16) | bilge-community-1.0 | GGUF en Hugging Face; BF16 en repo separado |
| AlperKTS/KTS-Bilge-9B-Sohbet | ~9B (derivado de Bilge-9B) | no disponible | Media 56,32% en las mismas 4 tareas | no disponible | Hugging Face |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | no disponible | bilge-community-1.0 | Hugging Face (modelo base) |
| Qwen3 8B/9B (familia base) | ~8-9B | no disponible en esta ficha | no disponible en esta ficha | licencia Qwen (no verificada aqui) | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de benchmarks de las alternativas fuera de KTS-Bilge-9B-Sohbet.

## Limitaciones y advertencias

- repeat_penalty debe fijarse en 1.0: valores de 1,1 o superiores degradan los sufijos turcos y la aritmetica en Bilge-9B, segun advierte el autor.
- Los benchmarks publicados corresponden al modelo BF16, no a los GGUF; las cuantizaciones solo se verificaron con pruebas de humo en llama-cli y no se han evaluado de forma independiente con lm-eval.
- Riesgo de alucinacion en preguntas trampa o sin respuesta: el autor recomienda un system prompt conciso que instruya al modelo a no fabricar hechos desconocidos, especialmente con Q4_K_M.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar ajustado sobre un dataset SFT en turco, el comportamiento fuera de turco e ingles no esta garantizado.
- Cobertura idiomatica limitada a turco e ingles; no se declaran otros idiomas.
- Restricciones de licencia: bilge-community-1.0, heredada de BILGEM-AI/Bilge-9B-base; incluye ficheros LICENSE, NOTICE y TRADEMARK.md, por lo que el uso comercial y de marca debe revisarse antes de produccion.
- Longitud de contexto no documentada en la informacion disponible; no asumir ventanas largas sin verificacion.
- No se documenta soporte de tool calling ni de modo thinking, por lo que no debe asumirse en pipelines de agentes sin pruebas previas.
- El repositorio ocupa 22,4 GB en total; descargar solo el fichero de cuantizacion necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF
- Modelo BF16 base: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Discusion con benchmarks: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2/discussions/1
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de ajuste fino: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Modelo comparado: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Licencia: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF/blob/main/LICENSE
