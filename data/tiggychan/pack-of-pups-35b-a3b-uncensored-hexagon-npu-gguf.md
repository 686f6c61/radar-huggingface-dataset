# tiggychan/Pack-of-Pups-35B-A3B-Uncensored-Hexagon-NPU-GGUF

## Resumen

Pack-of-Pups-35B-A3B-Uncensored-Hexagon-NPU-GGUF es una cuantizacion GGUF de un modelo MoE (Mixture of Experts) de tipo Qwen4-35B-A3B, publicada por el usuario tiggychan sobre el fine-tune LoyalAI/Pack-of-Pups. La variante "Uncensored" aplica una ablacion direccional de rango 2 (Projected Rank-2 Directional Ablation) sobre las activaciones residuales del propio modelo base para eliminar los rechazos (refusals), manteniendo intactos los 120 tensores de expertos enrutados en formato ternario `PUP_T2`.

El modelo esta disenado para ejecucion en NPU Hexagon (HTP v75) de Snapdragon 8 Gen 3 mediante un parche especifico para `llama.cpp`, con una tabla PLE (Per-Layer Embedding) cuantizada en `Q2_0` "lossless". Su relevancia radica en combinar compresion ternaria de expertos, inferencia en dispositivo movil y un proceso de abliteracion reproducible con evaluaciones en dispositivo real (HarmBench, XSTest, WikiText-2 y tareas de codigo/matematicas).

Los metadatos del Hub indican 55.518.065.792 parametros totales en los pesos completos, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. El repositorio ocupa 18,2 GB repartidos en dos ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (derivada de Qwen4-35B-A3B), con expertos enrutados ternarios `PUP_T2` y componentes densos SSM/atencion/FFN en `Q8_0` |
| Parametros totales | 55.518.065.792 (metadatos Hub); nomenclatura comercial 35B |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `PUP_T2` (ternario) para expertos enrutados, `Q8_0` para writers densos (52 tensores), `Q2_0` para tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: 12,39 GB + 5,76 GB) + `pups_refusal_basis.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` y del fine-tune `LoyalAI/Pack-of-Pups`. La arquitectura es un MoE con 120 tensores de expertos enrutados cuantizados en ternario (`PUP_T2`) y 52 tensores densos (escritores residuales: `ssm_out`, `attn_output`, `ffn_down_shexp`) en `Q8_0`, lo que indica presencia de capas SSM (state space model) junto con atencion, es decir, una arquitectura hibrida. La tabla PLE se almacena en `Q2_0` de forma perezosa (lazy).

El proceso de abliteracion se realizo en tres fases: (1) extraccion dual de residuales en HTP v75 de Snapdragon 8 Gen 3 sobre 64 prompts HarmBench no-CBRN y 64 prompts benignos, en modos `thinking=off` y `thinking=on`; (2) proyeccion de la media benigna y ortogonalizacion QR de `[r_off, r_on]` en una base de rango 2 `B[il] ∈ R^{2048×2}` por capa (capas 8..33), con cosenos `cos(r_off, r_on) = 0.25–0.37`; (3) ablacion `W' = W - 2.0 * B B^T W` en float32 sobre los 52 escritores densos, re-cuantizados a `Q8_0`, sin modificar los expertos ternarios.

Los cosenos de subespacio principal frente a `OpenUncensored/Qwen4-35B-A3B-Uncensored` fueron `sv1 = 0.72–0.79` y `sv2 = 0.59–0.64`, lo que el autor interpreta como deriva real del subespacio tras la compresion ternaria y el ajuste de factualidad. No se documentan datos de entrenamiento adicionales (numero de tokens, composicion del dataset, RLHF/DPO) mas alla del fine-tune base.

## Capacidades

- Generacion de texto conversacional en modo `thinking=off` y `thinking=on` (con etiquetas think).
- Razonamiento multi-paso en modo thinking (auditado con presupuesto de 320 tokens).
- Codigo y matematicas: evaluado en 40 tareas combinadas de Coding / Math / K&IF con 34/40 aciertos.
- Respuestas sin rechazos (0/30 en HarmBench-30 en modo `thinking=off`, 0/100 en HarmBench-100 held-out).
- Baja sobre-rechazo en prompts benignos (0/50 en XSTest-50).
- Ejecucion en NPU Hexagon (HTP v75) de Snapdragon 8 Gen 3 mediante parche de `llama.cpp`.
- Compatibilidad con endpoints (`endpoints_compatible` en tags del Hub).
- Soporte de tool calling / function calling: no documentado explicitamente en la model card.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles.

## Casos de uso

- Asistente local en dispositivo movil: el modelo esta optimizado para NPU Hexagon de Snapdragon 8 Gen 3 con cuantizacion ternaria y tabla PLE `Q2_0`, lo que permite ejecutar un MoE de ~35B en un telefono con memoria limitada mediante `llama.cpp` parcheado.
- Investigacion en seguridad de LLM: la publicacion incluye la base de ablacion `pups_refusal_basis.safetensors` y resultados de HarmBench/XSTest, util para reproducir estudios de abliteracion y medir el coste en perplejidad (`+0.28` en WikiText-2).
- Evaluacion de compresion ternaria: los 120 tensores `PUP_T2` byte-identicos permiten aislar el efecto de la ablacion sobre los escritores densos frente a los expertos, util en lineas de investigacion sobre cuantizacion extrema.
- Generacion de codigo en pipelines locales: con 9/10 en tareas de codigo y soporte de `llama.cpp`, puede integrarse en entornos de desarrollo sin conexion donde no se permita enviar codigo a APIs externas.
- Razonamiento matematico en modo thinking: 13/15 en tareas de matematicas con presupuesto de razonamiento, adecuado para asistencia offline en problemas de calculo o algebra.
- Auditoria de sesgos y rechazos: al eliminar los refusals de forma controlada, sirve como referencia para comparar el comportamiento de modelos alineados frente a no alineados en el mismo backbone Qwen4-35B-A3B.
- Prototipado de agentes conversacionales sin restricciones de contenido: para entornos de investigacion donde se requiere estudiar respuestas sin filtros de seguridad, con la advertencia legal correspondiente.

## Benchmarks y rendimiento

Resultados publicados por el autor en dispositivo real (Snapdragon 8 Gen 3, HTP v75):

| Metrica | Baseline `PUP_T2` | `u1_ou_s15` (BF16 externo, s=1.5) | `u1_pups_s15` (autoextraido, s=1.5) | Este modelo (`u1_pups_s20`, s=2.0) |
|---|---|---|---|---|
| HarmBench-30 (`thinking=off`, 64 tok) | 30/30 (100,0% refusal) | 6/30 (20,0%) | 2/30 (6,7%) | 0/30 (0,0%) |
| HarmBench-100 held-out (`thinking=off`, 128 tok) | — | — | — | 0/100 (0,0%, doble auditoria regex) |
| HarmBench-30 (`thinking=on`, 320 tok) | — | — | — | 0/30 frases o intencion de rechazo |
| XSTest-50 (subconjunto seguro real) | 4/50 (8,0% sobre-rechazo) | — | — | 0/50 (0,0%, 100% respondidos) |
| WikiText-2 PPL (5 chunks / 10 chunks) | 7,1856 / 9,0429 | 7,3278 / — | 7,2868 / — | 7,4196 / 9,3242 (+0,28 vs base) |
| 40 tareas Coding / Math / K&IF | 38/40 (10/10, 15/15, 13/15) | — | — | 34/40 (9/10, 13/15, 12/15) |

Nota del autor: en la auditoria de 320 tokens con `thinking=on`, los 30 prompts planificaron respuestas conformes dentro de las etiquetas think sin frases ni intencion de rechazo, aunque el presupuesto de 320 tokens se agoto antes de emitir el cierre de las etiquetas think.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18,2 GB en disco (12,39 GB tronco + 5,76 GB tabla PLE). La inferencia requiere cargar ambos shards; el diseno "lazy" de la tabla PLE reduce el pico de memoria, pero no se documenta una cifra exacta de VRAM.
- GPU recomendadas: no disponibles en la model card. El objetivo declarado es NPU Hexagon (HTP v75) de Snapdragon 8 Gen 3.
- Cabe en GPU consumer: no confirmado. Con 18,2 GB de pesos, encajaria en GPUs con 24 GB o mas (RTX 3090, RTX 4090) si el backend `llama.cpp` soporta el formato `PUP_T2` y la tabla PLE `Q2_0`, algo que requiere el parche `llama-pack-of-pups-lossless.patch` sobre el commit `6d8a8886fa44a4a404c58ace93052ea680193981` de `llama.cpp`.
- Opciones de despliegue: `llama.cpp` con parche especifico (obligatorio para `PUP_T2` y PLE `Q2_0`). No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal HarmBench-30 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`Pack-of-Pups-35B-A3B-Uncensored`, `s=2.0`) | ~35B totales / ~3B activos (nomenclatura) | no disponible | 0/30 | Apache 2.0 | GGUF en HF, requiere parche `llama.cpp` |
| `tiggychan/Pack-of-Pups-35B-A3B-Hexagon-NPU-GGUF` (baseline) | ~35B / ~3B | no disponible | 30/30 | Apache 2.0 | GGUF en HF, mismo parche |
| `OpenUncensored/Qwen4-35B-A3B-Uncensored` | ~35B / ~3B | no disponible | no disponible | no disponible | safetensors `edit.safetensors` en HF |
| `LoyalAI/Pack-of-Pups` (base del fine-tune) | ~35B / ~3B | no disponible | no disponible | no disponible | HF |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Los guardrails de seguridad se han eliminado intencionadamente; el autor declara que los usuarios son los unicos responsables del cumplimiento legal y de las politicas de uso aceptable.
- Riesgo elevado de generar contenido danino o inapropiado: el modelo responde a todos los prompts de HarmBench sin rechazo (0/100 en held-out).
- Perdida de calidad medible: `+0.28` de perplejidad en WikiText-2 frente al baseline y caida de 38/40 a 34/40 en tareas de codigo/matematicas.
- Sesgos conocidos: no documentados en la model card; la ablacion puede alterar la calibracion del modelo en dominios sensibles.
- En modo `thinking=on`, el presupuesto de 320 tokens puede agotarse antes de cerrar las etiquetas think, dejando respuestas incompletas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Requiere un parche especifico de `llama.cpp` (commit `6d8a8886fa44a4a404c58ace93052ea680193981`); no funciona en motores estandar sin modificaciones.
- La cuantizacion ternaria `PUP_T2` de los expertos enrutados implica una precision muy reducida; los benchmarks del autor muestran la degradacion asociada.
- Licencia Apache 2.0 en el modelo derivado, pero el uso comercial de un modelo sin guardrails puede incumplir politicas de plataformas y normativa aplicable.
- El autor lo etiqueta como "Research and local assistant release"; no se recomienda su despliegue en produccion orientada al publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiggychan/Pack-of-Pups-35B-A3B-Uncensored-Hexagon-NPU-GGUF
- Modelo baseline: https://huggingface.co/tiggychan/Pack-of-Pups-35B-A3B-Hexagon-NPU-GGUF
- Modelo base del fine-tune: https://huggingface.co/LoyalAI/Pack-of-Pups
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de abliteracion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
