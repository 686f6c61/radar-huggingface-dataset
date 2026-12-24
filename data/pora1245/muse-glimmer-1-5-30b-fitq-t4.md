# pora1245/Muse-Glimmer-1.5-30B-FITQ-t4

## Resumen
Muse-Glimmer-1.5-30B-FITQ-t4 es un checkpoint cuantizado (PTQ) del modelo `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario pora1245. Utiliza el formato propietario FITQ 1.0 con cuantización trellis `t4` en las matrices del decoder (416 matrices a 4,002 bpw) y `plain8` en el `lm_head` (8,002 bpw), manteniendo los embeddings en BF16 exacto (2,69 GB) en RAM del host. El objetivo es servir un modelo de 30B parámetros en GPUs de 16 GB de VRAM mediante el runtime HDLab Lightning junto con un drafter especulativo DFlash2.

El repositorio ocupa 16,627 GB en disco (15,485 GiB) con 13,934 GB de pesos activos en GPU (12,980 GiB, 4,205 bpw promedio). Está pensado para GPUs `sm_80`, `sm_86` y `sm_120` en Linux y Windows 11 nativo, con al menos 16 GB de RAM del host (32 GB recomendado). El checkpoint es solo texto: el encoder de visión ha sido omitido (`--vision omit`).

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar modelos de 30B con decodificación especulativa en hardware consumer de 16 GB, aunque depende de un stack de ejecución específico y poco habitual (HDLab Lightning + DFlash2) y las métricas publicadas son de verificación frente al BF16 base, no de benchmarks estándar de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada del `language_model` de Muse-Glimmer-1.5-30B; número de capas: 52 según la receta de calibración) |
| Parametros totales | ~30B (heredados del modelo base, no desglosados en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la verificación reporta pruebas de paridad con 20.160 tokens de KV y un sweep hasta 82,3K tokens de KV |
| Tipos de cuantizacion | FITQ 1.0: trellis `t4` (4,002 bpw) en decoder, `plain8` (8,002 bpw) en `lm_head`, embeddings BF16 exactos en RAM del host |
| Idiomas soportados | No disponible en la model card; el conjunto de evaluación incluye documentos en ja, de, es y pt |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`model.fitq`, TP=1 no sharded), librería `trellis` |

## Arquitectura y entrenamiento
El checkpoint se genera mediante cuantización post-entrenamiento (PTQ) con el algoritmo FITQ 1.0 aplicado a los pesos `language_model` del modelo base Muse-Glimmer-1.5-30B; el encoder de visión se excluye. La receta documentada usa `--single-node`, rotaciones `rot_in=512/4096`, `rot_out=128` en el trunk y `1` en el `lm_head`, redondeo `onesided` y un esquema `upstream` de `measured-eta/layer` con `lam=0.5` y `rho=0.25`. La calibración empleó 384 secuencias de 2.048 tokens en 7 dominios sin re-ejecuciones por truncamiento en 52 capas.

El artefacto contiene 836 tensores y 3.423.552 escalas FP16 finitas, distribuidos en 210 tensores exactos, 416 empaquetados `t4`, 1 `plain8` y 209 de signos. La verificación estructural pasa (`fitq verify PASS`, TP=1) con SHA-256 `b5e14725...` y `weights_sha256` `e4c4d492...`. No hay información sobre datos de entrenamiento del modelo base, RLHF/DPO ni innovaciones del runtime más allá del empaquetado FITQ y el uso de decodificación especulativa con DFlash2.

## Capacidades
- Generación de texto conversacional y completado autoregresivo (`pipeline_tag: text-generation`).
- Evaluado en dominios agentic, stem, structured, code, chat y multilingual, con mejor paridad frente a BF16 en agentic, stem y structured (KL medio inferior a 0,007) y mayor deriva en chat y multilingual.
- Capacidad de código y razonamiento matemático/científico inferida por la evaluación en los dominios `code` y `stem`, aunque sin benchmarks de tarea publicados.
- Decodificación especulativa mediante el drafter companion `Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2` (0,798 GiB, `mean_acc=9,500` a `C=1`).
- Soporte de KV cache cuantizada `RhtInt8Kv` en el runtime HDLab Lightning.
- No es multimodal: el encoder de visión fue omitido.
- No se documentan capacidades de tool calling, function calling ni uso de agentes más allá de la etiqueta del dominio de evaluación.

## Casos de uso
- Despliegue en estación de trabajo con RTX 5080 de 16 GB: el checkpoint activo ocupa 12,98 GiB y, combinado con HDLab Lightning (78-240 MiB de arena `F`) y el drafter DFlash2 (0,798 GiB), cabe en 16 GB de VRAM sin paging WDDM, alcanzando hasta 403,8 tok/s a `C=1` con 82,3K tokens de KV.
- Servicio de chat multiusuario de baja concurrencia: con `C=8` el runtime reporta 1.215,4 tok/s y 0 bytes de paging, adecuado para prototipos de asistente conversacional en entornos con una sola GPU consumer.
- Evaluación de modelos de 30B en máquinas sin GPUs de datacenter: permite ejecutar inferencia de un modelo de 30B en `sm_80`/`sm_86`/`sm_120` con al menos 16 GB de RAM del host para los embeddings BF16.
- Generación de código en local: el dominio `code` muestra KL medio de 0,0142 y top-1 de 97,6 % frente al BF16, por lo que el checkpoint es apto para autocompletado y generación de código en herramientas de desarrollo offline.
- Pipelines de texto estructurado (JSON, tablas): el dominio `structured` presenta KL medio de 0,0052 y top-1 de 98,9 %, lo que lo hace utilizable en extracción de datos y formateo controlado.
- Investigación sobre cuantización trellis y decodificación especulativa: el repositorio incluye métricas detalladas de KL forward/reverse, flips de alta confianza y paridad de logits que sirven como referencia reproducible para estudiar PTQ agresivo a ~4 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas publicadas son de fidelidad frente al modelo BF16 original en un conjunto de evaluación propio (`default_eval.jsonl.gz`, 24 documentos × 2.048 tokens, 23.893 tokens puntuados):

| Metrica | Valor `t4` |
|---|---|
| Forward KL medio (p95 / p99 / max) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| Forward KL macro (mediana / peor fila) | 0,0248 (0,0056 / 0,2003) |
| Reverse KL medio (macro) | 0,0311 (0,0244) |
| Top-1 match (macro por dominio) | 95,91 % (96,54 %) |
| Top-5 match | 99,67 % |
| Flips de alta confianza (p >= 0,90) | 0,088 % (11 / 12.478) |
| Perplejidad (original → cuantizado) | 3,252 → 3,253 (+0,05 %) |
| Razon quant/floor | 25,70x (floor BF16 0,001214) |

| Dominio | Docs | Tokens | KL medio | Top-1 | Flips HC | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| agentic | 4 | 1.674 | 0,0066 | 98,1 % | 0,000 % (0) | +0,14 % |
| stem | 4 | 4.804 | 0,0037 | 97,4 % | 0,000 % (0) | +0,16 % |
| structured | 4 | 3.499 | 0,0052 | 98,9 % | 0,073 % (2) | -0,00 % |
| code | 4 | 2.546 | 0,0142 | 97,6 % | 0,058 % (1) | -0,18 % |
| chat | 4 | 5.072 | 0,0679 | 93,5 % | 0,130 % (3) | -0,12 % |
| multilingual | 4 | 6.298 | 0,0504 | 93,9 % | 0,233 % (5) | +0,21 % |

Paridad de logits frente a BF16 con `RhtInt8Kv`: coseno de logits finales 0,99960271 y `Greedy8 8/8` (control con KV BF16: coseno 0,99961090, `Greedy8 8/8`, `B=1` 53,92 tok/s, `P=512` 96,38 ms, KV 20.160 tokens).

## Requisitos de hardware
- VRAM: 12,98 GiB de pesos activos en GPU; el total en disco es 15,485 GiB porque incluye los embeddings BF16 (2,69 GB) que se mantienen en RAM del host con `HDLAB_GLIMMER_HOST_EMBED=1`.
- GPU recomendadas: `sm_80` (A100), `sm_86` (RTX 3090/3080 16 GB y similares) y `sm_120` (RTX 5080). `sm_89` no probado según la model card.
- Cabe en GPU consumer de 16 GB: RTX 5080 16 GB probada en Windows 11 nativo; RTX 4080/4090 (`sm_89`) quedan como no verificadas.
- RAM del host: mínimo 16 GB, 32 GB recomendados por los embeddings BF16.
- Opciones de despliegue: exclusivamente HDLab Lightning (runtime propio, 0 llamadas cuBLAS/cuBLASLt, arena `F` de 78-240 MiB) con `RhtInt8Kv`; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: companion `DFlash2-FITQ-t2` de 0,798 GiB.
- Rendimiento medido (RTX 5080 16 GB, `C=1`, 82,3K KV): hasta 403,8 tok/s; `C=8`: 1.215,4 tok/s sin paging WDDM. Control BF16 `B=1`: 53,92 tok/s.

## Comparativa con modelos similares

| Variante | Metodo | Decoder | `lm_head` | Total activo | Embed |
|---|---|---:|---:|---:|---:|
| `INT4` oficial | QAT | 12,978 GB (4,126 bpw) | 0,693 GB (4,124 bpw) | 13,671 GB (4,126 bpw) | 0,693 GB (4 bits) |
| FITQ `t4` (este repo) | PTQ | 12,589 GB (4,002 bpw) | 1,345 GB (8,002 bpw) | 13,934 GB (4,205 bpw) | 2,690 GB (BF16, RAM host) |
| FITQ `t3` | PTQ | 9,443 GB (3,002 bpw) | 0,673 GB (4,002 bpw) | 10,116 GB (3,053 bpw) | 2,690 GB (BF16, RAM host) |

Frente al `INT4` oficial, la variante `t4` reduce el decoder en 0,389 GB pero usa un `lm_head` de 8 bits más grande (1,345 frente a 0,693 GB) y mueve los embeddings a BF16 en host RAM, con un total activo ligeramente superior (13,934 frente a 13,671 GB) a cambio de mayor fidelidad de fidelidad de salida. La variante `t3` reduce el peso activo a 10,116 GB a costa de 3,002 bpw en el decoder, aunque no se publican métricas de accuracy comparativas para `t3` en esta ficha.

## Limitaciones y advertencias
- El checkpoint es solo texto: no conserva el encoder de visión ni capacidades multimodales.
- La precisión es un 25,70x el suelo BF16 en KL; las desviaciones se concentran en `creative_prose` (KL 0,2003, 3 flips) y `multilingual_chat` (ja/de, KL 0,1139, 5 flips), con KL medio de 0,0679 en chat y 0,0504 en multilingual.
- Los números por dominio se basan en 4 documentos cada uno (menos de 8.192 tokens puntuados por dominio): son orientativos, no estadísticamente robustos.
- El conjunto de evaluación no incluye documentos en coreano; solo ja, de, es y pt.
- Licencia Apache 2.0, pero la dependencia del runtime HDLab Lightning (repositorio personal en GitHub) y del decodificador bueno DFlash2 limita la portabilidad y el soporte de producción.
- No PROBADO en `sm_89`; la textura de cuantización trellis `t4` requiere kernels específicos y no funciona en backends estándar.
- Riesgo de alucinación el inherente al modelo base de 30B; no se ha realizado evaluación de seguridad ni de sesgos del modelo base en esta ficha.
- Los embeddings BF16 en RAM del host añaden latencia y dependen de al menos 16 GB de RAM; con 32 GB se recomienda para evitar contención.
- Sin resultados de benchmarks estándar: no se puede comparar con otros modelos de 30B en tareas conocidas sin ejecutar las propias evaluaciones.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-t4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Benchmarks del runtime: https://github.com/pora1245/hdlab-Lightning/blob/main/docs/BENCHMARKS.md
- Drafter companion DFlash2-FITQ-t2: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
