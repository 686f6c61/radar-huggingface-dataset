# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay

## Resumen
DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay es un overlay de pesos en formato `EXL3` (`mul1`, con `apply_out_scales=True`) de 4,8 GiB publicado por el usuario `zerozik`. No es un modelo completo, sino un conjunto de 2.484 tensores que se injertan sobre el checkpoint base cuantizado `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` (o su variante `Ablit`) para mejorar la precisión de cuantización de las matrices densas siempre activas.

El overlay sustituye 621 matrices densas (la cabeza `lm_head`, el drafter MTP `DSpark` y los expertos compartidos y proyecciones de atención de las capas 0 a 39) pasándolas de 4-6 bpw a 6-8 bpw, lo que reduce el error cuadrático medio normalizado (NMSE) de cuantización entre 4,74 y 14,69 veces por solo 467,5 MiB adicionales por rango en `TP=2`. Las capas `L10..35.attn.wo_b` (abliteración `drowzeys λ=3.5`) se preservan bit a bit.

Su relevancia es práctica: permite recuperar calidad en despliegues con cuantización agresiva de 2,9 bpw sobre 2× NVIDIA DGX Spark (GB10, `sm_121`), donde el margen de memoria por GPU es escaso, sin necesidad de reempaquetar el modelo completo ni reconstruir `exllamav3`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | heredada del modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1214`); no se detalla en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 (`mul1`, `apply_out_scales=True`), códigos de cuantización `0x83dcd12d`; ajuste selectivo por grupo entre 4 y 8 bpw (`K4/5/6` en el base, `K6/8` tras el overlay) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (overlay `exl3_high_iq_dense_head_mtp_k6_k8_mul1.safetensors`, 4,8 GiB, 2.484 tensores) |

## Arquitectura y entrenamiento
El overlay no introduce entrenamiento ni entrenamiento adicional: es una requantización selectiva realizada desde los pesos oficiales `deepseek-ai/DeepSeek-V4.1-Flash-1214` (cabeza en BF16 y capas densas en OCP MXFP8 `E4M3`/`UE8M0` con bloques 32×32), ejecutada en NVIDIA GB10 (`sm_121`) con `exllamav3 1.6.1`.

Las matrices afectadas son las siempre activas (no las rutadas a expertos dispersos), agrupadas en `head` (`lm_head`), `mtp` (drafter DSpark `mtp.0/1/2`), `shared` (`layers.0..39 ffn.shared_experts`) y `attn` (`layers.0..39` excepto `L10..35 attn.wo_b`). Cada una de las 621 matrices pasa controles matemáticos: verificación de reconstrucción EXL3 1:1 frente al stock, paridad de código de cuantización `.mul1` (`0x83dcd12d`), comprobación exacta de formas `.suh`/`.svh` y condición estricta `new_nmse < stock_nmse`. El autor documenta también que la cuantización de `L10..35 attn.wo_b` se deja intacta al 100% para no alterar la abliteración aplicada.

## Capacidades
- Hereda todas las capacidades del modelo base DeepSeek-V4.1-Flash-1214; la información proporcionada no detalla capacidades funcionales del base.
- El drafter MTP `DSpark` (`mtp.0/1/2`) se mejora a 6 bpw, lo que hace viable la decodificación especulativa con menor degradación.
- Mejora específica de la fidelidad de la cabeza de salida (`lm_head` a 8 bpw), relevante para calidad de generación.
- Sin datos sobre tool calling, agentes, visión, audio ni idiomas en la información disponible.
- Ajuste selectivo por grupos (`--groups head,mtp`, `head,mtp,shared`, `all`) para entornos con restricciones de RAM.

## Casos de uso
- Despliegue local en 2× NVIDIA DGX Spark (GB10): el overlay añade 467,5 MiB por rango con `TP=2`, dentro del margen de unos 9 GiB libres por rango, y eleva la calidad efectiva de un checkpoint de 2,9 bpw sin cambiar el resto del modelo.
- Servir un modelo cuantizado a 2,9 bpw con degradación reducida: al bajar el NMSE 4,74×–5,31× en atención y expertos compartidos y 9,56×–14,69× en cabeza y MTP, se recupera precisión en las matrices más sensibles sin subir el presupuesto general del checkpoint.
- Preservación de modelos abliterados: si se usa como base `zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit`, las capas `L10..35 attn.wo_b` quedan bit a bit intactas, por lo que el comportamiento de abliteración no se altera.
- Evaluación rápida de calidad con poco coste de memoria: el subconjunto `--groups head,mtp` (+146,2 MiB por rango) da una cabeza a 8 bpw y un drafter a 6 bpw, útil en máquinas con muy poca RAM libre.
- Inferencia con decodificación especulativa en ExLlamaV3: el drafter DSpark requantizado a 6 bpw con NMSE 14,69× menor permite usar MTP sin el coste de error del stock a 4 bpw.
- Reproducibilidad de cuantización: el repo incluye `quantize_high_iq_overlay.py`, que permite replicar el proceso en GB10 `sm_121` desde los pesos oficiales y verificar el NMSE por matriz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de fidelidad de cuantización:

| Grupo | Matrices (tensores) | Salto de bitwidth | NMSE stock | NMSE con overlay | Reducción NMSE | RAM extra (`TP=2`/rango) |
|---|---:|---|---:|---:|---:|---:|
| `head` (`lm_head`) | 1 (4) | 6,0 → 8,0 bpw (`K=8`) | 0,0006034 | 0,0000631 | 9,56× | +78,91 MiB |
| `mtp` (DSpark `0/1/2`) | 46 (184) | 4,0 → 6,0 bpw (`K=6`) | 0,0044597 | 0,0003035 | 14,69× | +67,31 MiB |
| `shared` (`L0..39 ffn.shared_experts`) | 120 (480) | 5,0 → 6,0 bpw (`K=6`) | 0,0014401 | 0,0003036 | 4,74× | +84,38 MiB |
| `attn` (`L0..39` sin `L10..35 wo_b`) | 454 (1.816) | 5,0 → 6,0 bpw (`K=6`) | 0,0016153 | 0,0003040 | 5,31× | +236,88 MiB |
| `L10..35 attn.wo_b` | 26 (104) | sin cambios (5,0 bpw) | — | — | preservado bit a bit | 0 MiB |
| Total (`--groups all`) | 621 (2.484) | `K4/5/6` → `K6/8 mul1` | — | — | 4,74×–14,69× | +467,47 MiB/rango |

## Requisitos de hardware
- Overlay de 4,8 GiB en disco; en `TP=2` suma +467,5 MiB de RAM por rango (subconjunto `head,mtp`: +146,2 MiB; `head,mtp,shared`: +230,6 MiB).
- Entorno objetivo del autor: 2× NVIDIA DGX Spark con GPU GB10 (`sm_121`) y `TensorFold v1.6.1+`, con unos 9 GiB libres por rango.
- No hay datos de VRAM total necesaria para el modelo base ni de mínimos en GPU consumer; el autor no documenta compatibilidad con RTX 4090 u otras arquitecturas.
- No cabe en los requisitos descritos para consumer GPU; solo se ha validado en GB10 con `exllamav3 1.6.1`.
- Despliegue: `exllamav3` (con `TensorFold v1.6.1+` para bitwidth nativo), mediante el toolkit `dsv41-1214-dgx-spark-toolkit`; no hay datos de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo se documentan tiempos de cuantización por matriz en el fichero de metadatos, sin publicar cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zerozik high-iq overlay (este) | no disponible (overlay de 2.484 tensores) | no disponible | EXL3 `mul1`, 6–8 bpw en matrices densas | MIT | HF, 0 descargas, 0 likes |
| `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` | no disponible | no disponible | EXL3 stock a 2,9 bpw | no disponible | HF (modelo base del overlay) |
| `zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit` | no disponible | no disponible | 2,9 bpw + abliteración | no disponible | HF (base compatible) |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | no disponible | no disponible | BF16 / MXFP8 | no disponible | HF (modelo original) |

No se dispone de benchmarks de tareas que permitan una comparativa de rendimiento frente a alternativas; la única comparación cuantificada es la del NMSE frente al checkpoint stock.

## Limitaciones y advertencias
- No es un modelo autónomo: requiere el checkpoint base `Mia-AiLab/...-2.9bpw` o el `Ablit`, y un injertado previo con `graft_high_iq_overlay.py`.
- Compatibilidad limitada: diseñado y verificado para GB10 (`sm_121`) con `exllamav3 1.6.1` y `TensorFold v1.6.1+`; en otros backends o GPUs no hay garantías.
- Tamaño y consumo: 4,8 GiB en disco y +467,5 MiB por rango en `TP=2`; en entornos con menos RAM hay que usar subconjuntos de `--groups`.
- Riesgo de inconsistencia si se combina con una base distinta de las dos documentadas, especialmente con abliteraciones diferentes en `layers.10..35.attn.wo_b`.
- Verificación obligatoria: debe comprobarse la SHA-256 del safetensors (`d583d3e8…1038ea`); la integración no es reversible sin el fichero original.
- No hay información sobre sesgos, idiomas, riesgo de alucinación ni restricciones de uso comercial más allá de la licencia MIT declarada en el repo; la licencia del modelo base no está confirmada en la información disponible.
- El citado resultado de búsqueda web recibido no es relevante ni fiable y no se incorpora a la ficha.

## Enlaces
- [Hugging Face: zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay](https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay)
- [Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw](https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw)
- [zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit](https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit)
- [Toolkit de despliegue en DGX Spark](https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit)
- [Repo del toolkit referido en la model card](https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit)
