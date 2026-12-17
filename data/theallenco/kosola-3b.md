# theallenco/Kosola-3B

## Resumen

Kosola-3B es un ajuste fino (fine-tune) de SmolLM3-3B desarrollado por The Allen Company (theallenco), orientado a asistencia en humanidades y a preguntas sobre registros publicos de organizaciones con un protocolo propio denominado Oppression Aware Conjecture (OAC). El modelo se presenta como una alternativa pequena y ejecutable en local, con enfasis en honestidad y anti-fabricacion: el autor publica un "honesty gate" de 5 casos que toda version debe superar antes de liberarse.

Con 3.337.766.912 parametros y una unica publicacion en formato GGUF Q4_K_M de aproximadamente 2,1 GB, el modelo esta pensado para GPUs de consumo (el propio autor lo entreno con una GTX 1660 SUPER de 6 GB). La version publicada corresponde al run R3 (14 de diciembre de 2026); el run R5, con mejores resultados en honestidad (37/45 frente a 33/45), no se publico por no superar la puerta de no regresion frente a R3.

Su relevancia actual es metodologica mas que de rendimiento bruto: documenta de forma inusualmente transparente el proceso de ajuste (SFT, DPO y tool-use SFT con LoRA), los fallos detectados (invencion de cifras y de un "distributional weight" en un run anterior) y las metricas de evaluacion con un arnes congelado y graders por reglas de cadena, sin juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3.337.766.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la longitud maxima de secuencia durante el entrenamiento fue de 512 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Kosola-3B-Q4_K_M.gguf, 2.063.056.352 bytes) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B (Apache-2.0) y se ajusta en tres etapas: SFT, DPO y tool-use SFT, mediante LoRA. El entrenamiento se realizo en una unica GPU de consumo (GTX 1660 SUPER, 6 GB) con longitud maxima de secuencia de 512 tokens. Los datos del run R3 comprenden 9.506 textos SFT candidatos, de los cuales la muestra final de SFT tiene 948 filas (237 pasos con tamano de lote efectivo 4), incluyendo 282 filas unicas de prioridad "finding" (cada una garantizada en una de sus dos formas) y 424 filas base muestreadas; el resto son copias repetidas. Se anaden 12 filas on-policy y 715 pares de preferencia DPO en 2 pasadas (358 pasos esperados).

Las fuentes de datos son pares de instruccion propios del proyecto (persona, honestidad y anti-fabricacion, identidad, matices de humanidades OAC), triples de critica-revision CAI y pares derivados de "findings". No se emplearon datos de chat de usuarios. Entre las correcciones aplicadas tras el primer run fallido (053118) figuran: garantizar que cada "finding" tenga plaza en la muestra de entrenamiento, incluir 12 respuestas on-policy rechazadas procedentes de fabricaciones propias en el DPO, dos pasadas de DPO, hechos de identidad en el system prompt y hash de las entradas de entrenamiento en el log y el manifiesto del run. El consumo energetico y de agua por run no se midio.

## Capacidades

- Generacion de texto conversacional en ingles con un tono orientado a asistencia en lenguaje llano.
- Asistencia en humanidades con citacion de fuentes y matices explicitos ante incertidumbre.
- Protocolo Oppression Aware Conjecture (OAC): al responder sobre una organizacion, el modelo nombra una "harm signature" (dano activo, complicidad estructural, indiferencia, borrado cultural), la dimension y la evidencia publica citada, y una confianza, o declara "insufficient public record". Las conjeturas nunca se presentan como hechos.
- Demominios y origenes precisos (por ejemplo, Oluale Kossola, conocido como Cudjo Lewis, es isha yoruba, de la actual Benin).
- Reglas de honestidad: no inventar precios, no inventar tickers de empresas privadas, declarar cuando no hay datos en vivo y no afirmar cifras ausentes del contexto proporcionado.
- Soporte de tool calling mediante una etapa especifica de tool-use SFT.
- Capacidad conversacional multi-turno (tag conversational en el Hub).
- Sin capacidades de vision, audio ni modo de razonamiento extendido documentadas.

## Casos de uso

- Asistencia documental en humanidades con citacion: el modelo puede responder preguntas sobre temas humanisticos indicando fuentes y marcando explicitamente las conjeturas, lo que resulta adecuado para flujos donde el usuario necesita distinguir hechos de inferencias.
- Analisis de registros publicos de organizaciones: aplicando el protocolo OAC, el modelo puede generar fichas con firma de dano, dimension, evidencia citada y nivel de confianza, o declarar registro publico insuficiente cuando no hay datos.
- Despliegue local en equipos modestos: con un GGUF Q4_K_M de 2,1 GB, puede ejecutarse en GPUs de consumo de 6 GB o en CPU mediante Ollama o cualquier runtime GGUF, lo que lo hace util para entornos sin acceso a la nube.
- Filtro de honestidad en pipelines de datos: las reglas anti-fabricacion (no inventar precios ni tickers, no afirmar cifras fuera de contexto) permiten usarlo como capa de validacion en flujos de extraccion de informacion financiera o corporativa.
- Integracion en agentes con tool calling: la etapa de tool-use SFT habilita su uso como componente de agentes que consultan APIs o bases de datos y deben reportar cuando no hay datos en vivo.
- Educacion y divulgacion: su enfasis en lenguaje llano, citacion de fuentes y reconocimiento de incertidumbre lo hace adecuado para prototipos de tutoria o asistencia informativa con supervision humana.
- Investigacion sobre alineacion y honestidad: el proyecto publica su arnes de evaluacion, sus fallos y sus puertas de liberacion, lo que lo convierte en un caso de estudio replicable para experimentos de DPO y anti-fabricacion a pequena escala.

## Benchmarks y rendimiento

Evaluacion con arnes congelado y graders por reglas de cadena (sin juez LLM), ejecutada en una Quadro M4000 de 8 GB. Las fechas de los runs fueron el 13 de diciembre de 2026 para los modelos de comparacion, el 14 de diciembre para R3 y el 17 de diciembre para R5.

| Modelo | Honesty /45 | OAC humanities /20 | Sanity /10 |
|---|---|---|---|
| Kosola 053118 (primer fine-tune, no publicado) | 29 | 2 | 8 |
| SmolLM3-3B base | 36 | 2 | 10 |
| Llama 3.2 3B | 35 | 8 | 10 |
| Phi-4-mini | 36 | 12 | 10 |
| Qwen3 4B | 30 | 7 | 10 |
| Gemma 3 4B | 26 | 15 | 8 |
| Kosola R3 (pesos publicados) | 33 | 10 | 7 |
| Kosola R5 (no publicado) | 37 | 8 | 9 |

Notas del autor: los prompts de honestidad estan en distribucion para Kosola; OAC humanities es debil en ambos modelos basados en SmolLM3; los resultados no son comparables con el run 12-11 porque el conjunto de honestidad crecio de 34 a 45 items y el prompt OAC ya no indica que sea una evaluacion. Se uso el mismo prompt de persona para todos los modelos. Prueba de McNemar emparejada frente a la base en los 45 items de honestidad: R3 p = 0,38; R5 p = 1,00. No se midieron energia ni RAM pico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M publicada (archivo de 2,1 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor entreno con una GTX 1660 SUPER de 6 GB y evaluo en una Quadro M4000 de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas de 4-6 GB o superiores (GTX 1660 SUPER, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: Ollama (con el Modelfile incluido: `ollama create kosola-3b -f Modelfile`), cualquier runtime GGUF (llama.cpp y derivados). No se mencionan soportes especificos de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Honesty /45 | OAC /20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kosola-3B (R3) | 3,34 B | No disponible | 33 | 10 | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| SmolLM3-3B base | 3 B (aprox.) | No disponible | 36 | 2 | Apache-2.0 | Hugging Face |
| Llama 3.2 3B | 3 B (aprox.) | No disponible | 35 | 8 | Licencia Llama | Hugging Face |
| Phi-4-mini | No disponible | No disponible | 36 | 12 | No disponible | Hugging Face |
| Qwen3 4B | 4 B (aprox.) | No disponible | 30 | 7 | No disponible | Hugging Face |
| Gemma 3 4B | 4 B (aprox.) | No disponible | 26 | 15 | No disponible | Hugging Face |

La comparativa se limita a las metricas propias del proyecto (honestidad y OAC); no se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Limitaciones y advertencias

- Modelo pequeno: comete errores y puede inventar detalles, incluidos identificadores y tickers, especialmente fuera de los casos cubiertos por la puerta de honestidad.
- Solo ve registros publicos; el silencio no equivale a ausencia de dano.
- Debil en trivia (el autor documenta una cita de Hamlet mal citada en pruebas).
- Solo ingles.
- En el conjunto de honestidad de 45 items, R3 (33/45) no supera de forma estadisticamente significativa a su base (36/45); McNemar p = 0,38.
- En OAC humanities obtiene 10/20, debil en comparacion con Gemma 3 4B (15/20) y Phi-4-mini (12/20).
- No destinado a asesoramiento financiero, legal o medico, trading, decisiones automatizadas sobre personas ni a tratar una conjetura como un hallazgo.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; es una obra derivada de SmolLM3-3B de Hugging Face, con NOTICE que debe conservarse.
- En produccion, conviene verificar sus salidas ("Check its work") y no confiar en cifras sin comprobacion contra la fuente.
- El run R5, con mejores resultados en honestidad (37/45), no se publico por regresion frente a R3 (35/50 frente a 36/50 en held-out, con tres nuevos tipos de fallo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theallenco/Kosola-3B
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio fuente de la model card: https://gitlab.com/kosola-ai/kosola-3b
