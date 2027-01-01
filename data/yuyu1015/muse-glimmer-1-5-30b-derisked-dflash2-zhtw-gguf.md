# YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-GGUF es un *drafter* de decodificacion especulativa DFlash-2 en formato GGUF (Q4_K_M) para el modelo objetivo Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED, publicado por YuYu1015. No es un modelo generativo autonomo: se carga como modelo borrador (`--model-draft`) en `llama.cpp` junto al modelo objetivo para acelerar la inferencia mediante verificacion especulativa de tokens.

El borrador se ha destilado a parametros completos desde meta-models/Muse-Glimmer-1.5-30B-assistant (BF16) sobre trayectorias on-policy generadas por el modelo DERISKED, con especial enfasis en chino tradicional (zh-TW), codigo y flujos de agente con invocacion de herramientas. Incorpora una proteccion explicita de 13 tensores sensibles en BF16 sin perdida, que en una cuantizacion Q4_K_M convencional se degradarian y reducirian la tasa de aceptacion.

Su relevancia radica en que las modificaciones del modelo DERISKED (70 matrices en capas 13-47) intersectan 4 de las 5 capas objetivo del drafter DFlash-2, por lo que un borrador estandar habria perdido alineacion. El resultado mantiene salida bit-exacta en decoding voraz y mejora la tasa de aceptacion en dominios zh-TW y de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas, hidden=6656, block_size=16, selector_rank=256, selector_top_k=16) |
| Parametros totales | 2.772.159.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (32 tensores Q4_K, 4 Q6_K, 32 F32, 13 BF16 sin perdida) |
| Idiomas soportados | zh (chino tradicional, zh-TW), en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`dflash2-derisked-zhtw-full-Q4_K_M.gguf`, 1.956.033.120 bytes / 1,82 GiB) |

## Arquitectura y entrenamiento

El drafter emplea la arquitectura DFlash2DraftModel, con 5 capas, dimension oculta de 6656, bloque especulativo de 16 tokens y un mecanismo selector de rango 256 y top-k 16. Las capas objetivo de extraccion (`target_layer_ids`) son [1, 13, 25, 37, 49]. El fichero contiene 81 tensores: 32 Q4_K, 4 Q6_K, 32 normas/sesgos en F32 y 13 tensores protegidos en BF16 (`selector_hidden`, `selector_predecessor`, `selector_successor` y `blk.{0..4}.{attn,ffn}_conv_proj.weight`), verificados mediante `gguf.GGUFReader` en `audit/gguf_audit.json`.

El entrenamiento parte de un warm-start desde meta-models/Muse-Glimmer-1.5-30B-assistant (BF16, 81 tensores) y ajusta todos los parametros con AdamW8bit, lr=2.5e-5, 2 epocas (1.597 pasos de optimizador) y una perdida combinada de 0.5 x Top-64 Soft KL + 0.5 x Hard CE, con DPACE α=0.5 y selector estricto α=1.0. El dataset on-policy consta de 3.200 secuencias y 1.267.376 tokens generados por Muse-Glimmer-1.5-30B-DERISKED: 50% Q&A tecnico y prosa en zh-TW, 30% prompts de codigo en zh-TW, 15% trayectorias de agente/ingenieria inversa con invocacion de herramientas en zh-TW y 5% replay en ingles para evitar olvido. La metrica de selector en held-out paso de 2.74 a 3.01 en zh_tw, de 3.29 a 3.80 en codigo, de 2.00 a 2.82 en re_atem y de 3.58 a 3.82 en ingles.

## Capacidades

- Decodificacion especulativa para el modelo objetivo Muse-Glimmer-1.5-30B-DERISKED en `llama.cpp`; no funciona de forma autonoma.
- Aceleracion de generacion en chino tradicional (Q&A tecnico, prosa y codigo).
- Soporte de flujos de agente e invocacion de herramientas (etiquetas `atem:invoke`).
- Soporte de turnos multimodales con vision (benchmarks especificos en resolucion 256px).
- Salida sin perdida: la verificacion especulativa garantiza resultados identicos bit a bit en decoding voraz (temperature=0) respecto al drafter original.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos) y con el ecosistema `llama.cpp`.

## Casos de uso

- Inferencia local acelerada de Muse-Glimmer-1.5-30B-DERISKED en una unica GPU consumer: cargando este drafter con `--model-draft` y el objetivo en UD-IQ4_XS se obtienen entre 59 y 166 tok/s segun categoria en una RTX 3090, frente a un drafter sin destilar.
- Asistencia tecnica en chino tradicional: en Q&A tecnico zh-TW con temperature=0 el drafter sube la tasa de aceptacion del 14,53% al 15,72% y el throughput de 63,04 a 65,14 tok/s.
- Generacion de codigo en produccion en entornos zh-TW: en prompts de codigo, el throughput pasa de 84,50 a 85,94 tok/s con aceptacion del 25,59%, util para pipelines de generacion de codigo en `llama-server`.
- Agentes y herramientas: en trayectorias de ingenieria inversa e invocacion de herramientas, sube de 163,16 a 166,45 tok/s (aceptacion 66,77%), el caso con mayor rendimiento absoluto.
- Vision multimodal en baja resolucion: en turnos de vision a 256px con perfil `low` mejora un 5,20% (142,48 a 149,89 tok/s).
- Despliegue en nodos con poca memoria: el drafter ocupa 1,82 GiB en Q4_K_M y se suma al modelo objetivo, encajando en configuraciones de 24 GB o en plataformas TensorFold/DGX Spark mediante la variante NVFP4.
- Evaluacion de agentes con CPU/GPU mixta: al no requerir cuantizacion adicional con perdida de los tensores sensibles, se puede usar en entornos donde la precision de aceptacion penaliza la latencia.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3090 (24 GB) con `llama-server`, objetivo Muse-Glimmer-1.5-30B-DERISKED-UD-IQ4_XS.gguf, cache KV q8_0 (`cache_prompt: false`, `--spec-type draft-dflash --spec-draft-n-max 7`), comparando el drafter Q4_K_M estandar frente a este Q4_K_M destilado con BF16 protegido:

| Categoria | Stock Q4_K_M (tok/s / Acc%) | Destilado Q4_K_M (tok/s / Acc%) | Ganancia |
|---|---:|---:|---:|
| T=0 zh-TW Tech Q&A (n=768) | 63,04 (14,53%) | 65,14 (15,72%) | +3,34% (bit-exact) |
| T=0 zh-TW Prose (n=768) | 58,80 (12,84%) | 59,82 (13,33%) | +1,74% (bit-exact) |
| T=0 zh-TW Coding (n=1024) | 84,50 (24,74%) | 85,94 (25,59%) | +1,70% (bit-exact) |
| T=0 RE / Agent Tools (n=540) | 163,16 (65,10%) | 166,45 (66,77%) | +2,02% (bit-exact) |
| T=0 Vision 256px (med / low) | 124,80 / 142,48 | 125,34 / 149,89 | +0,43% / +5,20% |
| T=0,9 zh-TW Tech Q&A (3 semillas) | 64,22 (15,25%) | 66,21 (16,26%) | +3,10% |
| T=0,9 zh-TW Prose (3 semillas) | 51,57 (9,45%) | 51,53 (9,43%) | -0,08% (neutro) |
| T=0,9 zh-TW Coding (3 semillas) | 76,55 (21,11%) | 77,03 (21,36%) | +0,63% |
| T=0,9 RE / Agent Tools (3 semillas) | 158,57 (61,44%) | 163,29 (64,52%) | +2,97% |

Metricas internas de selector en held-out (tau de aceptacion): zh_tw 2,74 a 3,01; code 3,29 a 3,80; re_atem 2,00 a 2,82; en 3,58 a 3,82. No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo borrador.

## Requisitos de hardware

- VRAM del drafter: 1,82 GiB en Q4_K_M, a sumar al modelo objetivo de 30B (en UD-IQ4_XS con KV q8_0). En una RTX 3090 de 24 GB se midieron entre 59 y 166 tok/s con este drafter.
- GPU recomendadas: RTX 3090 (configuracion medida); modelos de 24 GB o superiores compatibles con `llama.cpp`; DGX Spark mediante la variante NVFP4 (TensorFold/W4A16).
- Cabe en GPU consumer de 24 GB junto al objetivo cuantizado en IQ4_XS y KV en q8_0; el margen para contextos largos depende de la configuracion del objetivo.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--model-draft`, `--spec-type draft-dflash`, `--spec-draft-n-max 7`, `-ngl 99`, `--flash-attn on`) y la variante NVFP4 para TensorFold/DGX Spark.
- Latencia y throughput: estimados a partir de los datos del autor en una RTX 3090, 51 a 166 tok/s segun categoria y temperatura; en decoding voraz la salida es bit-exacta respecto al drafter original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter (YuYu1015, Q4_K_M) | 2,77B (13 tensores BF16) | no disponible | 59-166 tok/s en RTX 3090 segun categoria | Apache 2.0 | HF, GGUF |
| Drafter stock Q4_K_M (sin destilar, sin proteccion) | no disponible | no disponible | 58,80-163,16 tok/s (base comparativa) | Apache 2.0 | HF, GGUF |
| Variante W4A16_NVFP4 (`TensorFold` / DGX Spark) | no disponible | no disponible | no disponible (pensada para DGX Spark) | Apache 2.0 | HF (YuYu1015) |
| Modelo objetivo Muse-Glimmer-1.5-30B-DERISKED | 30B | no disponible | no disponible (modelo generativo) | no disponible en la informacion | HF |

## Limitaciones y advertencias

- No puede ejecutarse de forma autonoma: requiere el modelo objetivo Muse-Glimmer-1.5-30B-DERISKED y la flag `--model-draft`.
- Es un drafter especulativo; la calidad de salida depende del modelo objetivo, no de este fichero.
- La ganancia es moderada frente a un drafter estandar (entre -0,08% y +5,20% en los benchmarks del autor), salvo en vision a baja resolucion y en agentes con temperature=0,9.
- El dataset de destilacion esta dominado por chino tradicional (95% combinado con codigo y agentes); no hay datos de rendimiento en otros idiomas distintos de zh-TW e ingles.
- Riesgo de alucinacion: no aplica de forma directa, pero una baja tasa de aceptacion incrementa la latencia sin mejorar la correccion.
- La licencia Apache 2.0 cubre este fichero; el modelo objetivo y la base tienen sus propias condiciones, que no se detallan en la informacion disponible.
- No se proporciona longitud de contexto ni numero de tokens por paso tabulado; las mediciones del autor usan `cache_prompt: false`, por lo que el rendimiento con cache activa puede variar.
- Los benchmarks corresponden a una sola GPU (RTX 3090) y a configuraciones especificas; no hay garantia de extrapolacion a otros modelos de GPU o a otros backends distintos de `llama.cpp`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-GGUF
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante NVFP4: https://huggingface.co/YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-NVFP4
- Apoyo al autor: https://ko-fi.com/whes1015
