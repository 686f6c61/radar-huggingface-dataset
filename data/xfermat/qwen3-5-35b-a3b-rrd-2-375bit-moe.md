# xFermat/Qwen3.5-35B-A3B-rrd-2.375bit-moe

## Resumen

Qwen3.5-35B-A3B-rrd-2.375bit-moe es un paquete de cuantizacion extrema del modelo Qwen3.5-35B-A3B (arquitectura MoE de Qwen), publicado por el usuario xFermat. Su proposito es ejecutar un modelo de 35.000 millones de parametros totales en Macs con Apple Silicon de solo 8 GB de memoria unificada, mediante un formato propio de streaming de expertos denominado `.fermat-moe` y la herramienta `xfermat v2.3.0`.

El paquete es autocontenido: incluye los expertos enrutados en un fichero `experts.fermat-moe` (8,95 GiB) y los pesos no-expertos extraidos de forma bit-exacta desde `mlx-community/Qwen3.5-35B-A3B-4bit` en `model.safetensors` (1,28 GiB), con un total de 11,0 GB en disco. La cuantizacion efectiva de los expertos es de 2,375 bits por peso (32 expertos "hot" a 3 bits y 224 "cold" a 2 bits, con `group_size=128` y disposicion Fiedler R-RD).

Su relevancia radica en demostrar que un MoE de 35B puede servir inferencia en hardware de gama de entrada (M2 de 8 GB) a unos 7,5 tokens/s en decodificacion, con paridad estadistica frente a la version 4-bit en benchmarks como ARC-Challenge y PIQA, a costa de un uso intensivo de swap en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen3.5-35B-A3B; pesos no-expertos en safetensors y expertos enrutados en formato propietario `.fermat-moe` con streaming |
| Parametros totales | 35B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas con 4K y 16K de contexto y un preset de KV `ultra_1_85b` |
| Tipos de cuantizacion | Expertos a 2,375 bpw efectivos (32 hot a 3 bits + 224 cold a 2 bits, `group_size=128`); pesos no-expertos heredados de la version 4-bit de mlx-community |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (no-expertos) + `experts.fermat-moe` (expertos enrutados con streaming); libreria `mlx` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) en el que solo se activa una fraccion de los parametros por token (aproximadamente 3B de 35B). Sobre ese modelo base, xFermat aplica una cuantizacion agresiva especifica para expertos: los expertos se dividen en 32 "hot" cuantizados a 3 bits y 224 "cold" a 2 bits, con un tamano de grupo de 128 y una reordenacion Fiedler (R-RD) que busca minimizar el error de reconstruccion. El resultado son 2,375 bits por peso efectivos en los expertos, mientras que los pesos no-expertos (atencion, embeddings, capas densas) se mantienen en 4 bits tomados bit-exactamente de `mlx-community/Qwen3.5-35B-A3B-4bit`.

El mecanismo clave es el streaming de expertos desde SSD: `xfermat` carga bajo demanda los expertos necesarios en memoria Metal, con una tasa de acierto de cache de aproximadamente el 50 % en las pruebas publicadas, lo que se traduce en lecturas de disco de unos 1,12 GB/s (142,2 MB por token a 7,48 tok/s). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la documentacion proporcionada; el paquete es exclusivamente de cuantizacion y empaquetado, no de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen3.5-35B-A3B.
- Razonamiento y resolucion de tareas de conocimiento general, evaluado en ARC-Challenge y PIQA.
- Generacion de codigo y bucles de agente de programacion (la model card reporta un bucle de 4 pasos con 6,01–7,35 tok/s y sin fugas de etiquetas XML ni etiquetas think).
- Soporte de tool calling y function calling mediante API compatible con OpenAI (SSE) y con Anthropic (`tool_use` → `end_turn`), lo que permite integrarlo con clientes como Claude Code.
- Prefill de sufijos largos de salida de herramientas: 137,0 tok/s en un sufijo de 3.125 tokens con `moe_layer_major_prefill=True`.
- Cache de documentos (`--doc-cache`) para reinicios calidos: 1,185 s en un contexto de 16K (55,6 veces mas rapido).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: mencionado indirectamente al reportar ausencia de fugas en el bucle de agente.

## Casos de uso

- Ejecucion local de un MoE de 35B en Macs de 8 GB: el paquete permite servir Qwen3.5-35B-A3B en un M2 de 8 GB con `xfermat serve`, algo inviable con los pesos completos (17–20 GB). Es adecuado para desarrolladores que quieren probar modelos grandes sin GPU dedicada.
- Agente de programacion integrado en terminal: mediante la API compatible con Anthropic (`ANTHROPIC_BASE_URL`), se puede conectar Claude Code a un endpoint local y ejecutar bucles de tool calling de varios pasos, con la salvedad del rendimiento de 6–7 tok/s.
- Asistente offline sin telemetria: el paquete no incluye ficheros pickle ni telemetria, lo que lo hace apto para entornos con requisitos de privacidad donde no se permite enviar datos a la nube.
- Procesamiento de documentos largos con reinicio calido: la cache de documentos permite reanudar contextos de 16K en poco mas de un segundo, util para iterar sobre el mismo documento en tareas de analisis o resumen.
- Evaluacion comparativa de cuantizaciones: el paquete incluye resultados emparejados (McNemar) frente a 4-bit en ARC-Challenge y PIQA, lo que lo convierte en una referencia para estudiar el impacto de cuantizaciones sub-3-bit en MoE.
- Servidor local compatible con OpenAI: cualquier cliente que hable el protocolo OpenAI puede conectarse a `http://127.0.0.1:8421/v1` con clave `local`, lo que facilita prototipado rapido de aplicaciones de chat o RAG en local.
- Prefill de salidas de herramientas en pipelines de agentes: el modo `moe_layer_major_prefill` acelera la ingestion de sufijos largos (3.125 tokens a 137 tok/s), adecuado para agentes que reciben respuestas extensas de APIs.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Decodificacion 4K (`n=10`, AB/BA, cache 512 MB) | 7,48 ± 0,81 tok/s | Media 7,49, rango 6,85–8,04; pico GPU 1,876 GB; 9/10 victorias frente a cache de 896 MB (6,57 tok/s) |
| Throughput real de lectura SSD | ~1,12 GB/s | 142,2 MB/tok × 7,48 tok/s; ~50 % de acierto de cache; con 896 MB bajaba a 0,83 GB/s bajo swap |
| Reinicio calido 16K (`--doc-cache`) | 1,185 s (55,6×) | 11.273/11.277 cacheados, 97,51 MB en safetensors, 2,034 GB GPU |
| Prefill de sufijo de herramienta (3.125 tokens) | 137,0 tok/s (22,8 s) | `moe_layer_major_prefill=True`, decodificacion 6,42 tok/s, 1,989 GB GPU |
| Bucle de agente de codigo de 4 pasos | 6,01–7,35 tok/s | SSE OpenAI + Anthropic `tool_use` → `end_turn`, ≤ 2,013 GB, 0 fugas XML / think |
| ARC-Challenge (`n=200`, McNemar emparejado) | 106/200 (53,0 %) vs 107/200 (53,5 %) 4-bit | -0,5 pp, 8 victorias / 9 derrotas, p exacta = 1,0 (paridad estadistica con 4-bit) |
| PIQA (`n=200`, McNemar emparejado) | 164/200 (82,0 %) vs 167/200 (83,5 %) 4-bit | -1,5 pp, 5 victorias / 8 derrotas, p exacta = 0,581, KL 0,152, WT2 PPL 9,65 → 11,50 |

Todas las metricas de rendimiento se midieron en un Apple M2 de 8 GB con la version v2.3.0 de `xfermat`. No hay mediciones publicadas en Macs de 16 GB o superiores.

## Requisitos de hardware

- VRAM (memoria Metal) estimada: pico de 1,876 GB en decodificacion 4K con cache de 512 MB; hasta ~2,013 GB en bucles de agente y 2,034 GB en reinicio calido de 16K.
- Memoria de sistema: en un M2 de 8 GB, el swap activo de macOS crecio de 5,3 a 9,1 GB durante las ejecuciones del modelo de 35B; la cifra de 1,876 GB corresponde solo a memoria Metal.
- GPU recomendadas: Apple Silicon con 8 GB o mas (M1/M2/M3/M4). No hay datos para GPUs NVIDIA u otras plataformas; el formato `.fermat-moe` y la libreria `mlx` son especificos de Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 8 GB (con uso intensivo de swap) y con mayor holgura en equipos de 16 GB o mas, aunque estas ultimas configuraciones no se han medido.
- Opciones de despliegue: `xfermat serve` (v2.3.0) con API compatible con OpenAI en el puerto 8421; cliente Anthropic/Claude Code via `ANTHROPIC_BASE_URL`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,48 ± 0,81 tok/s en decodificacion 4K; 137,0 tok/s en prefill de 3.125 tokens; 1,185 s para reinicio calido de 16K; lectura de disco ~1,12 GB/s.
- Almacenamiento: 11,0 GB de descarga en disco (8,95 GiB de expertos + 1,28 GiB de pesos no-expertos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xFermat/Qwen3.5-35B-A3B-rrd-2.375bit-moe | 35B totales / ~3B activos (MoE) | No disponible (pruebas a 4K y 16K) | ARC-Challenge 53,0 %, PIQA 82,0 %, 7,48 tok/s en M2 8 GB | Apache-2.0 | Hugging Face, formato `.fermat-moe` + mlx |
| mlx-community/Qwen3.5-35B-A3B-4bit | 35B totales / ~3B activos (MoE) | No disponible | ARC-Challenge 53,5 %, PIQA 83,5 % (referencia de la comparativa) | No disponible en la informacion proporcionada | Hugging Face, formato mlx safetensors |
| Qwen/Qwen3.5-35B-A3B (modelo base) | 35B totales / ~3B activos (MoE) | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se han proporcionado datos de otros modelos de la misma categoria. Frente a la version 4-bit, el paquete de xFermat reduce el tamano en disco a 11,0 GB y permite ejecucion en 8 GB de RAM a cambio de una perdida de 0,5 pp en ARC-Challenge (p = 1,0, sin significancia estadistica) y 1,5 pp en PIQA (p = 0,581).

## Limitaciones y advertencias

- Uso intensivo de swap: en un M2 de 8 GB, el swap activo de macOS crecio de 5,3 a 9,1 GB durante las ejecuciones; el modelo no cabe realmente en memoria fisica y depende del SSD.
- Dependencia de la velocidad del SSD: el rendimiento de decodificacion esta ligado al throughput de lectura (~1,12 GB/s); discos mas lentos degradaran la tasa de tokens por segundo.
- Exclusividad de plataforma: el formato `.fermat-moe` y la libreria `mlx` estan orientados a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- Perdida de calidad por cuantizacion: PIQA baja 1,5 pp y la perplejidad WT2 sube de 9,65 a 11,50 frente a 4-bit; el KL es de 0,152.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion especificas para esta cuantizacion; al tratarse de una cuantizacion sub-3-bit, el riesgo puede ser mayor que en el modelo base.
- Idiomas soportados no documentados: no se especifica que idiomas cubre el modelo base ni si la cuantizacion afecta de forma desigual a idiomas distintos del ingles.
- Contexto maximo no documentado: solo se han medido contextos de 4K y 16K; no se indica la longitud maxima soportada.
- Licencia Apache-2.0: permite uso comercial, pero se hereda del modelo base Qwen3.5-35B-A3B, cuyos terminos no se detallan en la informacion proporcionada.
- Sin telemetria ni ficheros pickle: es una ventaja de seguridad, pero implica que no hay canales de diagnostico remoto.
- Modelo con muy poca traccion: 43 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de los resultados publicados.
- Los resultados de benchmarks son del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/xFermat/Qwen3.5-35B-A3B-rrd-2.375bit-moe
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Version 4-bit de referencia: https://huggingface.co/mlx-community/Qwen3.5-35B-A3B-4bit
- Libreria xfermat: no disponible como enlace directo en la informacion proporcionada (se instala con `pip install "xfermat[llm]"`)
