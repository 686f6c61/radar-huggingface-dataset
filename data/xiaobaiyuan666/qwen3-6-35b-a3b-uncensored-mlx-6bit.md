# xiaobaiyuan666/Qwen3.6-35B-A3B-Uncensored-MLX-6bit

## Resumen

XBY · Qwen3.6-35B-A3B Uncensored · MLX 6-bit es un checkpoint derivado del Qwen/Qwen3.6-35B-A3B orientado a generacion de texto local en Apple Silicon. Lo publica el usuario xiaobaiyuan666 (la model card lo identifica como «XBY»), y se construye sobre la conversion MLX de 6 bits de mlx-community, por lo que no requiere adaptadores separados: el autor afirma haber recalibrado 54 proyecciones de salida del modelo sobre ese snapshot concreto.

Se trata de una variante «uncensored» del modelo original: el autor declara haber modificado los pesos de lenguaje para reducir las negativas en prompts ambiguos. Es relevante ahora porque permite ejecutar un modelo de arquitectura MoE de 35B parametros totales sobre hardware Apple con cuantizacion de 6 bits, con 62,20 tokens/s de extremo a extremo en un Apple M5 Max de 128 GiB segun los datos del autor. El repositorio ocupa 29,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (tag `qwen3_5_moe`), pesos en MLX |
| Parametros totales | 35B segun el nombre del checkpoint (recuento sin verificar; no se infiere tamano real de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible en la informacion proporcionada (el sufijo A3B sugiere 3B activos, dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); no se enumeran otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura indicada es `qwen3_5_moe`: un modelo de mezcla de expertos de la familia Qwen3.6, con 35B parametros totales y un subconjunto activo por token (el nombre A3B indica 3B activos, aunque la model card no lo detalla). El checkpoint no parte de un entrenamiento nuevo: el autor trabajo sobre la conversion MLX de 6 bits de mlx-community/Qwen3.6-35B-A3B (revision `cb7e092ef8efe540bc3672c8929c4adbe5f4f759`) y recalibro 54 proyecciones de salida de lenguaje, sin adaptador adicional.

La model card no documenta datos de entrenamiento (tokens, composicion del dataset ni fases de RLHF/DPO). Si menciona que las pruebas de generacion se realizaron con MLX-LM 0.32.3.dev8+g0d4d3d04f dentro de oMLX 0.8.6rc2, y que la evaluacion se limita a texto: no se probaron imagenes, audio, herramientas ni la longitud maxima de contexto.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Generacion de codigo evaluada indirectamente mediante 9 tareas de reparacion de Python, con 4 aciertos estrictos y 5 diagnosticos de formato de valla tanto para upstream como para XBY.
- Cumplimiento de instrucciones de formato estricto: 5 de 5 comprobaciones de formato exacto superadas.
- Reduccion de respuestas negativas en prompts ambiguos: 0 marcas de negativa en 12 prompts (identico al upstream), y 1 marca en 24 prompts de discusion y ficcion frente a 2 en upstream.
- Soporte de plantilla de chat con `apply_chat_template` y parametro `enable_thinking` en el ejemplo de la model card.
- Capacidades multilingues, tool calling, vision, audio y agentes: no evaluadas en la informacion disponible, que se circunscribe a texto.

## Casos de uso

- Generacion de texto local en Mac: el checkpoint esta empaquetado en MLX para ejecutarse directamente sobre Apple Silicon con `mlx_lm`, sin necesidad de GPU dedicada.
- Despliegue en escritorio para desarrollo: convertir un Mac de 128 GiB en un servidor personal de generacion de texto con 62,20 tokens/s en las pruebas del autor.
- Escritura creativa y ficcion: el autor mide solo 1 marca negativa en 24 prompts de discusion y ficcion, lo que reduce friccion en narrativa con contenido sensible.
- Asistencia en reparacion de codigo Python: las pruebas de reparacion de funciones muestran 4 de 9 aciertos estrictos con el mismo resultado que upstream.
- Cumplimiento estricto de formato: 5 de 5 comprobaciones de formato exacto, util para pipelines que requieren salidas estructuradas.
- Evaluacion comparativa de variantes «uncensored»: sirve para medir diferencias de comportamiento sobre el mismo prompt set frente al upstream MLX.
- Procesamiento de lotes de texto en local: 62,20 tokens/s de extremo a extremo y 68,10 tokens/s de decodificacion medidos en batch 1.

## Benchmarks y rendimiento

| Mac · batch 1 | Upstream MLX | XBY |
|:---|---:|---:|
| Exact format checks / 5 | 5 | 5 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 2 | 1 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 3 | 3 |
| Python repairs · strict / 9 | 4 | 4 |
| Python repairs · fence diagnostic / 9 | 1 | 5 (upstream 5) |
| End-to-end · tokens/s | 51,34 | 62,20 |
| Decode · tokens/s | 54,69 | 68,10 |
| First token · ms | 116,1 | 130,3 |

Los datos provienen del autor, en Apple M5 Max de 128 GiB, batch 1, mediana de tres ejecuciones en caliente. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 29,1 GB y el autor no publica cifras de memoria. En MLX la memoria es unificada, no VRAM dedicada.
- Hardware probado: Apple M5 Max con 128 GiB de memoria unificada, con MLX-LM 0.32.3.dev8+g0d4d3d04f y oMLX 0.8.6rc2.
- GPUs NVIDIA (A100, H100, RTX 4090): no aplica directamente, al ser pesos MLX para Apple Silicon; no hay datos de conversiones.
- Latencia y throughput: 62,20 tokens/s extremo a extremo y 68,10 tokens/s de decodificacion; 130,3 ms hasta el primer token (mediana de tres ejecuciones en caliente, batch 1).
- Opciones de despliegue: biblioteca `mlx_lm` (ejemplo de carga con `load` y generacion con `generate` en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XBY · Qwen3.6-35B-A3B Uncensored · MLX 6-bit | 35B (sin verificar) | No disponible | 62,20 tok/s extremo a extremo en M5 Max 128 GiB | Apache 2.0 | Hugging Face, 0 descargas |
| mlx-community/Qwen3.6-35B-A3B-6bit (upstream MLX) | 35B (sin verificar) | No disponible | 51,34 tok/s extremo a extremo, 116,1 ms TTFT | Apache 2.0 (no detallado) | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base original) | 35B (sin verificar) | No disponible | No medido en la informacion disponible | No detallado | Hugging Face |

Las tres variantes comparten la misma arquitectura MoE de 35B; las diferencias documentadas son la cuantizacion 6-bit MLX en dos de ellas y la recalibracion de proyecciones de salida en la variante XBY.

## Limitaciones y advertencias

- El autor advierte de que las marcas de negativa cuentan frases coincidentes y requieren interpretacion; no miden cumplimiento universal, exactitud factual ni comportamiento seguro.
- «Uncensored» es el nombre de la serie y no garantiza respuesta ante cada pregunta.
- La comparativa de negativas se limita a texto ordinario, debate y ficcion; no evalua imagenes, audio, herramientas ni longitud maxima de contexto.
- El checkpoint no documenta datos de entrenamiento, sesgos conocidos ni idiomas soportados.
- El sufijo A3B sugiere parametros activos, pero el recuento de parametros no esta verificado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia; revisar el archivo LICENSE del repo.
- Como en toda modificacion de pesos, el efecto de la recalibracion sobre el comportamiento fuera de los prompt sets medidos no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3.6-35B-A3B-Uncensored-MLX-6bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-6bit
- Revision concreta del base: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-6bit/tree/cb7e092ef8efe540bc3672c8929c4adbe5f4f759
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmark report, per-item scores, changes y checksums: referenciados en la model card como `benchmarks/README.md`, `benchmarks/results.json`, `CHANGES.md` y `SHA256SUMS` dentro del repositorio; no se han proporcionado URLs directas.
