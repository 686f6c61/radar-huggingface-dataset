# pora1245/Muse-Glimmer-1.5-30B-FITQ-t3

## Resumen

Muse-Glimmer-1.5-30B-FITQ-t3 es un checkpoint cuantizado en formato FITQ 1.0 (PTQ, post-training quantization) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `pora1245`. Se trata de una variante solo texto: se conservan únicamente los pesos de `language_model` y se excluye el codificador de visión del modelo original. La cuantización combina matrices de decodificador en trellis `t3` (3,002 bpw) con la cabeza `lm_head` en `t4` (4,002 bpw, LDLQ sobre la Hessiana de la cabeza) y mantiene `embed_tokens` en BF16 exacto, alojado en RAM del host en GPUs de 12/16 GB.

El objetivo declarado es servir un modelo de 30B de parámetros en GPUs de 12 GB de VRAM: los pesos activos ocupan 10,116 GB (9,424 GiB, 3,053 bpw de media) y el archivo `model.fitq` pesa 12,809 GB en disco. El autor recomienda emparejarlo con el runtime `HDLab Lightning`, que reserva una arena `F` de 78-240 MiB y evita cuBLAS/cuBLASLt, y con un drafter especulativo `DFlash2-FITQ-t2` de 0,798 GiB para alcanzar hasta 107.776 tokens de KV con `C=1..4` sin pérdida.

Su relevancia reside en que demuestra una ruta de cuantización extrema (≈3 bits por peso) con métricas de fidelidad verificadas frente al BF16 original: 92,26% de coincidencia top-1 macro y un aumento de perplejidad del 3,90% en un conjunto de evaluación propio de 24 documentos y 36.245 tokens válidos. Es un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base multimodal; este checkpoint conserva solo los pesos de `language_model`, sin codificador de visión) |
| Parametros totales | 30B (según nombre del modelo y base `Muse-Glimmer-1.5-30B`); número exacto de parámetros no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el runtime reporta capacidad de KV cache de 39.104 tokens sin drafter y 107.776 tokens con drafter `DFlash-2 t2-ldlq` en 12 GB |
| Tipos de cuantizacion | FITQ 1.0: decodificador `t3` trellis (3,002 bpw, 416 matrices), `lm_head` `t4` LDLQ (4,002 bpw), `embed_tokens` BF16 exacto; 836 tensores, 3.423.552 escalas FP16 |
| Idiomas soportados | No disponibles de forma explícita; el conjunto de evaluación propio incluye japonés, alemán, español y portugués (sin coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (FITQ 1.0, `TP=1`, sin sharding); tamaño en disco 12.809.093.184 bytes (12,809 GB / 11,929 GiB); SHA-256 `731b75b2...475f09` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal (`Muse-Glimmer-1.5-30B`) del que este checkpoint elimina el codificador de visión, por lo que la inferencia queda restringida a texto. La cuantización se realizó mediante la receta FITQ 1.0 en modo PTQ: `--single-node`, rotaciones `rot_in=512/4096` y `rot_out=128` en el tronco (1 en `lm_head`), redondeo `onesided`, propagación de error con `upstream={form: measured-eta/layer, lam: 0.5, rho: 0.25}`, calibración con 384 secuencias de 2.048 tokens procedentes de 7 dominios y 0 repeticiones por truncamiento a lo largo de 52 capas, con `--embedding exact` y `--vision omit`.

La verificación de integridad (`fitq verify PASS`, `TP=1`) está registrada en la model card, junto con las sumas SHA-256 de los pesos. El checkpoint compara su tamaño con el `INT4` oficial (QAT, 13,671 GB de pesos activos, 4,126 bpw) y con la variante `t4` del mismo autor (13,934 GB de pesos activos, 4,205 bpw): el `t3` reduce los pesos activos a 10,116 GB a costa de mayor error de cuantización. No se detalla la composición del dataset de entrenamiento original ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo (pipeline `text-generation`, tags `conversational`).
- Razonamiento y tareas de tipo STEM: el dominio `stem` del conjunto de evaluación muestra KL medio 0,0178 y 95,0% de coincidencia top-1.
- Generación y completado de código: dominio `code` con KL medio 0,0463, 95,2% de top-1 y 2,65% de aumento de perplejidad.
- Salidas estructuradas: dominio `structured` con KL medio 0,0176 y 97,3% de top-1.
- Flujos agénticos y de múltiples pasos: dominio `agentic` con 96,6% de top-1 y 0 inversiones de alta confianza; el tag `dflash` y el drafter recomiendan decodificación especulativa para estos flujos.
- Multilingüismo parcial: se evaluaron documentos en japonés, alemán, español y portugués (el coreano no está incluido).
- Solo texto: no hay soporte de visión en este checkpoint.
- Integración con el runtime `HDLab Lightning`: KV cache `RhtInt8Kv` activado por defecto, embeddings BF16 en RAM del host (`HDLAB_GLIMMER_HOST_EMBED=1`), grafo capturado (`HDLAB_GLIMMER_GRAPH=1`).
- Decodificación especulativa con los drafters `DFlash2-FITQ-t2` (12/16 GB) o `DFlash2-FITQ-t4` (24 GB+).

## Casos de uso

- Atención al cliente automatizada en GPU de 12 GB: con 39.104 tokens de KV cache sin drafter (y hasta 107.776 con el drafter `t2`), el modelo puede sostener conversaciones multi-turno y system prompts extensos en una sola RTX 3060 o RTX 4070. Hay que asumir la pérdida de calidad en chat multilingüe (aumento de perplejidad de 8,19% en el dominio multilingüe).
- Pipelines de generación de código en CI/CD: el dominio `code` conserva el 95,2% de coincidencia top-1 con solo 3 inversiones de alta confianza sobre 12.478, lo que permite automatizar revisiones, resúmenes de diffs o generación de tests con salidas estructuradas fiables.
- Agentes de múltiples pasos con tool calling: el dominio `agentic` no presenta inversiones de alta confianza y el formato FITQ permite servir el modelo con el runtime `HDLab Lightning`, que elimina las llamadas a cuBLAS y facilita despliegues en nodos de investigación con GPUs Ampere/Ada/Blackwell de 12 GB.
- Extracción y transformación de datos estructurados: el dominio `structured` (97,3% de top-1, 1,89% de aumento de perplejidad) lo hace apto para tareas de parseo, normalización de registros y generación de JSON validado.
- Investigación en compresión de modelos: las métricas de KL directa/inversa, coincidencia top-1/top-5 e inversiones de alta confianza frente al BF16 lo convierten en una referencia reproducible para estudiar el compromiso entre bits por peso y fidelidad.
- Evaluación comparativa de cuantizaciones en un mismo hardware: al compartir base con las variantes `INT4` oficial y `t4`, permite medir en una única GPU de 12 GB el impacto de bajar de 4 a 3 bits en el decodificador.
- Razonamiento técnico offline en estaciones de trabajo con 16 GB de RAM de host: los embeddings BF16 (2,690 GB) residen en RAM y solo 9,424 GiB de pesos activos ocupan VRAM.

## Benchmarks y rendimiento

Evaluación con `fitq eval` frente al modelo original en BF16 sobre el conjunto held-out `default_eval.jsonl.gz` (24 documentos × 2.048 tokens, 23.893 tokens puntuados / 36.245 válidos, máscara de asistente, 6 dominios, `activation_route: a8`, KV de referencia BF16):

| Metrica | t3 (este repo) | t4 (referencia) |
|---|---:|---:|
| KL directa media (p95 / p99 / max) | 0,0817 (0,2628 / 1,6212 / 12,2054) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| KL directa macro (mediana / peor fila) | 0,0652 (0,0230 / 0,4337) | 0,0248 (0,0056 / 0,2003) |
| KL inversa media (macro) | 0,0881 (0,0695) | 0,0311 (0,0244) |
| Suelo BF16 del profesor (`bs=1` vs `bs=16`) | 0,001214 (`quant/floor = 67,29x`) | 0,001214 (`quant/floor = 25,70x`) |
| Coincidencia top-1 (macro igualada por dominio) | 92,26% (93,45%) | 95,91% (96,54%) |
| Coincidencia top-5 | 99,15% | 99,67% |
| Inversiones de alta confianza (`p >= 0,90`) | 0,417% (52 / 12.478) | 0,088% (11 / 12.478) |
| Perplejidad (original → cuantizado) | 3,252 → 3,379 (+3,90%) | 3,252 → 3,253 (+0,05%) |

Desglose por dominio del `t3`:

| Dominio | Documentos | Tokens | KL media | Top-1 | Inversiones HC | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| `agentic` | 4 | 1.674 | 0,0186 | 96,6% | 0,000% (0) | +0,49% |
| `stem` | 4 | 4.804 | 0,0178 | 95,0% | 0,000% (0) | +0,78% |
| `structured` | 4 | 3.499 | 0,0176 | 97,3% | 0,037% (1) | +1,89% |
| `code` | 4 | 2.546 | 0,0463 | 95,2% | 0,173% (3) | +2,65% |
| `chat` | 4 | 5.072 | 0,1572 | 88,9% | 0,649% (15) | +4,88% |
| `multilingual` | 4 | 6.298 | 0,1363 | 87,7% | 1,539% (33) | +8,19% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores son métricas de fidelidad frente al BF16, no de capacidad absoluta. El autor advierte que cada dominio tiene menos de 8.192 tokens puntuados, por lo que los resultados son direccionales.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,424 GiB de pesos activos (o 10,22 GiB añadiendo el drafter `DFlash2-FITQ-t2` de 0,798 GiB). El autor recomienda reservar 1,0-4,0 GiB adicionales para el stack de PyTorch/vLLM típico, de ahí el objetivo de 12 GB.
- GPU recomendadas: soporte declarado en Linux y Windows 11 nativo, con `sm_80` (A100), `sm_86` (RTX 3090/3080) y `sm_120` (RTX 50xx); `sm_89` (RTX 4090/L4) sin probar. El caso objetivo declarado son GPUs de 12 GB.
- Cabe en GPU de consumo: sí, con 12 GB de VRAM usando `HDLab Lightning` (`RhtInt8Kv` por defecto, arena `F` de 78-240 MiB, 0 llamadas a cuBLAS/cuBLASLt) y los embeddings BF16 en RAM del host; requiere al menos 16 GB de RAM de host (32 GB recomendados) con `HDLAB_GLIMMER_HOST_EMBED=1`.
- Opciones de despliegue: el formato `model.fitq` no es GGUF ni safetensors, por lo que llama.cpp, Ollama y TGI no lo soportan por defecto; el autor recomienda `HDLab Lightning` (https://github.com/pora1245/hdlab-Lightning) y menciona vLLM en la estimación de overhead de runtime, sin confirmar compatibilidad nativa.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a `docs/BENCHMARKS.md` del repositorio de `HDLab Lightning` para barridos completos.

## Comparativa con modelos similares

| Modelo | Metodo | Decodificador | `lm_head` | Pesos activos | `embed_tokens` | Contexto KV en 12 GB |
|---|---|---:|---:|---:|---:|---|
| INT4 oficial (`Muse-Glimmer-1.5-30B`) | QAT (fixed) | 12,978 GB (4,126 bpw) | 0,693 GB (4,124 bpw) | 13,671 GB (4,126 bpw) | 0,693 GB (4-bit) | No disponible |
| FITQ `t4` (`embBF16-head8`) | PTQ | 12,589 GB (4,002 bpw) | 1,345 GB (8,002 bpw) | 13,934 GB (4,205 bpw) | 2,690 GB (BF16, RAM host) | No disponible |
| FITQ `t3` (este repo, `embBF16-head4`) | PTQ | 9,443 GB (3,002 bpw) | 0,673 GB (4,002 bpw) | 10,116 GB (3,053 bpw) | 2,690 GB (BF16, RAM host) | 39.104 tokens (107.776 con drafter t2) |

Frente a una cuantización GGUF estándar de 30B en Q4 (no disponible como dato verificado para este modelo base), la propuesta FITQ se diferencia por el uso de matrices trellis y codebooks de signos en lugar de bloques enteros, con verificación criptográfica y métricas KL publicadas. No se han publicado comparativas con otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información disponible.

## Limitaciones y advertencias

- Degradación concentrada en chat multilingüe: el dominio `multilingual` acumula 33 de las 52 inversiones de alta confianza y un aumento de perplejidad del 8,19%; el dominio `chat` suma 15 inversiones y 4,88%. El autor recomienda usar `t4` en GPUs de 16 GB o superiores si la calidad general o multilingüe es prioritaria.
- Solo texto: el codificador de visión del modelo base fue eliminado (`--vision omit`), por lo que cualquier caso de uso multimodal fallará.
- Evaluación limitada: 24 documentos en total, menos de 8.192 tokens puntuados por dominio, sin documentos en coreano; los resultados son direccionales y no sustituyen benchmarks estándar (no publicados).
- Riesgo de alucinación: inherente a un modelo de 30B cuantizado a ≈3 bits; la pérdida de fidelidad en la distribución de salida (KL media 0,0817, máximo 12,2054) puede amplificarse en tareas de razonamiento largo no cubiertas por la evaluación.
- Requisito de runtime específico: el archivo `.fitq` no es compatible con llama.cpp, Ollama ni GGUF; requiere `HDLab Lightning` o un soporte FITQ 1.0 propio. `sm_89` no está probado y `sm_120` se declara soportado sin detalle de rendimiento.
- Dependencia de memoria del host: con `HDLAB_GLIMMER_HOST_EMBED=1` hacen falta al menos 16 GB de RAM de host (32 GB recomendados); sin ese modo no está documentado el comportamiento en 12 GB de VRAM.
- Licencia: Apache-2.0 en este checkpoint; el uso comercial está permitido siempre que se conserve el aviso de licencia, pero las condiciones del modelo base (`meta-models/Muse-Glimmer-1.5-30B`) no se detallan en la información disponible y conviene verificarlas ya que Apache-2.0 puede imponer obligaciones de atribución.
- Madurez del artefacto: 0 descargas y 0 likes, creado el 20 de diciembre de 2026 y actualizado el 21 de diciembre de 2026; sin evidencia comunitaria de producción.
- Integridad: la model card incluye `SHA-256` del archivo y `weights_sha256`; conviene verificarlos antes de desplegar y comprobar `fitq verify PASS` en el entorno destino.

## Enlaces

- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-t3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter recomendado (12/16 GB): https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Drafter alternativo (24 GB+): https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Runtime Hdlab Lightning: https://github.com/pora1245/hdlab-Lightning
- Benchmarks completos del runtime (referenciados): `docs/BENCHMARKS.md` en el repositorio `pora1245/hdlab-Lightning`
