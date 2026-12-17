# nerun/PentaCoder-9B-i1-MTP-GGUF

## Resumen

PentaCoder-9B-i1-MTP-GGUF es una distribucion de archivos GGUF publicada por el usuario nerun a partir de los cuantizados imatrix de mradermacher/PentaCoder-9B-i1-GGUF, un merge basado en Qwen3.5-9B orientado a generacion de codigo y flujos agenticos. El valor anadido de este repositorio es que cada archivo incorpora un bloque MTP (Multi-Token Prediction) extraido tensor a tensor de a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, lo que permite decodificacion especulativa dentro de llama.cpp mediante `--spec-type draft-mtp` sin cargar un modelo draft separado.

Ademas, se ha sustituido la plantilla de chat embebida en los metadatos del GGUF por la version v22.5 de froggeric/Qwen-Fixed-Chat-Templates, de modo que no es necesario pasar `--chat-template-file`. El bloque MTP anade aproximadamente 0,2 GiB al archivo y comparte `token_embd` y `output` con el modelo principal, por lo que el consumo de VRAM es inferior al de cargar un draft independiente.

El repositorio ocupa 229,8 GB e incluye 14 cuantizaciones desde IQ2_XS (3,2 GiB) hasta Q6_K (7,1 GiB), junto con proyectores de vision (mmproj) heredados de Qwen3.5-9B. La licencia declarada es Apache 2.0 y el modelo acumula 28.622 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con bloque MTP anadido para decodificacion especulativa |
| Parametros totales | 9B (segun la denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (bloque MTP en Q4_K_M, Q5_K_M o Q6_K segun archivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo principal es un merge de Qwen3.5-9B cuantizado con imatrix por mradermacher, copiado tensor a tensor sin modificaciones. Sobre esa base se injerta un bloque MTP (`blk.32.*`) procedente de a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, que a su vez fue extraido del Qwen3.5-9B original. El bloque MTP no fue entrenado sobre PentaCoder-9B, sino sobre Qwen3.5-9B; segun el autor, la tasa de aceptacion en sus pruebas se situa en torno a 0,6-0,7, lo que permite acelerar la generacion pese a no ser una cabeza draft especifica del merge.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta distribucion es la integracion del bloque MTP dentro del propio GGUF, que comparte `token_embd` y `output` con el modelo principal y evita cargar un draft separado en memoria. Tambien se ha embebido la plantilla de chat corregida v22.5 de froggeric en `tokenizer.chat_template`.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas del repositorio (conversational, reasoning).
- Generacion y asistencia de codigo, con enfasis en tareas de programacion y flujos agenticos.
- Soporte de decodificacion especulativa mediante bloque MTP embebido (`--spec-type draft-mtp`).
- Capacidades de vision a traves de proyectores mmproj incluidos en el repositorio, aunque proceden de Qwen3.5-9B base y no fueron entrenados con los pesos del merge.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local: el modelo puede ejecutarse en llama.cpp con cuantizaciones de 5-6 GiB, lo que permite autocompletado, generacion de funciones y refactorizacion en estaciones de trabajo con GPU de consumo.
- Agentes de codigo en pipelines de CI/CD: la combinacion de un modelo de 9B con decodificacion especulativa MTP reduce la latencia por token, lo que resulta util en tareas de generacion repetitiva como revisiones de codigo o generacion de tests.
- Despliegue en servidores con VRAM limitada: las cuantizaciones IQ3 e IQ4 (entre 3,8 y 5,4 GiB) caben en GPUs de 8-12 GB y permiten servir el modelo con llama-server usando `-fit on` y contexto configurable.
- Prototipado de aplicaciones conversacionales con requisitos de privacidad: al ser un GGUF ejecutable en local con licencia Apache 2.0, se puede integrar en entornos sin salida a internet.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio sirve como banco de pruebas para medir tasas de aceptacion del bloque MTP en llama.cpp con `--spec-draft-n-max`.
- Analisis de imagenes en entornos con recursos moderados: los proyectores mmproj incluidos permiten procesar imagenes, aunque con la advertencia de que no fueron entrenados con los pesos del merge y la precision puede ser inferior.
- Generacion de codigo en entornos educativos o de investigacion: el tamano de 9B y la licencia permisiva facilitan su uso en aulas y laboratorios con hardware modesto.

## Benchmarks y rendimiento

El autor publica resultados en el benchmark 3L2Mark (https://nerun.github.io/3L2Mark/leaderboard.html). Los datos disponibles en la model card son:

| Metrica | PentaCoder-9B | Qwopus3.5-9B-v3 | Notas |
|---|---|---|---|
| Posicion en 3L2Mark | 2.o mejor Qwen 3.5 9B | 3.o | Diferencia de 3,7 puntos, dentro del margen de error (4 puntos) |
| Tokens medios por respuesta | ~15% menos que Qwopus | Referencia | Mayor velocidad de respuesta |
| Tokens medios sin bucle ni exceso de contexto | 4054 | 8120 | PentaCoder usa un 50% menos |
| Puntuacion sin bucle ni exceso de contexto | 56,3 | 48,9 | Diferencia de 7,4 puntos |
| Tendencia a bucles | 2,54x mas que Qwopus | Referencia | - |
| Tendencia a sobrepensar | 3x menos que Qwopus | Referencia | - |
| Tasa de aceptacion MTP | ~0,6-0,7 | no disponible | Pruebas del autor |

El autor indica que NVIDIA Nemotron 3.5 Bolt es el modelo mas fuerte en la categoria de 8-9B para tareas de codigo. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,2 y 7,1 GiB segun cuantizacion (el bloque MTP anade unos 0,2 GiB). Los proyectores mmproj requieren VRAM adicional no cuantificada en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita. Por tamano de pesos, las cuantizaciones IQ3 e IQ4 caben en GPUs de 8-12 GB; las cuantizaciones Q5 y Q6 requieren 8-10 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones IQ3/IQ4; las cuantizaciones Q5_K_M y Q6_K requieren al menos 8-10 GB.
- Opciones de despliegue: llama.cpp con soporte de MTP draft (`llama-server` con `--spec-type draft-mtp`). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Parametros de ejecucion sugeridos por el autor: `-ngl auto -c 0 -fit on -fitc 32768 -fa on -np 1 -ctk q8_0 -ctv q8_0 --temp 0.6 --top-k 20 --min-p 0.0 --spec-type draft-mtp --spec-draft-n-max 2`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 3L2Mark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PentaCoder-9B-i1-MTP-GGUF | 9B | no disponible | 2.o en Qwen 3.5 9B; 56,3 sin bucles | Apache 2.0 | Hugging Face (GGUF) |
| Qwopus3.5-9B-v3 | 9B | no disponible | 3.o; 48,9 sin bucles | no disponible | no disponible |
| NVIDIA Nemotron 3.5 Bolt E4B | 4B (activos, segun nombre) | no disponible | Mejor coder de la categoria segun el autor | no disponible | Hugging Face (unsloth, GGUF) |
| Qwen3.5-9B-Unloop | 9B | no disponible | "GOAT" segun el autor | no disponible | Hugging Face (GGUF) |

## Limitaciones y advertencias

- El bloque MTP fue entrenado sobre Qwen3.5-9B, no sobre PentaCoder-9B; la tasa de aceptacion (~0,6-0,7) es inferior a la de una cabeza draft especifica y puede variar segun la tarea.
- Los proyectores de vision (mmproj) proceden de Qwen3.5-9B base y no fueron entrenados con los pesos del merge, por lo que las descripciones de imagenes pueden ser menos precisas.
- El modelo tiende a entrar en bucles 2,54 veces mas que Qwopus3.5-9B-v3, aunque es 3 veces menos propenso a sobrepensar.
- No se dispone de informacion sobre sesgos, idiomas soportados ni contexto maximo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los modelos base (Qwen3.5-9B y los merges intermedios) antes de redistribuir.
- Requiere una compilacion de llama.cpp con soporte de MTP draft; versiones sin `--spec-type draft-mtp` no podran aprovechar el bloque embebido.
- El repositorio ocupa 229,8 GB, lo que puede ser un problema de almacenamiento si se descargan todas las cuantizaciones.
- Algunas cuantizaciones fueron eliminadas por degradacion excesiva o por ser superadas por cuantizaciones mas pequenas (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL, Q4_1).
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/PentaCoder-9B-i1-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/mradermacher/PentaCoder-9B-i1-GGUF
- Fuente del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Plantillas de chat: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Proyectores de vision: https://huggingface.co/mradermacher/Qwen3.5-9B-GGUF
- NVIDIA Nemotron 3.5 Bolt (referencia): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Leaderboard 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- Informe KL-divergence (wiki, 160 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe KL-divergence (arc, mmlu, wiki, 64 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
