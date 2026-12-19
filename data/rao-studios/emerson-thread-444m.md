# rao-studios/emerson-thread-444m

## Resumen

Emerson Thread 444m es un modelo de especialización literaria del proyecto Braid, desarrollado por rao-studios, que se entrena sobre la prosa de Ralph Waldo Emerson (124 obras: *Nature*, *Self-Reliance*, discursos, cartas y conferencias). No es un modelo autónomo: funciona como un "Thread" que se acopla a un modelo base denominado commons, `rao-studios/braid-commons-mamba3-444m`, un Mamba-3 de 444 millones de parámetros entrenado en inglés.

La arquitectura es una SSM Mamba-3 de 24 bloques: el Thread aporta los bloques 0 a 11 (0,63 GB) entrenados sobre el corpus de Emerson, mientras que los bloques 12 a 23, el embedding y la normalización final pertenecen al commons y se comparten sin copiarse. Además, el Thread incluye un índice de los 980.122 tokens del corpus, indexados por el residual tras el bloque 12, que permite citar cada token generado a su pasaje de origen (documento, parte y offset).

Su relevancia actual es metodológica: propone un esquema de "trenzado" (braiding) con trazabilidad de procedencia y reparto de "royalties" entre el commons y el Thread por token generado, orientado a escritura literaria y generación de texto continuada, no a chat ni a instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 (state-space model, SSM); Thread con bloques 0-11 propios sobre commons de 24 bloques |
| Parametros totales | 444M (commons); el Thread aporta 0,63 GB de bloques propios |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, bin, json, jsonl (repo de 4,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Braid: un commons Mamba-3 de 444M y 24 bloques que "sabe inglés", y un Thread que sustituye los bloques 0 a 11 por versiones entrenadas sobre el corpus de Emerson, conservando los bloques 12 a 23, el embedding y la normalización final del commons. El Thread se entrenó en el corte 12 del pack `31a82ec98d94` y solo carga detrás de ese commons; `thread.json` lo declara. Braid verifica hashes SHA-256 del pack, la costura en el corte 12, el vocabulario y el tokenizador al cargar.

El corpus son 124 obras de Emerson, con 980.122 tokens indexados por el residual tras el bloque 12. En inferencia, cada token se lee de ambas "hebras": se registra la cuota de cada una (suman 1), quién lideró el token y su cita; las "royalties" de un pasaje son la cuota de cada hebra sobre lo escrito. El tokenizador es el de Meta Llama 3.1 (no incluido en el repo; viene con el commons). No se documentan datos de RLHF, DPO ni número de tokens de entrenamiento del commons.

## Capacidades

- Generación de texto continuada (autocompletado de prosa) a partir de un prefijo, en el registro de Emerson cuando la página "se inclina" hacia él.
- Trazabilidad de procedencia: cada token generado puede citarse a un documento, parte y offset del corpus (6.190 de 8.144 tokens citados en la evaluación sobre prosa propia).
- Mezcla de recuperación con peso λ configurable (evaluado a λ 0,5).
- Registro de sesión verificable con cuotas por hebra y liderazgo por token.
- No es un modelo de chat ni está ajustado a instrucciones.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Autocompletado literario en editor: el modelo escribe a continuación del texto antes del cursor (16 tokens en la evaluación, greedy), útil para asistencia de escritura en prosa ensayística con estilo decimonónico.
- Estudio de estilo y autoría: gracias al índice de 980.122 tokens y a las citas por token, permite analizar qué pasajes del corpus influyen en cada continuación.
- Investigación en atribución y procedencia: el esquema de cuotas por hebra y citas verificables sirve para experimentos de trazabilidad en generación de texto.
- Evaluación de especialización frente a un modelo general: comparar el commons solo (3,58 nats/token en prosa de Emerson) con el braid (1,14 nats/token) cuantifica la ganancia de especialización.
- Docencia y análisis de textos: generar continuaciones de pasajes de Emerson con cita al origen para discutir estilo, sintaxis y vocabulario.
- Prototipado de arquitecturas SSM acopladas: el formato Thread/commons (bloques propios + índice) es reutilizable para otros corpus y modelos base.
- No es adecuado para atención al cliente, generación de código, matemáticas ni diálogo multi-turno.

## Benchmarks y rendimiento

Evaluación "ghost-probe" de Braid (16 tokens, greedy, λ 0,5, Apple M4 Max de 128 GB, 2026-12-09), con 533 textos cortados a final de palabra: 509 de 234 documentos de Emerson y 24 de ocho libros de contemporáneos nunca vistos (Thoreau, Fuller, Hawthorne).

| Métrica | Prosa de Emerson | Contemporáneos no vistos |
|---|---|---|
| Textos | 509 | 24 |
| Próximos 16 tokens, nats/token (menor es mejor) | 1,14 con Thread; 3,58 commons solo | 3,25 con Thread; 3,23 commons solo |
| Textos que el Thread acerca | 509 de 509 | 7 de 24 |
| Ejecuciones cuya primera palabra coincide con el texto | 411 de 509 | 10 de 24 |
| Palabras escritas presentes en los próximos tokens | 52% | 31% |
| Cuota del Thread sobre los tokens | 0,42 | 0,08 |
| Tokens citados | 6.190 de 8.144 (64% a la obra en curso) | 159 de 384 |
| Ejecución de 16 tokens, página leída de nuevo | 2,1 s mediana | 2,2 s mediana |
| Sesiones que verifican | 1.066 de 1.066 | — |

Tres de las cuatro reglas de la sonda pasan; la cuarta no se detalla en la información disponible. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.

## Requisitos de hardware

- El Thread pesa 0,63 GB en bloques propios; el repo completo ocupa 4,7 GB. La VRAM total depende del commons Mamba-3 444M más el índice (980.122 tokens indexados), cuyo tamaño no se detalla.
- Evaluado en Apple M4 Max con 128 GB de memoria unificada; 2,1-2,2 s de mediana por ejecución de 16 tokens.
- No hay datos de VRAM exacta ni de GPUs recomendadas (A100, H100, RTX 4090) en la información disponible.
- Despliegue mediante la librería `braid` (Braid.app y CLI `braid init`), no mediante vLLM, llama.cpp, Ollama ni TGI según lo documentado.
- Requiere descargar el commons en el corte 12 y verificar hashes SHA-256 (pack, costura, vocabulario, tokenizador) al cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emerson Thread 444m | 444M (commons) + 0,63 GB de bloques | no disponible | 1,14 nats/token en prosa de Emerson (frente a 3,58 del commons) | Apache 2.0 | Hugging Face, requiere Braid y commons |
| rao-studios/emerson-thread-1.5b | 1,5B (commons) | no disponible | Misma línea de 7 tokens en el ejemplo de *Self-Reliance* | no disponible | Hugging Face |
| rao-studios/braid-commons-mamba3-444m | 444M | no disponible | 3,58 nats/token en prosa de Emerson sin Thread | no disponible | Hugging Face |

No se dispone de comparativas con modelos de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni está ajustado a instrucciones; solo continúa texto.
- Solo inglés; no hay datos de otros idiomas.
- La cita indica dónde está la coincidencia en el corpus, no es una verificación de cita textual: un token sin cita puede aun así evocar a Emerson.
- El corpus es de un autor del siglo XIX e incluye las visiones de su época; riesgo de sesgos históricos.
- Sobre textos de contemporáneos no vistos, el Thread apenas aporta (3,25 frente a 3,23 nats/token; 7 de 24 textos mejorados), por lo que no generaliza fuera de Emerson.
- Dependencia estricta del commons en el corte 12 y de hashes concretos; no carga con otro pack.
- Licencia Apache 2.0, pero el tokenizador de Llama 3.1 no está en el repo y se distribuye con el commons, con sus propios términos.
- Riesgo de alucinación no evaluado; el uso en producción queda condicionado a la verificación de sesiones.
- Longitud de contexto y cuantizaciones no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/rao-studios/emerson-thread-444m
- Commons: https://huggingface.co/rao-studios/braid-commons-mamba3-444m
- Variante 1.5b: https://huggingface.co/rao-studios/emerson-thread-1.5b
- Repositorio Braid: https://github.com/rao-studios/Braid
