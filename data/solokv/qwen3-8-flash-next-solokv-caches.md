# solokv/Qwen3.8-Flash-Next-SoloKV-Caches

## Resumen

SoloKV Caches para Qwen3.8-Flash-Next es un conjunto de pesos de proyección KV calibrados que se montan sobre el modelo base `Qwen/Qwen3.8-Flash-Next` (125B-A5B, 48 capas) sin modificar ninguno de sus pesos originales. Lo desarrolla el usuario `solokv` (repositorio SoloKV de Alexios-M) y se basa en el método DELOS (Depth-Independent KV Caching for Pretrained Language Models), que colapsa las 12 capas de atención completa QSA en una única ranura compartida de caché KV.

El problema que resuelve es el coste de memoria de la caché KV en contextos largos: en lugar de mantener 12 cachés independientes a lo largo de 256K tokens, el modelo solo necesita una, reduciendo el consumo de VRAM de atención declarado. Es relevante porque permite servir el modelo base en configuraciones de memoria ajustada con overlays de solo 0,6 GB y sin reentrenar ni reescribir el checkpoint.

Los pesos se publican en safetensors (para vLLM 0.36+) y en GGUF como sidecars para llama.cpp, en cuatro precisiones (bf16, fp8, int4 y extreme), lo que cubre tanto despliegues en GPU con PyTorch como en CPU o GPU consumer con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención QSA (Quick/Shared Attention) combinadas con proyección KV compartida entre capas (DELOS); overlay de pesos, no un modelo completo |
| Parametros totales | No disponible (los pesos de solo-proyección no declaran recuento; el modelo base se describe como 125B-A5B) |
| Parametros activos | No disponible para el overlay; el modelo base es MoE 125B-A5B según la model card |
| Longitud de contexto | Hasta 262 144 tokens (256K) según el ejemplo de llama-server y los benchmarks NIAH 8K–256K |
| Tipos de cuantizacion | bf16, fp8, int4 y extreme (variantes de proyección); compatibles con checkpoints base BF16, FP8, AWQ, GPTQ y GGUF (UD-IQ4_XS, UD-Q2_K_XL, UD-Q3_K_XL, Q4_K_M, Q8_0) |
| Idiomas soportados | No disponibles en la información del repo (heredados del modelo base Qwen3.8-Flash-Next) |
| Licencia | Apache-2.0 para los pesos SoloKV; los pesos base quedan sujetos a Qwen Community License 1.0 |
| Formato de pesos | safetensors (solokv_bf16/fp8/int4/extreme + solokv_manifest.json) y GGUF (sidecars solokv_bf16/fp8/int4/extreme.gguf) |

## Arquitectura y entrenamiento

El componente es un conjunto de pesos de proyección cross-layer compartidos, no un modelo entrenado desde cero. La idea de DELOS (Depth-Independent KV Caching) es que las 12 capas de atención completa QSA del modelo base (de sus 48 capas totales) se fusionan en una única ranura de caché KV compartida mediante proyecciones calibradas. El montaje es aditivo y reversible: sobre el checkpoint original en safetensors o GGUF, y al retirar el overlay el modelo vuelve a su comportamiento original.

La model card no documenta el proceso de calibración (datos, número de tokens, método de optimización), ni si hubo RLHF o DPO, ni detalles de la función de pérdida. Tampoco hay información sobre innovaciones adicionales como decodificación especulativa o atención lineal. La única referencia técnica es el artículo DELOS (DOI: 10.5281/zenodo.25782297).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next (no reentrenados; el overlay solo actúa sobre la caché KV).
- Reducción de la memoria de caché KV para contextos largos: de 12 cachés de capa a 1, con un ratio nominal por variante (solokv_fp8, solokv_int4, solokv_extreme).
- Extensión práctica del contexto: los benchmarks NIAH cubren 8K–256K con llama.cpp y `-c 262144`.
- Otros capacidades del modelo base (código, matemáticas, tool calling, agentes, multilingüe) no se documentan en esta ficha y dependerían del modelo base; no disponibles aquí.

## Casos de uso

- Servir Qwen3.8-Flash-Next en contextos de 256K con VRAM limitada: montando `solokv_int4.gguf` o `solokv_fp8.safetensors` sobre el checkpoint base se reduce la memoria dedicada a KV cache, permitiendo atender prompts largos donde la configuración nativa de 12 capas no cabría.
- Despliegue en GPU consumer con llama.cpp: un checkpoint base en UD-IQ4_XS más el sidecar `solokv_int4.gguf` permite `-ngl 99` y contexto de 262 144 tokens en una única GPU con el métodode caché compartida.
- Evaluación de papers y reproducibilidad de DELOS: los pesos permiten reproducir los benchmarks de PPL, GSM8K, HumanEval y NIAH del artículo sobre un modelo base público concreto.
- Integración en pipelines vLLM: el comando `solokv serve` actúa como overlay de cero toque sobre un checkpoint local, útil en entornos que ya sirven Qwen3.8-Flash-Next con vLLM 0.36+ y necesitan reducir huella de atención sin redeployar el modelo.
- Investigación sobre compresión de caché KV: los cuatro niveles de precisión (bf16, fp8, int4, extreme) permiten estudiar la curva de calidad frente al ahorro de memoria con un mismo checkpoint base.
- Escenarios de inferencia de contexto largo con presupuesto estricto: por ejemplo, análisis de documentos extensos o sesiones multi-turno de 128K–256K tokens en los que la caché de atención es el cuello de botella principal.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks titulada "Verified End-to-End Benchmarks (Qwen3.8-Flash-Next, A100-40GB)" con las configuraciones `UD-IQ4_XS` baseline, `SoloKV-FP8 (Q8_0 shared slot)` y `SoloKV-INT4 (Q4_0 shared slot)`, pero todas las celdas de resultados están sin publicar (`-`). No se pueden presentar cifras.

| Configuración | WikiText-2 PPL | GSM8K Math | HumanEval Code | 8K–256K NIAH | KV a 256K |
|---|---|---|---|---|---|
| Official 12-Layer KV (UD-IQ4_XS) | no disponible | no disponible | no disponible | no disponible | no disponible |
| SoloKV-FP8 (Q8_0 shared slot) | no disponible | no disponible | no disponible | no disponible | no disponible |
| SoloKV-INT4 (Q4_0 shared slot) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica cifras de memoria; el ahorro de KV a 256K aparece como `- MiB` en la tabla de benchmarks.
- GPU recomendadas: la tabla de benchmarks se genera en una A100-40GB, lo que indica que el modelo base en precisiones cuantizadas (UD-IQ4_XS, UD-Q2_K_XL, solokv_fp8/int4) está calibrado para caber en ese perfil. No hay recomendaciones explícitas para H100, RTX 4090 u otras GPU.
- GPU consumer: no hay datos de VRAM que confirmen si cabe en consumer GPU. El ejemplo de llama.cpp usa `-ngl 99` con un GGUF UD-IQ4_XS de 4 shards, pero sin cifras de memoria.
- Opciones de despliegue:
  - vLLM 0.36+ mediante `pip install "solokv[vllm]"` y `solokv serve /path/to/Qwen3.8-Flash-Next-FP8 --caches solokv/Qwen3.8-Flash-Next-SoloKV-Caches`.
  - llama.cpp con `llama-server -m Qwen3.8-Flash-Next-UD-IQ4_XS-00001-of-00004.gguf --solokv-caches solokv_int4.gguf -c 262144 -ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos del mismo tamaño ni con otras técnicas de compresión de caché KV. Requeriría comparar `Qwen/Qwen3.8-Flash-Next` sin overlay, y otras soluciones de KV sharing cross-layer, cuyos datos no están en la búsqueda.

| Modelo / configuración | Tabla de parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (sin overlay) | 125B-A5B, 48 capas, 12 capas KV | 256K | Qwen Community License 1.0 | no disponible |
| SoloKV Caches para Qwen3.8-Flash-Next | Proyecciones KV, 6x–48x (por variante) | 256K | Apache-2.0 (overlay) | Hugging Face |

## Limitaciones y advertencias

- El repo registra 0 descargas y 0 likes en el momento de la consulta, y la tabla de benchmarks contiene todas las celdas sin publicar (`-`), por lo que no se pueden verificar numéricamente las afirmaciones de rendimiento.
- Los pesos SoloKV solo se aplican a `Qwen3.8-Flash-Next`; montarlos sobre otro modelo no tiene garantía de corregimiento.
- El modelo base queda bajo Qwen Community License 1.0; el uso comercial del modelo combinado debe revisar ambas licencias, no solo la Apache-2.0 del overlay.
- La caché KV compartida entre 12 capas puede degradar la fidelidad de atención en tareas muy sensibles a detalle de token posicional; no hay datos publicados de NIAH ni de PPL que confirmen el impacto.
- No hay información sobre sesgos, idiomas cubiertos, ni comportamiento multilingüe del modelo combinado; estos se heredan del modelo base y no se documentan aquí.
- Los archivos son sidecars/overlay y requieren el código de `solokv` o soporte específico en llama.cpp (`--solokv-caches`); no son un modelo autónomo ni se cargan con `AutoModelForCausalLM` sin el overlay.
- La fecha de creación (2026-12-31) y la madurez del proyecto son muy recientes: no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/solokv/Qwen3.8-Flash-Next-SoloKV-Caches
- Repositorio SoloKV: https://github.com/Alexios-M/SoloKV
- Paper DELOS: https://doi.org/10.5281/zenodo.25782297
- Patrocinio (ifdian): https://ifdian.net/a/1024M
