# RumiaChannel/HHSA-Research

## Resumen

HHSA-Research es un repositorio de artefactos de investigación del proyecto HHSA (Rumia-Channel/HHSA), publicado por RumiaChannel en Hugging Face. No se trata de un modelo generativo completo listo para uso general, sino de un paquete que reúne checkpoints de un Indexer de atención dispersa (micro-bloques con rango r=4), corpus reconstruidos con verificación SHA (dev y train, con el conjunto sealed_test excluido), registros formales de evaluación, diagnósticos causales y parches de código. El trabajo se realizó sobre un backbone congelado Qwen/Qwen3.5-9B-Base en una NVIDIA H100 de 80 GB.

Los artefactos documentan mejoras en decodificación dispersa de contexto largo: implementación de Split-K=16 en BF16 con Triton, evaluación formal a 64K y 128K sobre libros PG-19 y pruebas de Needle, y un análisis de atribución causal por capas. El objetivo es reducir el coste del KV cache y acelerar el decode en ventanas de 64K y 128K con pérdidas de calidad acotadas (ΔNLL formal medido), algo relevante para despliegues de inferencia a gran escala con contextos muy largos en hardware H100.

El repositorio ocupa 4,5 GB, fue creado el 20 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Indexer de atención dispersa sobre backbone congelado Qwen/Qwen3.5-9B-Base (r=4 micro-bloques); también soporta Gemma 4 con attention_k_eq_v y head_dim 512 |
| Parametros totales | no disponible (el repo no documenta el conteo total; cada checkpoint `indexer.pt` pesa ~84,4 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | 8K a 128K (evaluado formalmente a 64K y 128K sobre PG-19) |
| Tipos de cuantizacion | No se detalla cuantización del modelo; el backend cuantizado Kivi shared-projection KV cache es compatible con el pipeline. Split-K opera en BF16 |
| Idiomas soportados | no disponible (los corpus de recall_grid_v2 cubren en/ja) |
| Licencia | MIT |
| Formato de pesos | `indexer.pt` (PyTorch) junto con parches git y código fuente en `code_updates/` |

## Arquitectura y entrenamiento

El sistema implementa atención dispersa mediante un Indexer entrenado sobre un backbone congelado Qwen3.5-9B-Base. Los checkpoints conservan únicamente el Indexer (`r=4`), con un tamaño de ~84,4 MB por fichero `indexer.pt`, y el backbone no se modifica durante el entrenamiento. Se han publicado varias ramas: `r2_qwen35_9b_5m_s42`, `arm3_s0_to_s3_h100`, `arm8a_64k128k_ranking_h100` y `arm8c_64k128k_output_h100`, cada una con checkpoints por etapa (`stage0_L65536`, `stage1_L131072`, etc.) y un libro SHA-256 para verificación de integridad.

La innovación técnica principal es la decodificación dispersa con Split-K=16 BF16 en Triton (`triton_sparse_static_decode`) con 256 CTAs en H100, que sustituye el `split_k=False` original (16 CTAs, 12% de ocupación SM). El backend respeta `NUM_SPLITS=16` con FlashDecoding de workspace estático, diferencial máximo en FP32 ≤ 4.47e-8, seguro ante NaN y capturable en CUDA Graph. Se añade distillación de salida con atención consciente del valor (`arm8c`, lambda_output=1.0, 44 pasos) y un mecanismo de rank/rerank en L11/L23. Para Gemma 4 se corrigió el parámetro `scaling=1.0` de `d512_kivi_shared_kv_sparse_decode`, que estaba fijado a 1/sqrt(512). La verificación completa en H100 registra 88 pruebas superadas en 20,71 s.

## Capacidades

- Atención dispersa a contexto largo (8K a 128K) sobre backbones congelados Qwen3.5-9B-Base y Gemma 4.
- Reducción selectiva del KV cache con selección top-K (K=4K, 8K, 16K, 32K) y política adaptativa por capas (`meanK` variable, p. ej. L7/L11 a 16K, resto 8K o 16K).
- Decodificación incremental con `KiviSharedProjectionKVCache.append_shared_proj_token()` y `reset()`, bit-exacta (`atol=0.0`) frente a prefill completo.
- Soporte de Split-K=16 en BF16 con captura CUDA Graph para decode.
- Compatibilidad con Gemma 4 en modo `attention_k_eq_v=True` y `global_head_dim=512`.
- Evaluación formal sobre PG-19 (libros dev) y pruebas Needle de 15 ensayos.
- Corpus reconstruidos y verificados por SHA-256 (`eval_corpus_v1`, `train_corpus_v1`, `train_corpus_v2`, `recall_grid_v2`, `pg19_long_v1/dev.jsonl`).
- Diagnósticos causales por capa (knockout de una capa densa) y distillación de salida consciente del valor.

## Casos de uso

- Investigación en atención dispersa: reproducir los experimentos de las gates 8B-L4 y 8B-L5 sobre Qwen3.5-9B-Base congelado usando los checkpoints `arm8a` y los corpus verificación SHA, y validar los números publicados de ΔNLL y Needle.
- Evaluación de políticas de presupuesto KV: comparar configuraciones K uniforme (K=4K, 8K, 16K, 32K) y adaptativas por capas (p. ej. `meanK=10.240` a 64K o `meanK=24.576` a 128K) sobre libros PG-19, midiendo el compromiso calidad-coste con ΔNLL y bootstrap CI.
- Integración en pipelines de inferencia de contexto largo en H100: usar el parche `hhsa_lor_h100_20261220.patch` y `StaticFusedSparseBackend` con Split-K=16 para reducir el TPOT en decode, consiguiendo según el repo hasta 1,32x–2,26x frente a la versión sin split y 1,04x–1,19x frente a Dense según K y longitud.
- Benchmark de latencia y throughput: reproducir los benchmarks de TPOT a L=131.072 usando `runs/` con gráficas de Matplotlib para justificar decisiones de arquitectura en entornos de investigación.
- Diagnóstico de cuellos de botella por capa: aplicar el knockout causal denso en L7, L11, L27 o L31 para identificar qué capas dominan el error de calidad en 64K y 128K y guiar políticas adaptativas.
- Desarrollo de soporte Gemma 4 con KV compartido: reutilizar la corrección `scaling=1.0` y `KiviSharedProjectionKVCache` en modelos con `attention_k_eq_v=True` y `global_head_dim=512`.
- Corpus de evaluación propio: emplear `recall_grid_v2` (8K–128K en en/ja) y `pg19_long_v1/dev.jsonl` como conjuntos de referencia para validar nuevas técnicas de sparse attention.
- Formación y reproducibilidad: usar los checkpoints con ledger SHA-256 y el código fuente actualizado para replicar experimentos en fase 8B/8C sobre H100.

## Benchmarks y rendimiento

| Configuracion | ΔNLL | CI 95% bootstrap | Needle | TPOT | Comparativa |
|---|---|---|---|---|---|
| 64K, `arm8a` adaptativo `meanK=10.240`, Split-K=16 | -0,001155 | [-0,030729, +0,028086] | 15/15 | 10,90 ms/tok | Dense 10,70 ms (1,77x frente a unsplit 19,29 ms); `formal_gate_passed = True` |
| 128K, `arm8a` K=32.768/C=131.072 (25%), L11/L23 rerank, Split-K=16 | +0,017524 | [+0,0048, +0,0339] | 15/15 | 11,91 ms/tok | Dense 12,37 ms (1,04x más rápido) |
| 128K, `arm8a` adaptativo `meanK=24.576`, Split-K=16 | +0,024218 | [+0,0048, +0,0437] | 15/15 | 11,55 ms/tok | Dense 12,34 ms (1,07x más rápido) |
| L=131.072, K=4.096, CUDA Graph TPOT | no disponible | no disponible | no disponible | 10,39 ms/tok | Dense 12,34 ms (1,19x vs Dense; 1,32x vs unsplit 13,69) |
| L=131.072, K=8.192 | no disponible | no disponible | no disponible | 10,80 ms/tok | Dense 12,34 ms (1,14x vs Dense; 1,62x vs unsplit 17,47) |
| L=131.072, K=16.384 | no disponible | no disponible | no disponible | 11,22 ms/tok | Dense 12,34 ms (1,10x vs Dense; 2,19x vs unsplit 24,63) |
| L=131.072, adaptativo `meanK=16.9K` | no disponible | no disponible | no disponible | 11,03 ms/tok | Dense 12,34 ms (1,12x vs Dense; 2,26x vs unsplit 24,86) |

Otros resultados cualitativos documentados: la distillación de salida consciente del valor (`arm8c`) mejora 64K Uniform K8192 de +0,0422 a +0,0346 (book004: de +0,0912 a +0,0559). La restricción `--leader-rel-dist-clamp 7:8192` (commit `aedacc9`) empeoró el ΔNLL a 128K para K≥4096 de +0,0518 a +0,0703 (resultado negativo verificado). El hotspot de 64K Book 001 (+0,384) se elimina haciendo densas L7 (-0,389) o L11 (-0,412); el de 128K Book 002 (+0,107) se debe en un 55% a L27 (-0,058, Oracle AMR@8K = 0,722).

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Los experimentos se ejecutaron en una NVIDIA H100 de 80 GB.
- GPU recomendadas: NVIDIA H100 80 GB (hardware de referencia de los benchmarks). No se documentan resultados en A100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: no disponible. Con backbone Qwen3.5-9B-Base y contexto 128K es previsible que no quepa en GPU de consumo, pero no se aporta medición.
- Opciones de despliegue: uso del código del repo HHSA (`StaticFusedSparseBackend`, `triton_sparse_static_decode`, `Phase8CAdapterBackend`), captura con CUDA Graph. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TPOT documentado para L=131.072 con CUDA Graph en H100: Dense 12,34 ms/tok; con Split-K=16 y distintos K/adaptativos entre 10,39 y 11,22 ms/tok (ver tabla de benchmarks). Verificación completa en H100: 88 tests en 20,71 s.

## Comparativa con modelos similares

| Modelo / artefacto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HHSA-Research (RumiaChannel) | no disponible (checkpoints Indexer ~84,4 MB c/u) | 8K–128K | ΔNLL y TPOT en tablas anteriores | MIT | Hugging Face |
| Qwen/Qwen3.5-9B-Base (backbone congelado) | 9B (según el nombre; no confirmado en el repo) | no disponible | Referencia Dense: TPOT 12,34 ms/tok a L=131.072 en H100 | no disponible | Hugging Face |
| Gemma 4 (backend soportado con `attention_k_eq_v=True`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras técnicas de sparse attention para contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un repositorio de artefactos de investigación, no un modelo listo para producción: no incluye pipeline de inferencia estándar (`pipeline: no disponible`) ni pesos de backbone completos.
- El backbone se mantiene congelado (Qwen/Qwen3.5-9B-Base en el commit 68c46c4b...); requiere descargar y alinear el backbone por separado.
- Los resultados de calidad se acotan a lo medido: 64K (9 libros PG-19 dev, 15 ensayos Needle) y 128K (4 libros dev, 15 ensayos). El conjunto sealed_test no se ha tocado, por lo que no hay cifras de test.
- El error a 128K en la configuración uniforme K32K y adaptativa es positivo (ΔNLL entre +0,0175 y +0,0242) con intervalos de confianza que no excluyen el 0; la calidad degrada ligeramente en la distribución evaluada.
- La configuración `--leader-rel-dist-clamp 7:8192` (commit `aedacc9`) perjudicó 128K (ΔNLL de +0,0518 a +0,0703) y no debe usarse en producción.
- El `scaling=1.0` de Gemma 4 estaba mal fijado a 1/sqrt(512); solo está corregido en `d512_kivi_shared_kv_sparse_decode`.
- La cobertura idiomática se limita a en/ja en los corpus de recall_grid_v2; no hay indicaciones de cobertura multilingüe adicional.
- Licencia MIT: permite uso comercial, pero al tratarse de artefactos de investigación sin SLA, cualquier uso en producción debe validarse internamente.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, pero al usar un backbone LLM de 9B siguen presentes los habituales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/RumiaChannel/HHSA-Research
- Repositorio GitHub del proyecto: https://github.com/Rumia-Channel/HHSA (HEAD de referencia `aedacc9`)
- Backbone referenciado en la model card: Qwen/Qwen3.5-9B-Base (commit 68c46c4b...)
- Parche y código fuente: `code_updates/hhsa_lor_h100_20261220.patch` y ficheros de `code_updates/` dentro del repo de Hugging Face
- Figuras: `figures/fig1_h100_splitk_and_pareto.png` y `figures/fig2_8layer_causal_knockout.png` dentro del repo de Hugging Face
- Papel o preprint: no disponible
- Blog o demo: no disponible
