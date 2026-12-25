# YTan2000RnD/Muse-Glimmer-1.5-30B-TQX

## Resumen

Muse-Glimmer-1.5-30B-TQX es una cuantización GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario YTan2000RnD el 25 de diciembre de 2026. El objetivo es reducir el modelo original de aproximadamente 27.910.175.488 parámetros a ficheros de entre 12,31 y 13,14 GiB para que pueda ejecutarse en tarjetas gráficas NVIDIA de 16 GB, manteniendo una fidelidad respecto al modelo original del 98,18 % y 98,69 % según la métrica declarada por el autor (100 × exp(-KL) sobre 228.112 tokens de 210 textos públicos de QuantMark).

La cuantización se apoya en el formato TQX y en el motor tqLLM (versión 3.8.0 o superior), que incorpora atención dispersa (sparse attention) para conversaciones largas. Los pesos del indexador de atención dispersa provienen de `tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer` (Apache 2.0). Se distribuye con licencia Apache 2.0, la misma que el modelo original, e incluye un borrador (drafter) Q4_0 en un repositorio distinto para decodificación especulativa.

Es relevante porque permite ejecutar un modelo de casi 28.000 millones de parámetros con ventanas declaradas de hasta 262.144 tokens en GPU de consumo o workstation (RTX 5060 Ti 16 GB, RTX 3090 24 GB), algo que con cuantizaciones convencionales de 4 bits no cabe en 16 GB. Se trata de una versión preview: el autor advierte de que los ficheros pueden sustituirse y que migrarán a la cuenta YTan2000 con tqLLM 3.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer con atención dispersa QSA integrada por el autor de la cuantización) |
| Parametros totales | 27.910.175.488 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | declarada hasta 262.144 tokens con `--context 262144` en 24 GB; 131.072 tokens en 16 GB con TQX_S; el ejemplo base usa 65.536 |
| Tipos de cuantizacion | TQX_M (4,05 bits por peso de media, 13,14 GiB) y TQX_S (3,80 bits por peso de media, 12,31 GiB); caché KV en q4_0, q8_0 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (más la política de uso del modelo original) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información publicada en la model card sobre la arquitectura del modelo base `meta-models/Muse-Glimmer-1.5-30B`: no se detallan tipo de transformer, número de capas, dimensiones ocultas, presupuesto de entrenamiento en tokens, composición del dataset ni si se aplicó RLHF o DPO. El único dato estructural disponible es el total de parámetros (27.910.175.488) y que el pipeline es `text-generation`.

La aportación técnica de esta ficha es exclusivamente la cuantización. Los ficheros TQX almacenan los pesos en 4,05 bits (TQX_M) y 3,80 bits (TQX_S) de media por parámetro, con un score de fidelidad frente al original BF16 del 98,69 % (KL 0,01315) y del 98,18 % (KL 0,01833) respectivamente, medido sobre 210 textos públicos de QuantMark (228.112 tokens, vocabulario completo) con el programa de QuantMark y ejecución propia del autor. Los textos de evaluación no se usaron para construir los ficheros. Los pesos del indexador para atención dispersa (QSA) se toman de `tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer`. El autor incluye además un borrador Q4_0 (`YTan2000/Muse-Glimmer-1.5-30B-TQ`) para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés (la model card está en inglés y el único ejemplo de prompts es en inglés).
- Generación de código: medido en el benchmark de velocidad del autor (166,8 tokens/s con TQX_M en RTX 3090).
- Matemáticas: medido en el benchmark de velocidad (188,3 tokens/s con TQX_M en RTX 3090).
- Generación de JSON estructurado: medido en el benchmark de velocidad (150,8 tokens/s con TQX_M en RTX 3090).
- Resumen y lectura de documentos largos: el autor reporta resúmenes de textos de 5.197 tokens y chats de 110.000 y 220.000 tokens.
- Conversaciones multi-turno de contexto muy largo mediante atención dispersa activada con `--qsa-from`.
- Decodificación especulativa con un drafter separado (Q4_0) para acelerar la generación.
- Soporte de tool calling, function calling, agentes, visión y audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente con historial muy largo: el modelo puede mantener conversaciones de más de 100.000 tokens activando `--qsa-from 65536` en una GPU de 16 GB con TQX_S, lo que permite arrastrar el histórico completo sin resumir ni recuperar por RAG.
- Asistente de código en IDE o pipeline: la velocidad medida en tareas de código (124,1 tokens/s con TQX_S en RTX 5060 Ti) permite completados interactivos, aunque no hay datos de exactitud en HumanEval ni similares.
- Generación de JSON para integración con APIs: la velocidad en tareas JSON (100,7-150,8 tokens/s) hace viable la producción de respuestas estructuradas en servicios backend; no consta función de gramática forzada en la documentación.
- Resumen de documentos largos: el caso reportado de resumir un texto de 5.197 tokens a 73,2-102,6 tokens/s es directamente aplicable a informes, actas o expedientes que quepan en la ventana.
- Análisis de repositorios o expedientes legales de cientos de miles de tokens: con 24 GB y `--context 262144` en TQX_M, el modelo cubre volúmenes que superan la mayoría de alternativas cuantizadas de su tamaño.
- Investigación sobre cuantización extrema: el interés técnico de comparar TQX_S (98,18 %) frente a Unsloth UD-IQ3_XXS (97,10 %) o ISTA GSQ-RCO IQ3_S (93,78 %) hace de este repositorio un caso de estudio reproducible con QuantMark.
- Despliegue local en workstation de 16 GB: como alternativa a modelos de 7B-14B en una RTX 5060 Ti, ofrece casi 28.000 millones de parámetros con penalización medida de fidelidad del 1,82 % respecto al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo publica fidelidad de cuantización y velocidades.

Fidelidad de cuantización frente al original BF16 (100 × exp(-KL), 228.112 tokens de 210 textos QuantMark, ejecución propia del autor, no entradas del tablero QuantMark):

| Fichero | Tamaño del modelo | Bits por peso | Score | KL |
|---|---:|---:|---:|---:|
| TQX_M | 13,14 GiB | 4,05 | 98,69 % | 0,01315 |
| TQX_S | 12,31 GiB | 3,80 | 98,18 % | 0,01833 |
| Unsloth UD-IQ3_XXS | 12,22 GiB | no disponible | 97,10 % | no disponible |
| ISTA GSQ-RCO IQ3_S | 12,52 GiB | no disponible | 93,78 % | no disponible |

Velocidad con un usuario, decodificación greedy y drafter Q4_0, en tokens por segundo (una instrucción por columna; el autor advierte de que diferencias pequeñas son ruido):

| Configuración | Código | Matemáticas | Relato | JSON | Resumen de texto de 5.197 tokens | Lectura de ese texto |
|---|---:|---:|---:|---:|---:|---:|
| TQX_M, RTX 3090 24 GB | 166,8 | 188,3 | 74,0 | 150,8 | 102,6 | 2.658 |
| TQX_M, RTX 5060 Ti 16 GB | 113,3 | 128,2 | 47,3 | 105,8 | 75,1 | 770 |
| TQX_S, RTX 5060 Ti 16 GB | 124,1 | 146,0 | 52,0 | 100,7 | 73,2 | 1.097 |

Velocidad de escritura en chats largos (media de 20 respuestas, tokens por segundo):

| Texto en el chat | Fichero y tarjeta | Memoria de chat | Normal | Atención dispersa |
|---|---|---:|---:|---:|
| 110.000 tokens | TQX_S, RTX 5060 Ti 16 GB, con drafter | Q4 | 53,6 | 61,3 |
| 110.000 tokens | TQX_M, RTX 5060 Ti 16 GB, con drafter | Q4 | 49,6 | no cabe |
| 220.000 tokens | TQX_M, RTX 5060 Ti 16 GB, sin drafter | Q4 | 21,2 | 27,3 |
| 220.000 tokens | TQX_M, RTX 3090 24 GB, con drafter | Q8 | 66,4 | 80,1 |
| 220.000 tokens | TQX_M, RTX 3090 24 GB, con drafter | BF16 | 70,1 | 74,1 |

## Requisitos de hardware

- GPU NVIDIA obligatoria: el autor indica explícitamente que estos ficheros no se ejecutan en Mac y que requieren tqLLM 3.8.0 o superior.
- Tarjeta de 16 GB: TQX_S cabe con contexto de 131.072 tokens usando caché KV q4_0 (`--context 131072 -ctk q4_0 -ctv q4_0 --qsa-from 65536 --prompt-cache on`). TQX_M con drafter y atención dispersa no cabe a 110.000 tokens en 16 GB; con 65.536 tokens de contexto base sí es la configuración del ejemplo de arranque.
- Tarjeta de 24 GB: TQX_M con contexto de 262.144 tokens y caché KV q8_0 (`--context 262144 -ctk q8_0 -ctv q8_0 --qsa-from 131072 --prompt-cache on`). También se reporta la variante con caché BF16 a 220.000 tokens.
- Tamaño en disco de los ficheros descargados: TQX_M 14,22 GB y TQX_S 13,33 GB, más el borrador Q4_0 del repositorio `YTan2000/Muse-Glimmer-1.5-30B-TQ`. El repositorio ocupa 27,6 GB en total.
- GPU probadas en la documentación: RTX 3090 de 24 GB y RTX 5060 Ti de 16 GB. No hay datos para A100, H100 ni otras.
- Opciones de despliegue: únicamente tqLLM (`tqserve --model ... -md <drafter> --context ... --port 8080`). No se documenta compatibilidad con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: lectura de un texto de 5.197 tokens a 2.658 tokens/s en RTX 3090 y 770-1.097 tokens/s en RTX 5060 Ti; generación entre 47,3 y 188,3 tokens/s según tarea y tarjeta.

## Comparativa con modelos similares

La model card solo compara con otras cuantizaciones del mismo modelo base, no con modelos alternativos. La tabla refleja esa comparación por tamaño y fidelidad; no hay datos de calidad de tarea para ninguna de ellas.

| Elemento | Base de la comparación | Tamaño | Bits/param | Fidelidad | Licencia |
|---|---|---:|---:|---:|---|
| TQX_M | Modelo original BF16 | 13,14 GiB | 4,05 | 98,69 % | Apache 2.0 |
| TQX_S | Modelo original BF16 | 12,31 GiB | 3,80 | 98,18 % | Apache 2.0 |
| Unsloth UD-IQ3_XXS | Modelo original BF16 | 12,22 GiB | no disponible | 97,10 % | no disponible |
| ISTA GSQ-RCO IQ3_S | Modelo original BF16 | 12,52 GiB | no disponible | 93,78 % | no disponible |

Modelos comparables de otros desarrolladores en el rango 20B-30B: no disponible.

## Limitaciones y advertencias

- Disponibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el autor lo marca como preview; los ficheros pueden reemplazarse y cambiar de cuenta.
- Motor propietario o específico: requiere tqLLM 3.8.0 o superior, aún no publicada de forma estable según la model card; hasta entonces hay que compilar desde la rama main del repositorio `turbo-tan/tqllm` (el script de instalación descarga la 3.7).
- Sin soporte en macOS ni en composición con llama.cpp, vLLM, TGI u Ollama.
- La atención dispersa (`--qsa-from`) es una aproximación: el texto generado puede diferir del obtenido con atención completa, y el prompt se procesa igualmente con atención normal, de modo que la aceleración solo afecta a la escritura.
- Los datos de velocidad son ejecuciones propias del autor con una única instrucción por columna y no constituyen entradas validadas del tablero QuantMark.
- No hay benchmarks de calidad: no se puede asumir que un score de fidelidad mayor implique mejor rendimiento en una tarea concreta, tal como advierte el propio autor.
- Riesgo de alucinación, sesgos e idiomas soportados: no documentados en la información disponible; la model card solo incluye ejemplos en inglés.
- La política de uso del modelo original `meta-models/Muse-Glimmer-1.5-30B` se aplica adicionalmente a la licencia Apache 2.0.
- El uso está documentado para un único usuario y una única GPU; no hay datos de concurrencia ni de despliegues multi-usuario.
- La cuantización a 3,80-4,05 bits introduce una pérdida medida del 1,31 % (TQX_M) y del 1,82 % (TQX_S) en KL frente al BF16, más un desvío adicional si se activa la atención dispersa.
- Checksums SHA-256 publicados por el autor: TQX_M 4f56ca672bd2943eabd1d8e0b0e519577e74b3287174d1e64ae381968c5be4ad; TQX_S 4431d3778f34dc46e458c8ba0c6930c7f90db83db445b63ca242c3406f1e4f0a.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/YTan2000RnD/Muse-Glimmer-1.5-30B-TQX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador (drafter) Q4_0: https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- Pesos del indexador QSA: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer
- Motor tqLLM: https://tqllm.com
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Script de instalación: https://tqllm.com/install.sh
