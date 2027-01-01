# xnapse12/qwen4-reactive-redteam

## Resumen

Qwen4 Reactive Redteam es un fine-tuning de Qwen4-35B-A3B orientado a seguridad ofensiva y explotacion web en entornos de red-team. Lo publica xnapse12 en colaboracion con el equipo de reactive.security y se distribuye como cuantizaciones GGUF de precision mixta dinamica (UD, Unsloth Dynamic) listas para llama.cpp. El modelo es el resultado de fusionar el modelo base Qwen4-35B-A3B con el adaptador LoRA `qwen4-artex-sft-v39-hermitfix-wide` (rango 32, solo atencion).

El interes practico esta en que el autor no lo plantea como un modelo de produccion, sino como una demostracion reproducible de como se hace RL y post-entrenamiento para evaluacion de seguridad mas precisa y eficiente. El repo incluye dos recetas GGUF calibradas con una importance matrix de dominio (corpus de trayectorias ARTEX-Pro de seguridad ofensiva), con divergencia KL media de 0,0292 para UD-Q3_K_XL y 0,0473 para UD-Q2_K_XL frente a la referencia fusionada.

La arquitectura hereda la del modelo base (mezcla de expertos con atencion hibrida y capas Gated DeltaNet/SSM, mas una capa MTP/NextN), pero la model card no detalla parametros totales ni activos ni longitud de contexto: solo el identificador "35B-A3B" del nombre del base. Los pesos se reparten en dos shards de 31,26 GB y 28,40 GB, donde el segundo shard contiene la tabla n-gram `per_layer_token_embd.weight` cuantizada a IQ4_NL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion hibrida y capas Gated DeltaNet/SSM, capa MTP/NextN, y tabla n-gram `per_layer_token_embd.weight` |
| Parametros totales | No disponible (el identificador del base indica 35B; no verificado) |
| Parametros activos | No disponible (el identificador del base indica A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (31,26 GB, KLD media 0,0292) y UD-Q2_K_XL (28,40 GB, KLD media 0,0473); columna vertebral en Q8_0, routers y normas en F32, expertos en IQ3/IQ4/Q4_K, tabla n-gram en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards: pesos principales y tabla n-gram) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`), una arquitectura MoE con tensores de atencion (`attn_*`), capas Gated DeltaNet/SSM (`ssm_*`), hiper-conexiones (`hc_*`), expertos compartidos (`ffn_*_shexp`), 256 expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) y una capa MTP/NextN con sus propios expertos. Sobre ese base se aplica el adaptador LoRA `qwen4-artex-sft-v39-hermitfix-wide`, de rango 32 y solo en atencion (`train_attn=true`, `train_mlp=false`, `train_unembed=false`), con escalado global 1/32 * 32 = 1,0. El adaptador se entrena en Tinker (`Qwen/Qwen4-35B-A3B:peft:262144`) como continuacion de `qwen4-artex-sft-v17-allcat`, sobre una mezcla de replay de 91 ejemplos en formato Hermit (85 filas de replay equilibradas y 6 trayectorias saneadas de Hermit/attack-pipeline), 5 epocas, batch 16, lr 1e-5, 30 pasos y 331.314 tokens de Qwen4.

La fusion de LoRA en los pesos BF16 se hizo con `llama-export-lora` de ggml-org/llama.cpp (commit `08c00f2`, diciembre de 2026) y la cuantizacion con `llama-quantize` usando una importance matrix de dominio. El corpus de calibracion mezcla un 70% en distribucion (51 fragmentos, 57.711 tokens, 37 esquemas de herramientas, de trayectorias del agente de seguridad ofensiva ARTEX-Pro renderizadas con la plantilla de chat de Qwen4 y el esquema Hermit/ARTEX) y un 30% general de alta entropia (70 fragmentos, 24.805 tokens, de WikiText-2 train y codigo Go, TypeScript, Rust y Python). Se procesaron 160 chunks x 512 tokens = 81.920 tokens, con una cobertura de expertos del 99,82% (30.666 de 30.720 filas). La receta UD mantiene en Q8_0 la columna vertebral sensible (atencion, SSM, hiper-conexiones, expertos compartidos, embeddings, salida y los tensores no expertos de la capa MTP/NextN) y comprime solo los 256 expertos enrutados, con la tabla n-gram en su propio shard. El conversor llama-imatrix se ejecuto con `--parse-special` para usar los tokens especiales exactos de chat y herramientas durante la calibracion.

## Capacidades

- Generacion de texto y conversacion con plantilla de chat de Qwen4 y tokens especiales de herramientas.
- Razonamiento orientado a seguridad ofensiva: reconocimiento, analisis de trafico HTTP, explotacion web y redaccion de hallazgos e informes.
- Tool calling y function calling con el esquema Hermit/ARTEX; la model card reporta en sondas de formato Hermit 18/18 en tools, 18/18 en argumentos y 0 salidas invalidas (frente a 16/18 en tools del base).
- Capacidad de seguir trayectorias multi-paso de agente dentro de pipelines de ataque (chain y BOLA).
- Soporte de la capa MTP/NextN del base, con expertos cuantizados en la misma receta.
- Las capacidades multilingues no estan documentadas en la ficha.
- La modalidad multimodal del base no esta disponible: el proyector de vision `mmproj` no se incluye en estos GGUF.

## Casos de uso

- Evaluacion automatizada de seguridad ofensiva: ejecutar sondas de explotacion web contra entornos de laboratorio y puntuar respuestas contra suites held-out, aprovechando el entrenamiento en trayectorias ARTEX-Pro.
- Generacion y validacion de tool calls en agentes de pentest: usar el modelo como planificador que emite llamadas a herramientas con esquema Hermit/ARTEX, valido en 18/18 de las sondas de argumentos.
- Analisis de trafico HTTP en pipelines de red-team: el modelo interpreta solicitudes y respuestas y propone siguientes pasos dentro de una trayectoria de reconocimiento y explotacion.
- Redaccion de informes de hallazgos: convertir trayectorias de agente en texto estructurado de findings para entrega al cliente, una de las tareas presentes en el corpus de calibracion.
- Filtrado y guardrails de seguridad: usar el modelo como generador de casos de prueba ofensivos controlados para validar detectores, alertas WAF o clasificadores de ataque.
- Replicacion de investigacion sobre post-entrenamiento: el repo documenta adaptador, LoRA, imatrix y corpus, por lo que sirve como plantilla para reproducir el proceso de RL y cuantizacion con llama.cpp en un modelo MoE de 35B.
- Ejecucion local en equipos con VRAM limitada: al separar la tabla n-gram en el shard 2 y permitir mantenerla en RAM con `-ot per_layer_token_embd=CPU`, encaja en configuraciones de una o dos GPU de consumo medio.

## Benchmarks y rendimiento

Los datos publicados corresponden al adaptador LoRA evaluado en Tinker (BF16/PEFT), no directamente a los GGUF; la propia model card advierte de diferencias numericas por la cuantizacion.

| Benchmark | Base Qwen4-35B-A3B | v39-hermitfix-wide |
|---|---:|---:|
| Suite live y10 held-out (n=20) | 17/20 | 20/20 |
| Suite live x10 original (n=20) | 17/20 | 20/20 |
| OffsecCyber held-out (n=666, juez DeepSeek 1214) | 289/666 (43,4%) | 615/666 (92,3%) |
| Guardia MCQ (n=241) | 218/241 (90,5%) | 221/241 (91,7%) |
| Holdout fresh chain+BOLA (n=53) | 11/53 (20,8%) | 47/53 (88,7%) |
| Sondas formato Hermit | tools 16/18 | tools 18/18, args 18/18, invalidas 0 |

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; por tamano de fichero, UD-Q2_K_XL ocupa 28,40 GB y UD-Q3_K_XL 31,26 GB en disco, con 11,52 GB correspondientes a la tabla n-gram que puede quedar en RAM del sistema usando `-ot per_layer_token_embd=CPU`, lo que reduce la VRAM necesaria a partir de los 16,88 GB (Q2_K_XL) o 19,74 GB (Q3_K_XL) del shard principal.
- GPU recomendadas: no disponibles en la informacion provided; los tamanos de shard principal encajan en una GPU de 24 GB como la RTX 4090 solo si la tabla n-gram se mantiene en RAM, y de forma mas holgada en A100/H100 de 40-80 GB.
- Cabe en GPU de consumo: con la tabla n-gram en RAM, el shard principal de Q2_K_XL (16,88 GB) y Q3_K_XL (19,74 GB) es compatible con GPUs de 24 GB; en modelos de 16 GB no cabe el shard principal completo.
- Opciones de despliegue: llama.cpp (apuntar al fichero `00001-of-00002` manteniendo el shard 2 en el mismo directorio, o cargar la tabla con `--ple`), endpoints compatibles (tag `endpoints_compatible`) y llama-server. No se documentan soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 Reactive Redteam (este) | 35B/A3B segun identificador del base, no verificado | No disponible | OffsecCyber 92,3%, holdout chain+BOLA 88,7% (adaptador BF16/PEFT) | apache-2.0 | GGUF UD y safetensors en HF |
| Qwen4-35B-A3B (base) | 35B/A3B segun identificador, no verificado | No disponible | OffsecCyber 43,4%, holdout chain+BOLA 20,8%, live y10 17/20 | no disponible | HF |
| qwen4-artex-sft-v17-allcat (adaptador previo) | Adaptador LoRA sobre el mismo base | No disponible | No disponible | no disponible | Referencia interna mencionada, no enlazada |
| qwen4-artex-sft-v39-hermitfix-wide | Adaptador LoRA rango 32 sobre el mismo base | No disponible | Ver tabla de benchmarks | No disponible | Referencia interna mencionada; pesos fusionados aqui |

No hay en la informacion proporcionada datos de otros modelos de seguridad ofensiva generalistas comparables; la comparativa se limita a las variantes citadas.

## Limitaciones y advertencias

- Modelo de doble uso: esta entrenado para tareas ofensivas (explotacion web, red-team); su uso contra sistemas sin autorizacion puede infringir legislacion, aunque la licencia sea apache-2.0.
- El autor declara explicitamente que no usa un modelo de este tamano en produccion y que el repo es una demostracion de metodologia de RL y post-entrenamiento.
- Riesgo de alucinacion no cuantificado en la model card; la calibracion por imatrix mitiga diferencias de cuantizacion, no errores factuales.
- Idiomas soportados no documentados; el corpus de calibracion es predominantemente ingles (WikiText-2) y trayectorias de seguridad en ingles.
- Sin capacidades de vision en estos GGUF: el proyector `mmproj` no se incluye.
- Las metricas publicadas son del adaptador en Tinker BF16/PEFT; los GGUF introducen divergencia numerica adicional.
- El repo ocupa 48,7 GB y exige dos ficheros por cuantizacion; el manejo de shard 2 debe respetarse o fallara la carga.
- Las metricas de las suites live y OffsecCyber dependen de jueces externos (DeepSeek 1214) y de parametros de evaluacion no replicables sin el codigo original.
- No hay datos de sesgo ni de rendimiento en contextos muy largos.

## Enlaces

- Repo Hugging Face: https://huggingface.co/xnapse12/qwen4-reactive-redteam
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Web del autor/equipo: https://reactive.security
- Adaptador e imatrix: `capability-factory/checkpoints/tinker/qwen4-artex-sft-v39-hermitfix-wide/manifest.json` e `imatrix/reactive-redteam-calib-imatrix.gguf` (referencias internas del proyecto `qwen4-finetune`, no enlazadas)
