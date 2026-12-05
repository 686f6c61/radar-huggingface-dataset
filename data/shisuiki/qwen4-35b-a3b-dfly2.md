# shisuiki/Qwen4-35B-A3B-DFly2

## Resumen

Qwen4-35B-A3B-DFly2 es un modelo auxiliar de decodificación especulativa (speculative decoding drafter) para el modelo objetivo Qwen/Qwen4-35B-A3B. No es un modelo generativo autónomo: es un componente que acelera la inferencia del modelo grande proponiendo tokens candidatos que el modelo objetivo verifica después. Lo desarrolla el usuario shisuiki y se publica bajo licencia Apache 2.0.

La innovación principal es que el drafter no mantiene su propia caché KV de borrador: cada capa del drafter hace cross-attention directamente sobre las claves y valores (K, V) post-RoPE del modelo objetivo congelado, restringidas a las entradas seleccionadas por QSA (≤ 2.051 por capa). Esto reduce el coste de memoria de la caché KV del drafter a 0 B/token, frente a los 5.120 B/token de un drafter convencional de 5 capas. El resultado es una atención de coste O(1) hasta 1M de contexto.

El modelo tiene 318.866.448 parámetros densos en BF16 (637,7 MB), con 4 capas de decodificación en paralelo de bloques, un bloque de fusión MTP y corrección secuencial de estados ocultos. Se entrenó con 1.833B tokens empaquetados en 874 pasos mediante destilación desde el profesor BF16 Qwen4-35B-A3B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa con 4 capas block-parallel, cross-attention sobre KV del modelo objetivo, Q4MTPFusion y Q4HiddenStatesCorrection secuencial |
| Parámetros totales | 318.866.448 (BF16) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1M tokens (atención O(1) sobre entradas QSA seleccionadas) |
| Tipos de cuantización | BF16 (único formato publicado); tags mencionan q4_dfly2_kv pero no se detalla un checkpoint cuantizado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (65 tensores BF16) |

## Arquitectura y entrenamiento

El drafter se compone de 4 capas de decodificación en paralelo de bloques más un módulo Q4MTPFusion (con puerta residual inicializada a cero y warm-start desde las proyecciones MTP del objetivo) y una corrección secuencial Q4HiddenStatesCorrection con puerta de bloque Q4AttentiveCorrection. Cada capa del drafter hace cross-attention sobre las (K, V) post-RoPE del modelo objetivo congelado, tomadas de las capas de atención completa QSA [27, 31, 35, 39], con 16 cabezas de consulta, 2 cabezas KV, head_dim = 256, partial_rotary_factor = 0.25 y rope_theta = 1e7. La alineación QSA limita la lectura a ≤ 2.051 entradas por capa (indexer_budget = 2048, indexer_compress_ratio = 4). El ancho de bloque es 8 (1 token ancla + γ = 7 tokens especulativos, AL máximo 8,0).

El entrenamiento usó pesos maestros BF16 con Muon + AdamW y pérdida de destilación LK + D-PACE contra el profesor BF16 Qwen4-35B-A3B, con secuencias empaquetadas de 32K y aislamiento estricto de fronteras por documento. La época 1 (pasos 0-478, 1.002B tokens, sin repeticiones) usó lr = 5e-4 sin decaimiento y num_anchors = 512 sobre 100 shards de rollouts (trayectorias de SWE-agent, documentos de 4K-26K, código, matemáticas, chat). La época 2 (pasos 478-874, 830M tokens densos) combinó 33 shards curados de la época 1 con 50 shards nuevos de alta calidad (501,4M tokens, 83,5% de densidad de rollout), con curriculum annealing progresivo del 32% al 90% de concentración en datos objetivo y cooldown WSD cosine de lr 5e-4 a 5e-5 entre los pasos 764 y 874.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B (no es un modelo generativo autónomo).
- Decodificación sin pérdida: la verificación por rechazo muestreado token a token garantiza que la salida final coincide con la del modelo objetivo.
- Atención de coste O(1) hasta 1M de contexto gracias a la lectura restringida de entradas QSA.
- Caché KV de borrador de 0 B/token, lo que permite servir el drafter sin memoria adicional de caché.
- Bloques especulativos de 8 tokens (γ = 7), con slots de aceptación decrecientes s1 a s7.
- Soporte para decodificación greedy y muestreo con temperatura (top_p = 0.95, top_k = 20).
- Alineación exacta entre entrenamiento y servicio (train/serve parity) según la model card.

## Casos de uso

- Aceleración de inferencia en producción de Qwen4-35B-A3B: el drafter propone bloques de 7 tokens que el modelo objetivo verifica en un solo paso, reduciendo el número de pasos de decodificación. Es adecuado porque la verificación es sin pérdida y no altera la distribución de salida.
- Servicio de contexto largo (hasta 1M tokens): al no mantener caché KV propia, el drafter no consume memoria adicional de caché y mantiene atención O(1), lo que lo hace viable en escenarios de documentos extensos donde un drafter convencional agotaría la VRAM.
- Despliegue en clústeres con memoria limitada: la caché KV de 0 B/token libera memoria que puede destinarse a mayor batch size del modelo objetivo o a más réplicas del drafter.
- Razonamiento matemático y código (AIME 2026, MATH-500, GSM8K, HumanEval, MBPP): los benchmarks de la model card muestran los mayores ratios de aceptación en estos dominios, por lo que es el escenario donde más se amortiza el coste del drafter.
- Integración en pipelines de agentes con SWE-agent: los datos de entrenamiento incluyen trayectorias de agente de código, lo que alinea el drafter con ese patrón de generación.
- Evaluación e investigación de decodificación especulativa: el repositorio incluye implementación de referencia en PyTorch/Triton y kernels QSA, útil para reproducir o extender el método.

## Benchmarks y rendimiento

Resultados de evaluación especulativa con profesor BF16 Qwen4-35B-A3B (thinking ON, max_new_tokens = 1024). AL es el número de tokens aceptados por paso de verificación (top_p = 0.95, top_k = 20, T = 1.0).

| Dataset | Llamadas | Época 1 T=1.0 | Época 2 T=1.0 | DFlash2 T=1.0 | Época 1 greedy | Época 2 greedy | DFlash2 greedy |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 32 | 3,217 | 4,199 | 5,535 | 3,459 | 4,553 | 5,800 |
| MATH-500 | 32 | 3,047 | 4,402 | 5,017 | 3,195 | 4,476 | 5,385 |
| AIME 2026 | 30 | 2,653 | 3,409 | 3,982 | 2,857 | 3,585 | 4,329 |
| HumanEval | 32 | 2,989 | 3,913 | 4,519 | 3,298 | 4,300 | 4,933 |
| MBPP | 32 | 2,836 | 3,947 | 4,521 | 3,055 | 4,080 | 4,817 |
| MT-Bench (2-turn) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Slots de aceptación greedy de la época 2 (s1 a s7, %): GSM8K [84,2; 68,9; 57,9; 48,1; 38,4; 32,2; 26,6], MATH-500 [85,2; 69,8; 57,2; 45,8; 37,1; 29,7; 23,7], AIME 2026 [77,6; 57,7; 42,7; 31,0; 22,2; 16,2; 11,9], HumanEval [81,0; 64,4; 52,2; 42,5; 35,6; 29,4; 25,2], MBPP [79,8; 61,8; 49,0; 39,1; 32,2; 25,8; 20,9].

## Requisitos de hardware

- VRAM para el drafter: 637,7 MB en BF16 para los pesos; 0 B/token de caché KV de borrador.
- VRAM total: dominada por el modelo objetivo Qwen4-35B-A3B (no cuantificado en la evaluación publicada), no por el drafter.
- GPU recomendadas: no disponible en la información proporcionada; el tamaño del drafter permite ejecutarlo junto al objetivo en cualquier GPU que soporte el modelo base.
- GPU de consumo: el drafter por sí solo cabe en cualquier GPU consumer con más de 1 GB libre, pero el modelo objetivo de 35B condiciona el requisito real.
- Despliegue: implementación de referencia en PyTorch/Triton incluida en el repositorio (reference_model.py, reference_q4_kernels.py); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; los benchmarks reportan ratios de aceptación (AL), no latencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Caché KV de borrador | Contexto | AL greedy GSM8K | Licencia |
|---|---|---:|---|---:|---|
| Qwen4-35B-A3B-DFly2 (época 2) | 318,87M | 0 B/tok | hasta 1M | 4,553 | apache-2.0 |
| DFlash2 (RadixArk, 5 capas) | no disponible | 5.120 B/tok | no disponible | 5,800 | no disponible |
| MTP nativo del objetivo (1 capa MoE) | no disponible | no disponible | no disponible | no disponible (informe en repo) | no disponible |

DFlash2 obtiene mayores ratios de aceptación que DFly2 en todos los benchmarks reportados, pero a cambio de una caché KV de 5.120 B/token. El MTP nativo del modelo objetivo se evalúa en el repositorio (eval_q4_native_mtp.json) pero sus cifras no se detallan en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo objetivo Qwen4-35B-A3B y solo produce tokens candidatos sujetos a verificación.
- Ratios de aceptación inferiores a DFlash2 en todos los benchmarks publicados (por ejemplo, 4,553 frente a 5,800 en GSM8K greedy), lo que implica menor aceleración por paso.
- La evaluación publicada cubre epoch 1 y epoch 2; el informe de MT-Bench aparece truncado en la model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.
- Idiomas soportados no documentados.
- Los datos de entrenamiento incluyen rollouts sintéticos; aunque la model card afirma decontaminación estricta contra benchmarks, no se aportan detalles del proceso.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del modelo base impone además las condiciones de licencia de Qwen4-35B-A3B.
- No se documentan integraciones con frameworks de servicio estándar (vLLM, TGI, llama.cpp), lo que limita el despliegue a la implementación de referencia incluida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shisuiki/Qwen4-35B-A3B-DFly2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de rollouts: https://huggingface.co/datasets/shisuiki/Qwen4-35B-A3B-Rollouts
- Informes de evaluación incluidos en el repo: eval_q4_radix_grid_ep2_final.json, eval_q4_radix_grid_step478.json, eval_q4_native_mtp.json
- Implementación de referencia: reference_model.py, reference_q4_kernels.py (en el repositorio del modelo)
