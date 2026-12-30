# Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit

## Resumen

MiniCPM5-15B-A2.5B MLX 8-bit es una cuantizacion en 8 bits del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por Xylolabs en formato MLX para su uso con la libreria mlx-vlm en Apple silicon. El modelo original es un Mixture-of-Experts disperso de la serie MiniCPM5 de OpenBMB, disenado para agentes que se ejecutan en dispositivo (moviles y PC), con un total de 15B de parametros y unos 2.5B activos por token segun el nombre del modelo. Esta version cuantizada ocupa 15.5 GB de pesos en disco y se distribuye bajo licencia Apache 2.0.

El modelo base destaca por su densidad de capacidad: segun la model card de OpenBMB, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y su autor lo situa en el primer puesto entre modelos de menos de 20B en el indice AA-Index con una puntuacion de 11. Tambien se documenta una medalla de oro en la final del CMO 2026 (123/126) y una autoevaluacion de 32 puntos en el IMO 2026, por encima del corte de medalla de oro (29).

La relevancia de esta ficha concreta reside en que ofrece un artefacto listo para inferencia local en Mac con MLX, manteniendo una fidelidad alta respecto al BF16 nativo: la propia model card reporta una divergencia KL de 0.0077 en WikiText-2 y una coincidencia top-1 del 95.9%. La cuantizacion viene acompanada de graficas y una tabla comparativa frente a otra cuantizacion de 8 bits de terceros (anionex) y de benchmarks en un archivo BENCHMARKS.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tag minicpm5_moe), segun la model card del base |
| Parametros totales | 15B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 2.5B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 15.5 GB |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un Mixture-of-Experts disperso de la serie MiniCPM5 de OpenBMB, orientado a agentes en dispositivo. La model card del base indica que la arquitectura se apoya en LES 1.0 e introduce entrenamiento nativo de prefetch-routing, una tecnica que mejora la precision de prediccion de expertos en aproximadamente un 11% de media; esto permite precargar expertos antes de que se necesiten y reduce el coste de memoria y latencia en inferencia local.

No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la longitud de contexto nativa del modelo base. La model card del base menciona compatibilidad con arneses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y capacidad de ejecucion local en un iPhone 18 Pro Max con 52 tokens/s sin restricciones de memoria y 30 tokens/s con unos 3 GB de memoria.

La version de Xylolabs es una cuantizacion en 8 bits generada con su pipeline (repo XylolabsInc/tensix-bfp-gptq) y empaquetada para MLX-VLM. La model card incluye metricas de fidelidad frente a BF16 nativo en MLX en WikiText-2, chat y texto retenido, con KL media de 0.0077 a 0.0084 y coincidencia top-1 del 95.2% al 96.7%.

## Capacidades

- Generacion de texto conversacional y tareas generales de lenguaje (pipeline text-generation).
- Razonamiento matematico avanzado: la model card del base reporta medalla de oro en CMO 2026 (123/126) y 32 puntos en autoevaluacion del IMO 2026 (corte de oro: 29).
- Capacidades de agente general y agente de codigo segun la model card del base, con compatibilidad con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Orientado a inferencia en dispositivo (telefonos y PC) con datos privados sin salir del dispositivo.
- Soporte de inferencia acelerada mediante MLX en Apple silicon y precarga de expertos (prefetch-routing) para reducir latencia.
- No se confirma en la informacion disponible soporte de tool calling, vision, audio ni modo de razonamiento explicito; la model card del base no detalla estas capacidades.

## Casos de uso

- Agente de codigo local en Mac: el modelo puede ejecutarse con mlx-vlm y conectarse a arneses de agente (Codex, Claude Code) para tareas de edicion y generacion de codigo con datos que no salen del equipo, gracias a la cuantizacion de 8 bits que reduce el peso a 15.5 GB.
- Asistente personal en dispositivo para escritorio Apple: inferencia local con MLX-VLM permite conversaciones multi-turno y tareas generales sin depender de la nube, coherente con el objetivo declarado de los modelos MiniCPM5 para agentes en dispositivo.
- Razonamiento matematico asistido: el modelo base acredita un rendimiento de nivel medalla de oro en olimpiadas de matematicas, por lo que puede usarse para resolver problemas de competicion o explicar soluciones paso a paso en entornos educativos o de investigacion.
- Procesamiento de texto privado en Mac: tareas de resumen, redaccion y extraccion de informacion sobre documentos sensibles ejecutadas localmente con MLX, sin envio de datos a servidores externos.
- Evaluacion y prototipado de agentes en Apple silicon: el artefacto incluye instrucciones de instalacion de mlx-vlm (commit fijado 7150870c0ebfd8e3b07f8bb41d0c7f939998b4f6) y un comando de arranque directo, lo que facilita experimentar con agentes locales antes de llevarlos a produccion.
- Comparativa de cuantizaciones para investigacion: la model card aporta metricas KL y top-1 frente a BF16 y frente a otra cuantizacion de 8 bits (anionex), util para estudios sobre perdida de calidad en cuantizacion de MoE en 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se incluyen metricas de fidelidad de la cuantizacion frente a BF16 nativo en MLX y una comparativa con otra cuantizacion de 8 bits:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15.48 | 0.0077 | 95.9% | 0.0057 | 96.7% | 0.0084 | 95.2% |
| anionex MLX 8-bit | 16.00 | 0.0074 | 96.2% | 0.0054 | 96.7% | 0.0078 | 95.6% |

Ademas, la model card del base reporta: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de memoria; puntuacion 11 en AA-Index (primer puesto por debajo de 20B); CMO 2026 con 123/126 (medalla de oro); autoevaluacion IMO 2026 de 32 (corte de oro: 29); y mejora del ~11% en precision de prediccion de expertos en prefetch-routing.

## Requisitos de hardware

- Pesos en disco: 15.5 GB en la cuantizacion 8-bit, mas el KV cache, cuyo tamano depende del contexto y no esta detallado en la informacion disponible.
- Entorno principal: Apple silicon con MLX (libreria mlx y mlx-vlm). No se confirma en la informacion disponible compatibilidad con GPU NVIDIA via vLLM, llama.cpp o TGI; el artefacto es especifico de MLX.
- GPU consumer: viable en equipos Apple silicon con 16 GB o mas de memoria unificada, ya que solo los pesos ocupan 15.5 GB y hay que sumar el KV cache; para contextos largos seria recomendable 24 GB o mas.
- Para inferencia en dispositivo movil, la model card del base cita un iPhone 18 Pro Max con 3 GB de memoria a 30 tokens/s (dato del modelo base, no especifico de esta cuantizacion MLX).
- Opciones de despliegue: python -m mlx_vlm.generate con el paquete mlx-vlm en el commit fijado 7150870c0ebfd8e3b07f8bb41d0c7f939998b4f6.
- Latencia y throughput: no disponible para esta cuantizacion en Mac; los datos de tokens/s citados corresponden al modelo base en iPhone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B MLX 8-bit (esta ficha) | 15B totales / 2.5B activos | no disponible | AA-Index 11; KL 0.0077 en WikiText-2 frente a BF16 | Apache 2.0 | MLX safetensors 8-bit |
| MiniCPM5-15B-A2.5B (base, OpenBMB) | 15B totales / 2.5B activos | no disponible | Referencia BF16 de la cuantizacion; AA-Index 11 | Apache 2.0 | safetensors BF16 (no confirmado en la informacion disponible) |
| anionex MLX 8-bit | 15B totales / 2.5B activos | no disponible | KL 0.0074 en WikiText-2; top-1 96.2% | no disponible | MLX safetensors 8-bit |
| Qwen3.6-35B-A3B (citado por OpenBMB) | 35B totales / 3B activos | no disponible | Referencia de comparacion del base; el base lo supera en el radar de capacidades segun OpenBMB | no disponible | no disponible |

La model card del base menciona tambien como referencias de comparacion Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Qwen3.5-35B-A3B, pero no se proporcionan sus cifras concretas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion en 8 bits introduce una perdida acotada pero real frente a BF16: KL de 0.0057 a 0.0084 segun dataset y coincidencia top-1 del 95.2% al 96.7%; no es identica al modelo original.
- La cuantizacion de anionex presenta metricas ligeramente mejores en WikiText-2 y held-out en la tabla publicada, con un tamano de 16.00 GB frente a 15.48 GB; conviene evaluar ambas antes de elegir.
- El artefacto es especifico de MLX y requiere mlx-vlm en un commit fijado; no es directamente portable a vLLM, llama.cpp o TGI segun la informacion disponible.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion del modelo base en los datos proporcionados.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse LICENSE y NOTICE del repositorio.
- Los datos de rendimiento del base (medalla de oro en CMO 2026, 32 puntos en IMO 2026, tokens/s en iPhone) corresponden al modelo sin cuantizar y no deben asumirse identicos en esta version de 8 bits.
- Los recuentos de parametros del identificador del modelo no estan verificados segun la propia plataforma; no deben usarse para inferir el tamano exacto de pesos o VRAM.
- El modelo esta disenado para agentes en dispositivo; su uso en produccion con contextos largos depende del KV cache, que no esta dimensionado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card del base (commit fijado): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6/README.md
- Demo online del base: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tech report MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Repositorio GitHub MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Benchmarks incluidos en el repo: BENCHMARKS.md (https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit/blob/main/BENCHMARKS.md)
