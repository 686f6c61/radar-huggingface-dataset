# YourHighnessLA/L0xRE-Qwen4-35B-A3B-High

## Resumen

L0xRE-Qwen4-35B-A3B-High es una cuantizacion GGUF de tipo mixto (mixed-bitrate) del modelo Qwen4-35B-A3B, publicada por el usuario YourHighnessLA dentro del ecosistema L0xRE. El modelo es un transformer MoE (Mixture of Experts) con 35B de parametros totales y 3B activos, y esta empaquetado especificamente para ejecutarse con el runtime propietario L0xRE-NEXT (v0.3.2+, recomendado v0.3.3). La release incluye el tronco cuantizado, un shard Engram en Q8_0 mapeado en host, un draft model especulativo DFlash2 en Q6_K y un proyector de vision BF16, lo que permite decodificacion especulativa y entrada multimodal.

La cuantizacion utiliza STQ PAIR1-W18 con `escha_version = 2`, con asignacion ragged de 1/8 bpw por experto. El tronco y head ocupan 15,1788 GiB de VRAM (3,56 bpw promedio en gate/up y 3,66 bpw en down), mientras que el shard Engram Q8_0 (21,76 GB) se mapea en memoria host y se comparte entre los tiers Low, Mid y High. El modelo pasa 5/5 gates de verificacion del autor, incluida paridad de perplejidad WikiText-2 (7,34348 en C++ frente a 7,35161 en PyTorch Stage-5), 36/36 ejecuciones sin bucles y encaje en 17.796 MiB de VRAM cargada con contexto de 1M en GPU de 24 GB.

Es relevante para desarrolladores que quieran ejecutar un MoE de 35B con contexto de 1M y vision en GPUs consumer (RTX 4090, 24 GB) o en configuraciones hibridas de 16 GB, gracias a la combinacion de cuantizacion agresiva por experto, cache MoE configurable y decodificacion especulativa. Su adopcion esta condicionada al uso del runtime L0xRE-NEXT, no compatible con llama.cpp, vLLM u Ollama segun la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con QSA indexer y shard Engram |
| Parametros totales | 35B (35B-A3B, segun nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1M (verificado en 24 GB all-GPU con 17.796 MiB cargados; configuracion de referencia en benchmarks: 131.072 tokens con KV `q8_0`) |
| Tipos de cuantizacion | STQ PAIR1-W18 mixed-bitrate (`escha_version = 2`, 1/8-bpw ragged por experto); tronco con 3,56 bpw medio en gate/up y 3,66 bpw en down; Engram en Q8_0; draft DFlash2 en Q6_K; vision projector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (no disponible el detalle de terminos) |
| Formato de pesos | GGUF (2 shards principales + draft + vision projector) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre el se anaden dos componentes propios del ecosistema L0xRE: un QSA indexer (indexador de attention lineal o dispersa, no detallado en la model card) y un shard Engram en Q8_0 mapeado en memoria host, compartido entre los tiers Low, Mid y High de la familia. La cuantizacion es STQ PAIR1-W18 mixed-bitrate con `escha_version = 2`, que aplica una asignacion ragged de 1/8 de bit por expertos sobre los 80 tensores MoE del tronco (1.495 tensores totales).

La release integra ademas un draft model especulativo DFlash2 en Q6_K (335 MB) para decodificacion especulativa, con `n_max = 3` en los benchmarks del autor, y un proyector de vision BF16 (903 MB) para entrada multimodal. El autor declara verificaciones reproducibles: paridad de perplejidad en WikiText-2 (diferencia absoluta de 0,00813, Top-1 del 56,75 %), 36/36 ejecuciones sin bucles anti-loop y encaje de 1M de contexto en 17.796 MiB de VRAM en una GPU de 24 GB. No se especifican en la informacion disponible los datos de entrenamiento (tokens, composicion, RLHF/DPO), el contexto original del modelo base ni innovaciones de attention mas alla del QSA indexer mencionado.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en Hugging Face).
- Razonamiento con modo "high thinking" (referenciado en los benchmarks del autor).
- Entrada multimodal de vision, via proyector BF16 `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Decodificacion especulativa con draft model DFlash2 (aceptacion reportada del 53,70 % en V4-Mid).
- Contexto largo de hasta 1M tokens en GPU de 24 GB.
- MoE con cache `--moe-cache-mib` configurable (2560/2816 MiB) para gestion de VRAM en configuraciones de 16 GB.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no indicados).

## Casos de uso

- Asistente conversacional local con contexto muy largo: el modelo soporta hasta 1M tokens de ventana (17.796 MiB en 24 GB), lo que permite mantener sesiones de chat sobre documentacion extensa o repositorios completos sin truncado, siempre que se ejecute con L0xRE-NEXT.
- Analisis multimodal de documentos y capturas: con el proyector de vision BF16 integrado, se puede usar para extraer informacion de imagenes, diagramas o capturas de pantalla junto con texto, por ejemplo en revisiones de interfaces o clasificacion de imagenes de soporte.
- Generacion de codigo asistida en escritorio: en una RTX 4090, el autor reporta 202,0 t/s con `--fanout 4` en el perfil de 16 GB hibrido, adecuado para autocompletado interactivo o revision de codigo en IDE local con contexto de 131.072 tokens.
- Despliegue en estacion de trabajo de 16 GB con descarga de expertos a host: el cache MoE configurable (2560/2816 MiB) permite ejecutar el modelo en GPUs de 16 GB con 14.610-14.896 MiB de pico, util para entornos de desarrollo sin GPU de datacenter.
- Inferencia con latencia reducida mediante decodificacion especulativa: el draft DFlash2 con `n_max=3` y aceptacion reportada del 53,70 % en V4-Mid sirve para reducir el coste por token en tareas de generacion larga, por ejemplo resumenes de documentos extensos.
- Evaluaciones comparativas de cuantizaciones: el autor publica benchmarks N/150 reproducibles sobre RTX 4090 (Club 3090), utiles para investigadores que quieran medir calidad-per-token y economia de tokens entre cuantizaciones MoE.
- Procesamiento batch local de texto con contexto de 131.072 tokens en q8_0 KV: adecuado para clasificacion, extraccion de entidades o analisis de contratos e informes sobre una unica GPU consumer.

## Benchmarks y rendimiento

Datos publicados por el autor (receipts de verificacion de la release y barrido N/150 en tiers Low y Mid; V4-High queda fuera de ese barrido segun la propia model card):

| Metrica | Resultado | Notas |
|---|---|---|
| WikiText-2 PPL (C++) | 7,34348 | Frente a 7,35161 en PyTorch Stage-5; dPPL = 0,00813 |
| WikiText-2 Top-1 | 56,75 % | Receipt de verificacion del autor |
| Anti-loop | 36/36 ejecuciones limpias | 6 prompts x 2 regimenes x 3 semillas |
| VRAM all-GPU 24 GB | 17.796 MiB | 1M de contexto cargado |
| VRAM hibrido 16 GB | 14.610 MiB (base) / 14.896 MiB (2816 MiB cache) | v0.3.3, RTX 4090 |
| Throughput 16 GB hibrido | 202,0 t/s (`--fanout 4`) | Perfil `qwen4-high-16gb` |
| Club 3090 N/150, V4-Low | 128/150 | #1 Non-CLI 99/110, -28 % tokens frente a Unsloth UD-IQ1_M, 1.150 s |
| Club 3090 N/150, V4-Mid | No aplicable al tier High | Mejor aceptacion DFlash2 (53,70 %) de los 7 brazos |

El barrido N/150 se ejecuto en una RTX 4090 con `v0.3.3` `sm_89`, perfil `high` thinking, `-c 131072` con KV `q8_0`, Engram Q8_0 compartido de 21,76 GB y DFlash2 con `n_max=3`. El modelo no incluye resultados de benchmarks en la informacion disponible para MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: 15,1788 GiB para el tronco y head en GPU; 17.796 MiB de VRAM total cargada en configuracion all-GPU de 24 GB con contexto de 1M; 14.610 MiB de pico en configuracion hibrida de 16 GB con `--moe-cache-mib 2560`.
- GPU recomendadas: RTX 4090 (24 GB) es la plataforma de referencia en los benchmarks del autor; GPU de 16 GB (perfil `qwen4-high-16gb`, v0.3.3) soportada en modo hibrido con shard Engram mapeado en host.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con contexto de 1M, y en GPUs de 16 GB con el perfil hibrido y cache MoE de 2560/2816 MiB.
- Opciones de despliegue: exclusivamente el runtime L0xRE-NEXT v0.3.2+ (recomendado v0.3.3) segun la model card; no se mencionan soporte para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 202,0 t/s con `--fanout 4` en el perfil hibrido de 16 GB; no se reportan cifras de latencia por token ni throughput para el perfil de 24 GB all-GPU.
- Memoria anfitriona: el shard Engram Q8_0 (21,76 GB) es host-mapped y se comparte entre tiers, por lo que conviene disponer de al menos 24 GB de RAM libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B-High (esta ficha) | 35B totales / 3B activos | Hasta 1M | PPL WT2 7,34348; 36/36 anti-loop; 202 t/s perfil 16 GB | other | Hugging Face + runtime L0xRE-NEXT |
| Unsloth UD-IQ1_M (Qwen4-35B-A3B) | 35B / 3B activos (supuesto) | No disponible | V4-Low le supera en 128/150 con -28 % de tokens (datos del autor) | no disponible | GGUF, ecosistema llama.cpp |
| Unsloth UD-IQ2_M (Qwen4-35B-A3B) | 35B / 3B activos (supuesto) | No disponible | V4-Low empatado con este tier segun la model card | no disponible | GGUF, ecosistema llama.cpp |

No hay en la informacion disponible resultados de benchmarks comparativos con modelos fuera de la familia Qwen4 cuantized.

## Limitaciones y advertencias

- Dependencia estricta del runtime propietario L0xRE-NEXT v0.3.2+ (recomendado v0.3.3): la cuantizacion STQ PAIR1-W18 con `escha_version = 2`, el QSA indexer y el shard Engram host-mapped no son interpretables por formatos GGUF estandar, lo que impide usarlo en llama.cpp, Ollama o vLLM.
- Licencia `other` sin detalle publicado: no se puede confirmar si se permite uso comercial ni redistribucion; hay que revisar los terminos del repositorio y del modelo base Qwen4-35B-A3B.
- Recuento de parametros no verificado por el autor (35B/3B se toma del nombre del modelo), y la model card no incluye datos de entrenamiento, idiomas soportados ni evaluaciones estandar (MMLU, HumanEval, GSM8K).
- El shard Engram requiere 21,76 GB de memoria anfitriona mapeada, lo que puede ser un cuello de botella en estaciones de trabajo con poca RAM.
- La cuantizacion agresiva (3,56 bpw medio) implica riesgo de perdida de calidad frente al modelo base; la verificación del autor se limita a WikiText-2 y a un anti-loop test, sin evaluaciones de tareas complejas.
- El barrido comparativo N/150 solo cubre los tiers Low y Mid; V4-High no esta incluido en esa comparativa, por lo que su calidad relativa frente a otras cuantizaciones no esta documentada.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; como modelo generativo de chat, son de esperar y deben mitigarse con evaluaciones propias.
- Solo se ha publicado hace pocos dias (creado 2026-12-29) con 687 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-High
- Benchmarks N/150: https://github.com/seanyourhighness/L0xRE-Runtime/blob/main/docs/BENCHMARKS-N150.md
- Releases del runtime L0xRE: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.3.3
- Repositorio L0xRE-Runtime: https://github.com/seanyourhighness/L0xRE-Runtime
