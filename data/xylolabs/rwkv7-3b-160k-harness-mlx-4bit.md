# Xylolabs/RWKV7-3B-160k-harness-MLX-4bit

## Resumen

RWKV7-3B-160k-harness-MLX-4bit es una cuantizacion en 4 bits, en formato MLX y safetensors, del modelo rwkv-org/RWKV7-3B-160k-harness (tambien descrito por sus autores como RWKV-7 2.9B Agentic), elaborada por Xylolabs para la libreria mlx-lm. El modelo base es un modelo de lenguaje de arquitectura RWKV-7 (RNN lineal hamiltoniano, sin cache KV), con 2.9B parametros, 32 capas, hidden_size de 2560, 40 cabezas y vocabulario de 65536 tokens. La version cuantizada ocupa 2.06 GB y esta pensada para inferencia local en Apple Silicon.

El modelo esta orientado a generacion de texto conversacional, razonamiento en cuatro niveles de esfuerzo (`off`, `low`, `medium`, `high`), programacion y uso de herramientas en entornos agente multi-turno (compatibilidad con los harness `pi` y `dsh` y con APIs compatibles con OpenAI). Su relevancia radica en combinar una huella de memoria constante en contexto largo (O(1) por generacion de token, sin cache KV) con cuantizacion de bajo error: segun el autor, la divergencia KL frente a los pesos BF16 es de 0.0139 sobre respuestas propias, entre un 60% y un 73% inferior al redondeo 4-bit estandar de mlx-lm, y se mantiene estable hasta 64k tokens.

La disponibilidad es limitada: 103 descargas y 0 likes en el momento de redactar esta ficha, licencia Apache 2.0 y soporte documentado solo de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN lineal, `RWKV7ForCausalLM`), sin cache KV |
| Parametros totales | 2.9B (modelo base; el repo declara tamano de 2.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160k tokens (segun nombre del modelo); estabilidad de cuantizacion verificada hasta 64k tokens |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien 6 y 8 bits |
| Idiomas soportados | ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura RWKV-7, un RNN lineal con estado recurrente en lugar de atencion con cache KV, lo que le permite un coste de memoria constante por token generado independientemente de la longitud del contexto. El modelo tiene 32 capas, hidden_size 2560, 40 cabezas de atencion y un vocabulario de 65536 tokens. Fue construido sobre `rwkv7-g1m-2.9b` y adaptado para razonamiento controlable y llamada de herramientas agente en multiples turnos.

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor si documenta que la cuantizacion 4-bit utiliza un metodo propietario de Tensorix-BFP/GPTQ (repo `XylolabsInc/tensix-bfp-gptq`) en lugar del redondeo estandar de mlx-lm, con resultados de KL divergencia de 0.0139 (respuestas propias), 0.0257 (WikiText-2) y 0.0237 (held-out) frente a 0.052 del redondeo 4-bit estandar. La remota de codigo usada es el tokenizador de rwkv-org (`hf_rwkv_tokenizer.py`) y la plantilla de chat (`chat_template.jinja`) implementa un modo de razonamiento con etiquetas think configurable mediante `reasoning_effort`.

## Capacidades

- Generacion de texto conversacional con soporte de modo de razonamiento en cuatro niveles (`off`, `low`, `medium`, `high`).
- Razonamiento aritmetico y matematico (GSM8K, MATH-500).
- Generacion de codigo de un solo paso (HumanEval).
- Llamada de funciones estaticas (BFCL-13).
- Uso de herramientas agente en multiples turnos, compatible con harness `pi`, `dsh` y APIs compatibles con OpenAI (mensajes `tool_call`/`tool_response` y fusion automatica de mensajes `user` consecutivos).
- Preservacion del historial de razonamiento entre turnos en conversaciones agente.
- Soporte bilingue ingles-chino.
- Contexto de hasta 160k tokens con memoria constante por token.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno y puede fusionar mensajes de usuario consecutivos de forma automatica, con soporte bilingue en ingles y chino y una ventana de 160k tokens en la que no se degrada la cuantizacion hasta 64k.
- Agentes de programacion sobre repositorios: el modelo alcanza una tasa de aprobacion del 84.77% (`avg@32`) en los harness `pi` y `dsh` sobre tareas de lectura de errores, escritura de tests y edicion de codigo, por lo que puede integrarse en ciclos de correccion automatica de codigo en ci.
- Asistentes con llamada de herramientas estructurada: la interfaz `tool_call`/`tool_response` de la plantilla de chat permite construir pipelines de function calling para consultas a bases de datos, APIs internas y automatizacion de tareas.
- Tutoria matematica o resolucion de problemas paso a paso: los benchmarks GSM8K (78.06%) y MATH-500 (63.20%) con `reasoning_effort` en `medium` lo hacen apto como asistente educativo donde se requiera operar localmente sin coste por token.
- Inferencia local en Mac con Apple Silicon: con 2.06 GB de pesos en 4 bits y soporte nativo de mlx-lm, puede desplegarse en portatiles para prototipado rapido, privacidad de datos y entornos sin GPU dedicada.
- Procesado de documentos largos y extraccion de informacion estructurada: gracias al coste constante de memoria en contexto largo, puede analizar informes extensos o expedientes con flujos multi-turno donde el contexto supere los 32k o 64k tokens.
- Sistemas de razonamiento con presupuesto de computo: `reasoning_effort` permite desactivar o reducir el razonamiento en peticiones sencillas (latencia baja) y activar el nivel `high` o `medium` en tareas complejas, sin cambiar de modelo.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la cuantizacion aislada frente a los pesos BF16, no a benchmarks de tareas.

| Medida vs BF16 | 8-bit (3.25 GB) | 6-bit (2.72 GB) | 4-bit (2.06 GB) |
|---|---|---|---|
| KL divergencia, respuestas propias | 0.0001 | 0.0008 | 0.0139 |
| KL divergencia, WikiText-2 | 0.0002 | 0.0013 | 0.0257 |
| KL divergencia, held-out | 0.0003 | 0.0013 | 0.0237 |
| Concordancia top-1 con BF16 | 99.3% | 98.4% | 93.6% |

Benchmarks del modelo base (configuracion `temperature=0.8, top_p=0.95`; estaticos con `avg@3`, agentes con `avg@32`):

| Benchmark | `reasoning_effort=low` | `reasoning_effort=medium` |
|---|---|---|
| GSM8K | 76.27% ± 0.72% | 78.06% ± 1.07% |
| MATH-500 | 62.20% ± 1.31% | 63.20% ± 1.11% |
| HumanEval (pass@1) | 55.89% ± 2.54% | 64.02% ± 0.61% |
| BFCL-13 (estatico) | 70.92% ± 0.50% | 69.72% ± 0.80% |
| BFCL Agentic (memoria) | 20.43% | no disponible |
| BFCL Multi-Turn | 6.75% | no disponible |
| Integrado `pi + dsh` (`avg@32`) | 84.77% (217/256) | 84.38% (216/256) |
| `pi` (4 tareas) | 91.41% | 91.41% |
| `dsh` (4 tareas) | 78.12% | 77.34% |

Desglose por tarea (harness `pi` \+ `dsh`, `avg@32`): `t1_read_bug` 100% y 96.9%; `t2_write_test` 84.4% y 56.2%; `t3_edit_fix` 81.2% y 59.4%; `t4_no_tool` 100% en `pi` y 96.9-100% en `dsh`. BFCL stateful desglosado: `memory_kv` 14.84%, `memory_vector` 17.42%, `memory_rec_sum` 29.03%; `base` 9.00%, `miss_func` 4.50% (el texto de la model card se corta en `miss_pa`).

## Requisitos de hardware

- VRAM (o memoria unificada) aproximada: 2.06 GB de pesos en 4 bits mas el estado recurrente y overhesd de runtime; en modelos RWKV no hay cache KV, por lo que el consumo no crece con la longitud de contexto.
- Alternativas de cuantizacion del mismo autor: 2.72 GB (6 bits) y 3.25 GB (8 bits), con mejor concordancia top-1 frente a BF16.
- Inferencia local en Apple Silicon: es el caso de uso principal, con `mlx-lm` como runtime (`mlx_lm.generate --model ... --trust-remote-code`). Cabe en cualquier Mac con al menos 8 GB de memoria unificada, incluidos portatiles base.
- GPU dedicada: los pesos deben cargarse con `--trust-remote-code` y la remota de codigo de rwkv-org; no se documenta rendimiento en A100, H100 o RTX 4090. Las cifras KL del autor se midieron en una H200.
- Opciones de despliegue: mlx-lm (soportado); vLLM, llama.cpp, Ollama o TGI: no disponible formatos compatibles para estos runtimes en la informacion proporcionada.
- Latencia y throughput estimados: no disponible. El modelo base es un RNN lineal con coste O(1) por token, caracteristica que reduce el coste en contexto largo frente a transformadores con atencion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-3B-160k-harness-MLX-4bit (esta ficha) | 2.9B | 160k | GSM8K 78.06%; HumanEval 64.02% | Apache 2.0 | Hugging Face, mlx-lm |
| rwkv-org/RWKV7-3B-160k-harness (base BF16) | 2.9B | 160k | Mismos resultados de evaluacion; ~5.5 GiB | Apache 2.0 | Hugging Face |
| Xylolabs/RWKV7-3B-160k-harness-MLX-8bit | 2.9B | 160k | KL 0.0001 vs BF16; 99.3% top-1 | Apache 2.0 | Hugging Face |
| Xylolabs/RWKV7-3B-160k-harness-MLX-6bit | 2.9B | 160k | KL 0.0008 vs BF16; 98.4% top-1 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otra familia (transformers de 3B o agentes 7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a ingles y chino; no hay datos de rendimiento fuera de esos dos idiomas.
- Riesgo de alucinacion inherente a modelos de 2.9B sin datos publicados de evaluacion de factualidad.
- La cuantizacion 4 bits introduce perdida apreciable: la concordancia top-1 con BF16 desciende al 93.6% frente al 99.3% de la version 8-bit, y la KL es dos ordenes de magnitud mayor. En aplicaciones sensibles a la precision conviene usar 6 o 8 bits.
- Los resultados de evaluacion son resultados del modelo base; no se ha verificado el comportamiento de los kernels MLX sobre esos benchmarks en Mac, y la KL se midio en H200 con mlx-lm.
- La carga requiere `--trust-remote-code` para usar el tokenizador remoto de rwkv-org (`hf_rwkv_tokenizer.py`): es codigo de terceros que ejecuta en local y debe auditarse antes de desplegar en produccion.
- El rendimiento en tareas stateful de BFCL es bajo (BFCL Multi-Turn 6.75%, BFCL Agentic 20.43%); para agentes con memoria persistente o muchos turnos no se recomienda su uso sin mecanismos externos.
- La model card original aparece truncada en la seccion BFCL stateful (`miss_pa`), por lo que faltan datos de esa evaluacion.
- Adopcion muy baja (103 descargas, 0 likes) y publicacion reciente (24 de diciembre de 2026): no hay validacion independiente de las cifras del autor.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin garantia; comprobar el cumplimiento de la licencia de rwkv-org en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Versiones alternativas: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit y https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Guia del Model Zoo del autor: https://modelzoo.xylolabs.com/m/rwkv7-3b-160k-harness-mlx-4bit/
- Runtime MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: BENCHMARKS.md (en la raiz del repositorio Hugging Face)
- Licencia: LICENSE (en la raiz del repositorio Hugging Face)
