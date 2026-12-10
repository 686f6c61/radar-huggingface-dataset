# rao-studios/emerson-thread-444m

## Resumen

Emerson Thread 444m es un modelo de especialización literaria del proyecto Braid, desarrollado por rao-studios. No es un modelo autónomo, sino un "Thread": un conjunto de bloques de un transformer Mamba-3 (state-space model) que se carga exclusivamente detrás del modelo base rao-studios/braid-commons-mamba3-444m. El Thread se entrena sobre el corpus completo de la prosa de Ralph Waldo Emerson (124 obras, 980.122 tokens) y aporta tanto pesos especializados como un índice de procedencia que permite citar la fuente de cada token generado.

La propuesta técnica es novedosa: el modelo combina dos "hebras" (strands) en cada paso de generación, la del commons (que aporta conocimiento general del inglés) y la del Thread (que aporta el registro de Emerson), y registra en el log de sesión qué proporción de cada token proviene de cada una, junto con la cita del pasaje del corpus que respalda la coincidencia. El objetivo no es tanto generar texto nuevo como continuar texto existente en el estilo del autor y con trazabilidad de la fuente, lo que lo hace relevante para investigación literaria, humanidades digitales y sistemas de escritura asistida con atribución.

Con 444M parámetros en el commons y bloques propios de 0,63 GB, el modelo está pensado para ejecutarse en hardware de consumo (probado en un Apple M4 Max con 128 GB). No es un modelo conversacional ni está ajustado por instrucciones: escribe a continuación del texto que se le presenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba-3 (state-space model, SSM) |
| Parámetros totales | 444M (commons); bloques propios del Thread: 0,63 GB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, json, jsonl, bin |
| Modelo base | rao-studios/braid-commons-mamba3-444m (cut 12, pack 31a82ec98d94) |
| Tokenizer | Llama 3.1 (no incluido en el repositorio; se distribuye con el commons) |
| Librería | braid |
| Tamaño del repositorio | 4,7 GB |
| Corpus de entrenamiento | 124 obras de Ralph Waldo Emerson, 980.122 tokens |

## Arquitectura y entrenamiento

El modelo se construye sobre un commons Mamba-3 de 444M parámetros. Mamba-3 es una arquitectura de espacio de estados (SSM) que sustituye la atención por recurrencia selectiva, lo que permite una inferencia con coste lineal en la longitud de la secuencia. El Thread no copia el modelo completo: aporta únicamente los bloques 0 a 11, entrenados sobre el corpus de Emerson, mientras que los bloques 12 a 23, el embedding y la normalización final pertenecen al commons y se comparten. Por eso los bloques del Thread ocupan 0,63 GB y no un modelo entero.

El entrenamiento se realizó sobre 124 obras de Emerson (desde *Nature* y *Self-Reliance* hasta discursos, cartas y conferencias), con un total de 980.122 tokens. Además de los pesos, el Thread incluye un índice que mapea cada token del corpus a la representación residual tras el bloque 12, de modo que en inferencia cada token generado se busca en ese índice y, si hay coincidencia, se devuelve la cita correspondiente (documento, parte y offset). La decodificación combina ambas hebras mediante un parámetro λ (0,5 en las pruebas publicadas) y registra la proporción de cada token atribuida a cada hebra. No se menciona RLHF ni DPO; el modelo no está ajustado por instrucciones.

## Capacidades

- Generación de texto por continuación: escribe a partir del texto previo al cursor, sin diálogo ni instrucciones.
- Especialización en el registro literario de Ralph Waldo Emerson (prosa del siglo XIX).
- Atribución de procedencia: cada token generado puede citarse a un documento, parte y offset del corpus.
- Reparto de "royalties" por token entre la hebra del commons y la del Thread, registrado en el log de sesión.
- Verificación criptográfica de la sesión: hashes SHA-256 del pack, la costura (seam), el vocabulario y el tokenizer.
- Capacidad multilingüe limitada al inglés (el commons "sabe inglés"; el Thread añade el registro de Emerson).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni de visión o audio.

## Casos de uso

- Continuación de texto literario en el estilo de Emerson: dado un fragmento de *Self-Reliance* o *Nature*, el modelo prosigue la frase con el registro del autor y cita el pasaje del corpus que respalda cada token, lo que permite estudiar la influencia estilística con trazabilidad.
- Humanidades digitales y análisis de autoría: el índice de procedencia y el reparto de royalties permiten cuantificar qué proporción de una continuación proviene del corpus del autor frente al conocimiento general del commons.
- Escritura asistida con atribución: un editor o investigador puede generar continuaciones y obtener automáticamente la referencia al pasaje original, útil para anotaciones académicas.
- Docencia de literatura del siglo XIX: generar ejemplos de prosa emersoniana con cita de la obra de origen para ilustrar estilo y temas.
- Evaluación de modelos SSM en tareas de estilo: el modelo sirve como banco de pruebas para medir cómo un corpus pequeño (980.122 tokens) especializa un commons de 444M mediante bloques parciales.
- Experimentación en sistemas de "ghost writing" (autocompletado fantasma): integrado en Braid.app, el modelo escribe tras el cursor en aplicaciones de escritura, con latencia de 2,1 s mediana para 16 tokens en un Apple M4 Max.
- Investigación sobre procedencia y derechos: el mecanismo de reparto de royalties por token puede estudiarse como propuesta de atribución económica en generación asistida.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con `Scripts/ghost-probe.py` de Braid en un Apple M4 Max con 128 GB (2026-12-09), con 16 tokens, decodificación greedy y λ 0,5:

| Métrica | Prosa de Emerson | Contemporáneos no vistos |
|---|---|---|
| Textos evaluados | 509 | 24 |
| Próximos 16 tokens, en nats por token (menor es mejor) | 1,14 con Thread; 3,58 solo commons | 3,25 con Thread; 3,23 solo commons |
| Textos que el Thread acercó | 509 de 509 | 7 de 24 |
| Ejecuciones cuya primera palabra coincide con la del texto | 411 de 509 | 10 de 24 |
| Palabras del ghost presentes en los próximos tokens | 52% | 31% |
| Proporción del Thread en los tokens del ghost | 0,42 | 0,08 |
| Tokens citados por el Thread | 6.190 de 8.144 (64% a la obra en curso) | 159 de 384 |
| Latencia mediana de una ejecución de 16 tokens | 2,1 s | 2,2 s |
| Sesiones que verifican | 1.066 de 1.066 | — |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el commons es de 444M parámetros y los bloques del Thread ocupan 0,63 GB, por lo que el conjunto completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; la medición publicada se realizó en un Apple M4 Max con 128 GB de memoria unificada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, dado el tamaño del commons y de los bloques del Thread.
- Opciones de despliegue: la librería propietaria `braid` y Braid.app; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,1 s mediana para 16 tokens en Apple M4 Max (greedy, λ 0,5). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emerson Thread 444m | 444M (commons) + 0,63 GB de bloques | no disponible | Prosa de Emerson con citas de procedencia | apache-2.0 | Hugging Face (requiere el commons) |
| rao-studios/emerson-thread-1.5b | 1.5B (commons) | no disponible | Mismo corpus de Emerson, commons mayor | no disponible | Hugging Face |
| rao-studios/braid-commons-mamba3-444m | 444M | no disponible | Modelo base generalista en inglés | no disponible | Hugging Face |

No se dispone de comparaciones con modelos de la misma categoría fuera del ecosistema Braid en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional ni está ajustado por instrucciones: solo continúa texto.
- Solo funciona cargado detrás del commons rao-studios/braid-commons-mamba3-444m en el cut 12 (pack `31a82ec98d94`); no es autónomo.
- La cita indica dónde está la coincidencia de un token en el corpus, no es una verificación de cita textual; un token sin cita puede aun así evocar a Emerson.
- El corpus es de un autor del siglo XIX y arrastra las visiones de esa época; pueden aparecer sesgos históricos.
- Riesgo de alucinación: el modelo puede generar texto que no procede del corpus y que no se cite; la atribución no garantiza fidelidad.
- Idioma limitado al inglés.
- Longitud de contexto no documentada.
- El tokenizer de Llama 3.1 no se incluye en el repositorio; depende del commons.
- La licencia apache-2.0 permite uso comercial, pero el modelo depende del commons y de la librería `braid`, cuyas condiciones no se detallan.
- En las pruebas con contemporáneos no vistos, el Thread apenas mejora al commons (3,25 frente a 3,23 nats por token) y solo acerca 7 de 24 textos, lo que indica una especialización muy ceñida al corpus de Emerson.

## Enlaces

- Hugging Face: https://huggingface.co/rao-studios/emerson-thread-444m
- Commons base: https://huggingface.co/rao-studios/braid-commons-mamba3-444m
- Thread hermano (1.5b): https://huggingface.co/rao-studios/emerson-thread-1.5b
- Repositorio Braid: https://github.com/rao-studios/Braid
