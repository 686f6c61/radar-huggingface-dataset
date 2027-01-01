# SLM-Records/miceworks__Mark-SLM-V3-150M

## Resumen

Mark-SLM-V3-150M es un modelo de lenguaje experimental de 150 millones de parametros desarrollado por SLM-Records (proyecto Mark-AI) y publicado en Hugging Face con licencia Apache 2.0. Su interes tecnico no radica en la capacidad conversacional, sino en ser un banco de pruebas para arquitecturas eficientes en memoria: combina Multi-Head Latent Attention (MLA) con una mezcla de expertos (MoE) de grano fino, siguiendo el diseno de DeepSeek-V2.

El modelo se entreno sobre apenas 3,47 millones de tokens del curriculum `miceworks/Mark-Open-SLM-Curriculum`, en 25.000 pasos de preentrenamiento mas 4.000 de enfriamiento, y se consolido mediante un model soup 50/50. Alcanzo un Intelligence Index de 16,36 en el ranking Open SLM Leaderboard (PR #291). El propio autor declara explicitamente que no es un asistente generalista ni multilingue, sino un testbed de investigacion ejecutable en GPUs de 8 GB.

La relevancia actual es que permite estudiar MLA y enrutamiento MoE sin penalizacion auxiliar en un contenedor GGUF de 90,37 MiB, con una cache KV 6 veces menor que una atencion multi-cabeza estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek2` (Transformer con MLA y MoE) |
| Parametros totales | 146.899.248 unicos (165.349.680 materializados en GGUF, 273 tensores) |
| Parametros activos | 72.452.400 |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (4 bits no lineal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

Datos adicionales: vocabulario de 32.032 tokens, 15 capas fisicas (capas 0-1 densas, capas 2-14 MoE), dimension oculta de 576, 9 cabezas de atencion, rangos MLA `q_lora_rank=256`, `kv_lora_rank=128`, `qk_rope_head_dim=64`, 16 expertos enrutados mas 1 compartido con top-2 activo, dimension FFN de experto de 256 y tamano binario de 90,37 MiB (94.764.576 bytes) con SHA-256 `4bbfe2dc3fc7a6ac895d56e30352bda0de1322f9826afa28cafe7d24b0e99632`.

## Arquitectura y entrenamiento

La atencion es Multi-Head Latent Attention: las proyecciones de clave y valor se comprimen a una representacion latente compartida (`c_KV` de dimension 128, `c_Q` de dimension 256) con RMSNorm posterior, y los embeddings rotatorios desacoplados (dimension 64) se concatenan en un eje separado. El resultado es una cache KV de 5.760 bytes por token en FP16, equivalente a 45 MiB para 8.192 tokens frente a 270 MiB de una MHA estandar.

En las 13 capas MoE hay un experto compartido siempre activo (SwiGLU) y 16 expertos enrutados con top-2. El enrutamiento usa puntuaciones sigmoidales sobre logits con sesgo `b_i` actualizado por regla de signo (`b_i <- b_i + gamma * sign(f - f_i)`, con `gamma = 0.001`), lo que evita el colapso de expertos sin perdida auxiliar. Los sesgos del router (`blk.{l}.exp_probs_b.bias`) se almacenan en FP32 (208 parametros en las 13 capas MoE, valores medidos entre 0,8677 y 2,0547).

El entrenamiento empleo AdamW (beta1 0,9, beta2 0,95, weight decay 0,1, gradient clipping 1,0) sobre el curriculum citado. El dataset incluye particiones de HellaSwag, PIQA, ARC, SciQ y ArithMark, por lo que las metricas reportadas miden aprendizaje dentro de distribucion. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y aritmetica (evaluado con ArithMark-3.0).
- Soporte de conversacion (tag `conversational` en el Hub).
- Ejecucion en llama.cpp mediante el formato GGUF y arquitectura `deepseek2`.
- Capacidad de operar con tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible (solo ingles).
- Modo thinking, vision o audio: no disponible.
- Uso como banco de pruebas para investigacion de MLA y MoE.

## Casos de uso

- Investigacion de MLA: permite medir el ahorro real de cache KV (6x) frente a MHA en un modelo pequeno antes de escalar a arquitecturas mayores.
- Experimentacion con enrutamiento MoE aux-loss-free: el modelo expone los sesgos del router en FP32, util para validar reglas de actualizacion y analizar frecuencia de expertos.
- Pruebas de cuantizacion IQ4_NL: sirve como caso de estudio de calidad tras cuantizar a 4 bits no lineales y comparar con safetensors.
- Validacion de pipelines llama.cpp: al ser un contenedor GGUF pequeno (90 MiB), permite probar integraciones, carga y decodificacion en entornos CI.
- Educacion en ingenieria de sistemas: ejemplo reproducible de arquitectura DeepSeek-V2 minima con codigo publico en el repositorio Mark-AI.
- Prototipado en GPUs de consumo: desarrollo y depuracion de herramientas de inferencia en equipos de 8 GB antes de pasar a modelos mayores.
- Analisis de sobreajuste en curriculos: las particiones conocidas del dataset permiten estudiar memorizacion y generalizacion in-distribution.

## Benchmarks y rendimiento

Resultados oficiales del Open SLM Leaderboard (PR #291):

| Benchmark | Puntuacion | Normalizado |
|---|---|---|
| PIQA | 62,50 % | 25,00 % |
| ARC-Easy | 40,80 % | 21,07 % |
| HellaSwag | 37,10 % | 16,13 % |
| ArithMark-3.0 | no disponible (dato truncado en la model card) | no disponible |
| Intelligence Index | 16,36 | no disponible |

No se han publicado resultados de benchmarks generales de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF IQ4_NL ocupa 90,37 MiB, por lo que la inferencia cabe en cualquier GPU con 1-2 GB de VRAM libre, incluyendo la cache KV de 45 MiB a 8.192 tokens.
- GPU recomendadas: cualquier GPU consumer (GTX, RTX) o incluso CPU; el autor indica explicitamente que esta disenado para GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y motores compatibles con GGUF; TGI y vLLM no estan confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mark-SLM-V3-150M | 146,9 M (72,45 M activos) | 8.192 | Apache 2.0 | MoE + MLA, ingles, 3,47 M tokens de entrenamiento |
| DeepSeek-V2-Lite | ~16 B (2,4 B activos) | 128.000 | DeepSeek License | Inspiracion arquitectonica, escala mucho mayor |
| Modelos SMOL-150M / Qwen2.5-0.5B | 135 M - 500 M | 4.096 - 32.768 | Apache 2.0 | Transformers densos, mas entrenamiento |

La comparativa con modelos convencionales del mismo tamano no dispone de datos de rendimiento publicados para Mark-SLM-V3 fuera de los benchmarks in-distribution del leaderboard.

## Limitaciones y advertencias

- Entrenado con solo 3,47 millones de tokens: capacidad de generalizacion muy limitada y alto riesgo de sobreajuste al curriculum.
- Los benchmarks reportados son in-distribution (el dataset incluye particiones de HellaSwag, PIQA, ARC, SciQ y ArithMark), por lo que no deben interpretarse como rendimiento real fuera de distribucion.
- Solo ingles; sin soporte multilingue.
- Riesgo elevado de alucinacion y respuestas incoherentes fuera de dominios vistos.
- No es un asistente conversacional ni de proposito general; el autor lo desaconseja explicitamente para ese uso.
- Requiere codigo personalizado (`custom_code`) para cargar los pesos safetensors; el GGUF esta pensado para llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero las capacidades reales del modelo lo hacen no apto para produccion.
- La arquitectura `deepseek2` en llama.cpp puede requerir versiones recientes del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/miceworks__Mark-SLM-V3-150M
- Repositorio Mark-AI (scripts): https://github.com/thu12dta3/Mark-AI/tree/main/scripts
- Dataset principal: https://huggingface.co/datasets/miceworks/Mark-Open-SLM-Curriculum
- Dataset secundario: https://huggingface.co/datasets/miceworks/Mark-Cyber-Curriculum
- Dataset secundario: https://huggingface.co/datasets/miceworks/Mark-Ultra-Curriculum
- Open SLM Leaderboard, PR #291: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/discussions/291
