# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable es una compilacion cuantizada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen. La version que nos ocupa la publica el usuario shinmegamiboson mediante su herramienta LookAtMyQuant v4, un compilador de cuantizacion que reduce los pesos del transformer desde 69,06 GB hasta 18,57 GB en memoria de GPU, manteniendo intacta en BF16 de 16 bits la tabla n-gram de hechos de 40,96 GB y el embedding de entrada de 1,02 GB.

El objetivo del proyecto es preservar la recall factual de cola larga del modelo original mientras se reduce drasticamente el consumo de VRAM. Segun la model card, mantener la tabla de hechos sin tocar reduce la KL factual en un 27,1 % respecto a la variante Compact, y el modelo alcanza un 42,50 % en PopQA completo, muy cerca del 41,50 % del BF16 original.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 35B parametros totales (A3B, es decir, unos 3B activos por token) en una sola GPU de 24 GB o en Apple Silicon con MLX, con una penalizacion de calidad medible pero contenida en tareas de razonamiento largo y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 4 bits homogeneo en expertos + 8 bits en proyecciones densas; tablas n-gram y embedding en BF16 16 bits sin tocar |
| Idiomas soportados | en (segun model card) |
| Licencia | no disponible |
| Formato de pesos | Trellis (libreria `trellis`), runtime propio LookAtMyQuant; no safetensors ni GGUF estandar |
| Tamano en disco | 60,57 GB total (18,57 GB pesos transformer + 40,96 GB tabla n-gram BF16 compartida + 1,02 GB embedding) |
| Tamano en VRAM | 18,57 GB (19,48 GB pico medido en H100 con KV cache y drafter) |
| Libreria | trellis (`lookatmyquant >= 0.6.2`) |
| Backends | CUDA (NVIDIA) y MLX (Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de computo por token similar al de un modelo denso de 3B. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original y no se incluye en esta ficha.

La innovacion principal de esta version es el compilador LookAtMyQuant v4, que aplica cuantizacion trellis homogenea de 4 bits a los expertos y 8 bits a las proyecciones densas, manteniendo las dos tablas dispersas (embedding de entrada de 1,02 GB y tabla n-gram de capa 1 de 40,96 GB) en BF16 de 16 bits sin modificar. La tabla n-gram se comparte entre todas las variantes `-FullTable` y se descarga y cachea una sola vez, sin consumir VRAM adicional. El sistema incluye soporte de decodificacion especulativa mediante un drafter separado que preserva la paridad exacta de tokens en modo greedy (1,15 tokens por paso de verificacion).

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con modo de razonamiento extendido (`thinking=True` en la API MLX, `max_tokens` hasta 128.000 en las evaluaciones).
- Razonamiento matematico de competicion: 93,00 % en AIME 2025 (avg@10) en esta variante.
- Razonamiento cientifico de nivel graduado: 87,88 % en GPQA Diamond (pass@1).
- Generacion de codigo: 70,29 % en LiveCodeBench v6 (pass@1).
- Recall factual de cola larga gracias a la tabla n-gram intacta en BF16: 42,50 % en PopQA completo, 26,67 % en entidades raras.
- Soporte de chat template mediante `tok.apply_chat_template`.
- Streaming de tokens tanto en CUDA como en MLX.
- Capacidades multilingues: la model card solo declara ingles (`en`); no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido en entornos con VRAM limitada: con 18,57 GB de pesos, el modelo cabe en una RTX 4090 o en un Mac con memoria unificada de 24 GB o mas, y mantiene un 93 % en AIME 2025, lo que lo hace util para tutoria matematica o verificacion de demostraciones sin necesidad de un clúster multi-GPU.
- Generacion de codigo en pipelines de desarrollo: el 70,29 % en LiveCodeBench v6 permite integrarlo como asistente de autocompletado o revision de parches en flujos de CI/CD, siempre que se acepte la penalizacion de aproximadamente 1,5 puntos frente al BF16 original.
- Respuesta a preguntas factuales de cola larga: la tabla n-gram BF16 intacta mantiene el 42,50 % en PopQA, adecuado para asistentes de documentacion tecnica o bases de conocimiento donde las entidades raras importan.
- Despliegue en Apple Silicon: el backend MLX permite ejecutar el modelo en Mac Studio o MacBook Pro con memoria unificada suficiente, util para prototipado local y experimentacion sin GPU NVIDIA.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar esta variante frente a la Compact y al BF16 para medir el impacto de preservar tablas n-gram en 16 bits sobre la calidad factual.
- Servicio de inferencia single-stream de baja latencia: los 68,2 tokens/s medidos en H100 con decodificacion especulativa lo hacen viable para APIs conversacionales con un solo flujo por GPU.
- Investigacion en razonamiento largo: con contexto de hasta 128.000 tokens en las evaluaciones, sirve para tareas de analisis de documentos extensos o generacion de razonamientos encadenados.

## Benchmarks y rendimiento

Recall factual retenida (300 items: 200 PopQA + 100 SimpleQA):

| Modelo | Tabla n-gram en disco | KL cola larga (nats/tok) | PopQA raras (90) | PopQA total (200) | SimpleQA (100) | Global (300) |
|---|---|---:|---:|---:|---:|---:|
| BF16 original | 40,96 GB BF16 | 0,0000 | 26,67 % | 41,50 % | 6,00 % | 29,67 % |
| **18,6 GB FullTable (este repo)** | 40,96 GB BF16 compartida | 0,2605 | 26,67 % | 42,50 % | 3,00 % | 29,33 % |
| 18,6 GB Compact | 6,88 GB v2 (2,66 bits/peso) | 0,3572 | 25,56 % | 42,00 % | 5,00 % | 29,67 % |

Suite de razonamiento largo (`GSQ-RCO-eval` xhigh, 1.419 completaciones por tirada, limite de 128.000 tokens):

| Modelo | VRAM (GB) | Disco total (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 original | 69,06 | 111,04 | 96,67 % | 87,37 % | 71,81 % | 85,28 % |
| **v4 18,6 GB FullTable (este repo)** | 18,57 | 60,57 | 93,00 % | 87,88 % | 70,29 % | 83,72 % |
| v4 18,6 GB Compact | 18,57 | 26,49 | 95,33 % | 86,70 % | 72,95 % | 85,00 % |
| v2 19,1 GB original | 19,03 | 26,13 | 94,67 % | 86,70 % | 71,43 % | 84,27 % |
| Unsloth Dynamic 2.0 `UD-Q3_K_XL` | 19,36 | 30,87 | 95,00 % | 88,05 % | 73,14 % | 85,40 % |

Memoria y velocidad medidas (single-stream, checkpoint subido, `lookatmyquant v0.6.2`):

| Hardware | Backend | VRAM pico (GB) | Velocidad decode algebra (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA | 19,48 | 68,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,57 GB de pesos; 19,48 GB de pico medido en H100 incluyendo KV cache, drafter de 51,9 MB y tabla n-gram compartida (que no ocupa VRAM adicional).
- GPU recomendadas: NVIDIA H100 80 GB (medida oficialmente), A100 40/80 GB, RTX 4090 24 GB (cabe con margen ajustado), RTX 3090 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB; tambien en Apple Silicon con memoria unificada de 24 GB o mas mediante MLX.
- Opciones de despliegue: runtime propio LookAtMyQuant (`lamq generate`, API Python `runtime_cuda` y `runtime_mlx`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68,2 tokens/s en H100 con decodificacion especulativa (drafter separado, 1,15 tokens por paso de verificacion).
- Almacenamiento: 60,57 GB en disco para esta variante FullTable; la tabla n-gram de 40,96 GB se comparte entre todas las variantes `-FullTable` y se cachea una sola vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Calidad (media 3 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Qwen4-35B-A3B FullTable (este)** | 35B totales / ~3B activos | no disponible | 18,57 GB | 83,72 % | no disponible | Hugging Face |
| Qwen4-35B-A3B Compact | 35B totales / ~3B activos | no disponible | 18,57 GB | 85,00 % | no disponible | Hugging Face |
| Qwen4-35B-A3B BF16 original | 35B totales / ~3B activos | no disponible | 69,06 GB | 85,28 % | no disponible | Hugging Face |
| Unsloth Dynamic 2.0 `UD-Q3_K_XL` | 35B totales / ~3B activos | no disponible | 19,36 GB | 85,40 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia no esta declarada en la model card; no se puede asumir uso comercial sin consultar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La KL factual de 0,2605 nats/token frente al BF16 original implica una degradacion medible en recall de cola larga, aunque menor que la variante Compact (0,3572).
- SimpleQA cae del 6,00 % al 3,00 % en esta variante, lo que sugiere mayor riesgo de alucinacion en preguntas factuales adversarias.
- La media de 3 tareas (83,72 %) esta por debajo del BF16 original (85,28 %) y de la Compact (85,00 %); la diferencia en LiveCodeBench (-1,27 pp) esta dentro de la varianza de muestreo segun el autor, pero AIME 2025 cae 3,67 pp.
- Requiere la libreria `lookatmyquant >= 0.6.2` y el runtime propio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks estandar.
- El formato de pesos trellis no es safetensors ni GGUF; la portabilidad a otras herramientas es nula sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-09) sin validacion independiente de la comunidad.
- La tabla n-gram de 40,96 GB debe descargarse aparte y consume 40,96 GB de disco adicionales; el total en disco es de 60,57 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable
- Variante Compact (26,49 GB): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio de LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
