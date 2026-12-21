# pora1245/Muse-Glimmer-1.5-30B-FITQ-t3

## Resumen

Muse-Glimmer-1.5-30B-FITQ-t3 es un checkpoint cuantizado en formato FITQ 1.0 del modelo de lenguaje meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario pora1245. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo texto que excluye el codificador de vision del modelo original y reduce el peso activo en GPU a 9,424 GiB (10,116 GB), con un promedio de 3,053 bits por peso, pensada para ejecutarse en GPUs de 12 GB de VRAM.

La relevancia de esta ficha radica en que demuestra una via practica para servir un modelo de 30.000 millones de parametros en hardware de consumo mediante cuantizacion trellis (`t3` en las 416 matrices del decodificador, `t4` en `lm_head`) combinada con el runtime HDLab Lightning, que anade solo 200-350 MiB de sobrecarga de GPU. El checkpoint incluye los embeddings en BF16 exacto (2,505 GiB) mantenidos en RAM del host, y admite un drafter DFlash-2 opcional para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de 52 capas, segun la receta de calibracion), solo texto |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 39.104 tokens KV sin drafter; 107.776 tokens KV con drafter DFlash-2 t2-ldlq en 12 GB |
| Tipos de cuantizacion | FITQ 1.0: `t3` trellis en decodificador (3,002 bpw), `t4` en `lm_head` (4,002 bpw), embeddings BF16 exactos |
| Idiomas soportados | no disponible (el conjunto de evaluacion incluye ja, de, es, pt; sin coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | FITQ 1.0 (`model.fitq`, no shardeado, TP=1) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion PTQ del checkpoint meta-models/Muse-Glimmer-1.5-30B, que conserva unicamente los pesos del `language_model` y omite el codificador de vision. La cuantizacion emplea el metodo FITQ 1.0 con rotaciones `rot_in=512/4096`, `rot_out=128` en el tronco y `1` en `lm_head`, redondeo onesided y una calibracion de 384 x 2.048 tokens sobre 7 dominios sin reejecuciones por truncamiento en 52 capas. El decodificador usa cuantizacion trellis `t3` (416 matrices, 3,002 bpw) y la cabeza de salida `t4` con LDLQ sobre la matriz Hessiana de la cabeza (4,002 bpw).

El artefacto ocupa 12.809.093.184 bytes (12,809 GB) en disco, de los cuales 10,116 GB (9,424 GiB) son pesos activos en GPU y 2,505 GiB corresponden a `embed_tokens` en BF16 exacto que se mantiene en RAM del host en GPUs de 12/16 GB. Contiene 836 tensores y 3.423.552 escalas FP16 finitas, con verificacion `fitq verify PASS` en TP=1. No se dispone de informacion sobre el dataset de preentrenamiento original ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y tareas STEM: el dominio `stem` de la evaluacion muestra 95,0% de coincidencia top-1 y 0 flips de alta confianza.
- Generacion de codigo: 95,2% top-1 en el dominio `code`, con 3 flips de alta confianza sobre 12.478.
- Salidas estructuradas: 97,3% top-1 en el dominio `structured`.
- Flujos agenticos: 96,6% top-1 y 0 flips de alta confianza en `agentic`.
- Capacidades multilingues: el conjunto de evaluacion cubre ja, de, es y pt, aunque con mayor degradacion (+8,19% de perplejidad).
- Decodificacion especulativa mediante el drafter DFlash-2 opcional (t2 o t4).
- No incluye vision: el codificador de vision del modelo base fue excluido.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 39.104 tokens de contexto KV en 12 GB de VRAM, suficiente para historiales largos de soporte sin drafter.
- Generacion de codigo en produccion: con 95,2% de coincidencia top-1 en el dominio `code`, es adecuado para autocompletado y generacion de funciones en entornos con GPUs de 12 GB, siempre que se acepte una degradacion moderada frente a BF16.
- Agentes y automatizacion de tareas: el dominio `agentic` mantiene 0 flips de alta confianza, lo que lo hace viable para pipelines de razonamiento multi-paso y llamadas a herramientas en servidores modestos.
- Extraccion de datos estructurados: el 97,3% de top-1 en `structured` permite usarlo para parseo de documentos, generacion de JSON y validacion de esquemas en entornos de bajo presupuesto.
- Asistencia STEM en local: con 95,0% de top-1 en `stem`, puede servir como tutor o asistente tecnico en estaciones de trabajo con RTX 3060 de 12 GB o similares.
- Decodificacion especulativa de alto rendimiento: combinado con el drafter DFlash-2 t2, alcanza 107.776 tokens KV y decodificacion lossless con C=1..4, util para servir cargas concurrentes en 12 GB.
- Prototipado e investigacion: al ser un checkpoint PTQ verificable (SHA-256 y `fitq verify PASS`), sirve para estudiar el impacto de la cuantizacion trellis en modelos de 30B sin acceso a hardware de datacenter.

## Benchmarks y rendimiento

Evaluacion con `fitq eval` frente a meta-models/Muse-Glimmer-1.5-30B en BF16 sobre el conjunto retenido `default_eval.jsonl.gz` (24 documentos x 2.048 tokens, 23.893 tokens puntuados de 36.245 validos, 6 dominios):

| Metrica | t3 (este repo) | t4 (referencia) |
|---|---:|---:|
| Forward KL media (p95 / p99 / max) | 0,0817 (0,2628 / 1,6212 / 12,2054) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| Forward KL macro (mediana / peor fila) | 0,0652 (0,0230 / 0,4337) | 0,0248 (0,0056 / 0,2003) |
| Reverse KL media (macro) | 0,0881 (0,0695) | 0,0311 (0,0244) |
| Suelo BF16 del profesor | 0,001214 (ratio 67,29x) | 0,001214 (ratio 25,70x) |
| Coincidencia top-1 (macro por dominio) | 92,26% (93,45%) | 95,91% (96,54%) |
| Coincidencia top-5 | 99,15% | 99,67% |
| Flips de alta confianza (p >= 0,90) | 0,417% (52/12.478) | 0,088% (11/12.478) |
| Perplejidad (orig -> quant) | 3,252 -> 3,379 (+3,90%) | 3,252 -> 3,253 (+0,05%) |

Desglose por dominio para `t3`:

| Dominio | Docs | Tokens | KL media | Top-1 | Flips HC | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| `agentic` | 4 | 1.674 | 0,0186 | 96,6% | 0,000% (0) | +0,49% |
| `stem` | 4 | 4.804 | 0,0178 | 95,0% | 0,000% (0) | +0,78% |
| `structured` | 4 | 3.499 | 0,0176 | 97,3% | 0,037% (1) | +1,89% |
| `code` | 4 | 2.546 | 0,0463 | 95,2% | 0,173% (3) | +2,65% |
| `chat` | 4 | 5.072 | 0,1572 | 88,9% | 0,649% (15) | +4,88% |
| `multilingual` | 4 | 6.298 | 0,1363 | 87,7% | 1,539% (33) | +8,19% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,424 GiB de pesos activos en GPU (10,116 GB), mas 200-350 MiB de sobrecarga del runtime HDLab Lightning con `RhtInt8Kv` activado por defecto; los embeddings BF16 (2,505 GiB) residen en RAM del host.
- Con drafter DFlash-2 t2: 10,22 GiB de pesos activos en GPU (0,798 GiB adicionales).
- GPU recomendadas: arquitecturas `sm_80` (A100), `sm_86` (RTX 3090) y `sm_120` (RTX 50xx); `sm_89` (RTX 4090) no probada.
- Cabe en GPU de consumo de 12 GB (por diseno) y en 16 GB con mayor margen; para 24 GB o mas existe el drafter alternativo DFlash-2 t4 (1,393 GiB).
- RAM del host: minimo 16 GB, recomendado 32 GB cuando `HDLAB_GLIMMER_HOST_EMBED=1`.
- Despliegue: runtime HDLab Lightning (repositorio github.com/pora1245/hdlab-lightning), con `HDLAB_GLIMMER_HOST_EMBED=1` y `HDLAB_GLIMMER_GRAPH=1`; formato `model.fitq` no shardeado (TP=1), por lo que no es compatible directamente con vLLM, llama.cpp u Ollama sin conversion.
- Latencia y throughput: la model card menciona medidas con `P=16` en decodificacion en regimen estable y `P=512` para TTFT de prefill, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Variante | Metodo | Decodificador | `lm_head` | Total activo | Embeddings |
|---|---|---:|---:|---:|---:|
| Oficial INT4 | QAT (fijo) | 12,978 GB (4,126 bpw) | 0,693 GB (4,124 bpw) | 13,671 GB (4,126 bpw) | 0,693 GB (4 bits) |
| FITQ t4 (embBF16-head8) | PTQ | 12,589 GB (4,002 bpw) | 1,345 GB (8,002 bpw) | 13,934 GB (4,205 bpw) | 2,690 GB (BF16, RAM host) |
| FITQ t3 (este repo) | PTQ | 9,443 GB (3,002 bpw) | 0,673 GB (4,002 bpw) | 10,116 GB (3,053 bpw) | 2,690 GB (BF16, RAM host) |

Frente al checkpoint QAT oficial en INT4, la variante `t3` reduce el peso activo un 26% (10,116 GB frente a 13,671 GB) a costa de una mayor degradacion en perplejidad (+3,90% frente a +0,05% en `t4`). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion notable en chat y multilingue: +4,88% de perplejidad en `chat` y +8,19% en `multilingual`, con 33 de los 52 flips de alta confianza concentrados en este ultimo dominio.
- El conjunto de evaluacion es direccional: cada dominio tiene menos de 8.192 tokens puntuados y no incluye documentos en coreano (solo ja, de, es y pt).
- El codificador de vision del modelo base fue excluido, por lo que no hay capacidades multimodales.
- Requiere el runtime propietario HDLab Lightning; el formato `model.fitq` no es estandar y no se carga en vLLM, llama.cpp, TGI u Ollama sin conversion.
- Arquitectura `sm_89` (RTX 4090) sin probar; el soporte se limita a `sm_80`, `sm_86` y `sm_120`.
- Necesita al menos 16 GB de RAM de host (32 GB recomendados) por los embeddings BF16 en RAM.
- Licencia apache-2.0: permite uso comercial, pero el modelo base es de terceros (meta-models) y conviene verificar sus terminos adicionales.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 30B cuantizado a 3 bpw; no se han publicado evaluaciones de seguridad ni de sesgo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-t3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2-FITQ-t2: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Drafter DFlash2-FITQ-t4: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-lightning
